import path from 'node:path';
import { minimatch } from 'minimatch';
import { createRule, getFilePackageName, isTypeOnlyImportOrExport, moduleVisitor, readPkgUp, resolve, } from '../utils/index.js';
function isFileAllowed(allowInFiles, context) {
    const filename = context.physicalFilename;
    return allowInFiles.some(glob => minimatch(filename, glob) ||
        minimatch(filename, path.resolve(context.cwd, glob), {
            windowsPathsNoEscape: true,
        }) ||
        minimatch(filename, path.resolve(glob), { windowsPathsNoEscape: true }));
}
const INVALID_SEGMENTS = new Set(['.', '..', 'node_modules']);
function hasInvalidSegment(value) {
    return value.split(/[/\\]/).some(segment => {
        let decoded = segment;
        try {
            decoded = decodeURIComponent(segment);
        }
        catch {
        }
        return INVALID_SEGMENTS.has(decoded.toLowerCase());
    });
}
function hasExportTarget(target) {
    if (typeof target === 'string') {
        return (target.startsWith('./') &&
            !target.endsWith('/') &&
            !hasInvalidSegment(target.slice(2)));
    }
    if (Array.isArray(target)) {
        return target.some(hasExportTarget);
    }
    return (target != null &&
        typeof target === 'object' &&
        Object.values(target).some(hasExportTarget));
}
function toExportsMap(exports) {
    if (typeof exports === 'string' || Array.isArray(exports)) {
        return { '.': exports };
    }
    const keys = Object.keys(exports);
    const subpathKeyCount = keys.filter(key => key.startsWith('.')).length;
    if (subpathKeyCount === 0) {
        return { '.': exports };
    }
    return subpathKeyCount === keys.length ? exports : undefined;
}
function matchesPatternKey(key, subpath) {
    const starIndex = key.indexOf('*');
    if (starIndex === -1 || starIndex !== key.lastIndexOf('*')) {
        return false;
    }
    const patternBase = key.slice(0, starIndex);
    const patternTrailer = key.slice(starIndex + 1);
    return (subpath.startsWith(patternBase) &&
        subpath !== patternBase &&
        (!patternTrailer ||
            (subpath.endsWith(patternTrailer) && subpath.length >= key.length)));
}
function isMoreSpecificPatternKey(key, otherKey) {
    const baseLength = key.indexOf('*');
    const otherBaseLength = otherKey.indexOf('*');
    return (baseLength > otherBaseLength ||
        (baseLength === otherBaseLength && key.length > otherKey.length));
}
function findPatternKey(exportsMap, subpath) {
    let bestKey;
    for (const key of Object.keys(exportsMap)) {
        if (matchesPatternKey(key, subpath) &&
            (!bestKey || isMoreSpecificPatternKey(key, bestKey))) {
            bestKey = key;
        }
    }
    return bestKey;
}
function hasExactKey(exportsMap, subpath) {
    return (!subpath.includes('*') &&
        !subpath.endsWith('/') &&
        Object.hasOwn(exportsMap, subpath));
}
function isExported(exports, subpath) {
    const exportsMap = toExportsMap(exports);
    if (!exportsMap) {
        return false;
    }
    if (hasExactKey(exportsMap, subpath)) {
        return hasExportTarget(exportsMap[subpath]);
    }
    const patternKey = findPatternKey(exportsMap, subpath);
    if (patternKey == null) {
        return false;
    }
    const starIndex = patternKey.indexOf('*');
    const trailerLength = patternKey.length - starIndex - 1;
    const patternMatch = subpath.slice(starIndex, subpath.length - trailerLength);
    return (!hasInvalidSegment(patternMatch) && hasExportTarget(exportsMap[patternKey]));
}
function getSelfReferenceSubpath(importPath, packageName) {
    if (importPath !== packageName && !importPath.startsWith(`${packageName}/`)) {
        return;
    }
    return `.${importPath.slice(packageName.length)}`;
}
function resolvesElsewhere(importPath, packageName, context) {
    const resolved = resolve(importPath, context);
    if (resolved === null) {
        return true;
    }
    if (!resolved) {
        return false;
    }
    const realPackageName = getFilePackageName(resolved);
    return !!realPackageName && realPackageName !== packageName;
}
export default createRule({
    name: 'no-self-package-import',
    meta: {
        type: 'suggestion',
        docs: {
            category: 'Static analysis',
            description: 'Forbid a package from importing itself through its own `exports` map.',
        },
        schema: [
            {
                type: 'object',
                properties: {
                    allowInFiles: {
                        type: 'array',
                        items: { type: 'string' },
                        uniqueItems: true,
                    },
                    ignoreTypeImports: { type: 'boolean' },
                },
                additionalProperties: false,
            },
        ],
        messages: {
            selfPackageImport: "'{{importPath}}' imports '{{packageName}}' through its own exports. Use a relative import instead.",
        },
    },
    defaultOptions: [],
    create(context) {
        const { allowInFiles, ignoreTypeImports } = context.options[0] || {};
        if (allowInFiles?.length && isFileAllowed(allowInFiles, context)) {
            return {};
        }
        const { pkg } = readPkgUp({ cwd: context.physicalFilename });
        const packageName = pkg?.name;
        const exports = pkg?.exports;
        if (!packageName || exports == null) {
            return {};
        }
        return moduleVisitor((source, node) => {
            const importPath = source.value;
            const subpath = getSelfReferenceSubpath(importPath, packageName);
            if (subpath == null || !isExported(exports, subpath)) {
                return;
            }
            if (ignoreTypeImports && isTypeOnlyImportOrExport(node)) {
                return;
            }
            if (resolvesElsewhere(importPath, packageName, context)) {
                return;
            }
            context.report({
                node: source,
                messageId: 'selfPackageImport',
                data: { importPath, packageName },
            });
        }, { commonjs: true });
    },
});
//# sourceMappingURL=no-self-package-import.js.map