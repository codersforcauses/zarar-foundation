import path from 'node:path';
import { ModuleCache } from '../utils/module-cache.js';
import { readPkgUp } from '../utils/read-pkg-up.js';
import { collectExportNames, deepResolveExport, mayReachUnresolvedStar, resolveExportKind, } from './resolve-exports.js';
const exportNamesCache = new WeakMap();
const starExportPathsCache = new WeakMap();
const deepExportCache = new WeakMap();
export function getModuleFormat(moduleInfo) {
    return moduleInfo.format;
}
const esmPackageCache = new ModuleCache();
function isInEsmPackage(filepath, settings) {
    const cacheSettings = ModuleCache.getSettings(settings);
    const key = `type-module:${path.dirname(filepath)}`;
    let result = esmPackageCache.get(key, cacheSettings);
    if (result === undefined) {
        result = readPkgUp({ cwd: filepath }).pkg?.type === 'module';
        esmPackageCache.set(key, result);
    }
    return result;
}
export function mayBeCommonJS(moduleInfo, settings) {
    const filepath = moduleInfo.path;
    if (/\.c[jt]s$/.test(filepath)) {
        return true;
    }
    return !/\.m[jt]s$/.test(filepath) && !isInEsmPackage(filepath, settings);
}
export function hasDefaultExport(moduleInfo) {
    return moduleInfo.getExport('default') != null;
}
export function hasOwnExport(moduleInfo, name) {
    return moduleInfo.ownExports.has(name);
}
export function hasExplicitExport(moduleInfo, name) {
    const own = moduleInfo.ownExports.get(name);
    return own !== undefined && !own.inferred;
}
export function resolveDeepExport(moduleInfo, name) {
    let perName = deepExportCache.get(moduleInfo);
    if (perName === undefined) {
        perName = new Map();
        deepExportCache.set(moduleInfo, perName);
    }
    let result = perName.get(name);
    if (result === undefined) {
        result = deepResolveExport(moduleInfo, name);
        perName.set(name, result);
    }
    return result;
}
export function getExportNames(moduleInfo) {
    let names = exportNamesCache.get(moduleInfo);
    if (names === undefined) {
        names = collectExportNames(moduleInfo);
        exportNamesCache.set(moduleInfo, names);
    }
    return names;
}
const exportKindCache = new WeakMap();
export function getExportKind(moduleInfo, name, typeOnly = false) {
    let perModule = exportKindCache.get(moduleInfo);
    if (perModule === undefined) {
        perModule = new Map();
        exportKindCache.set(moduleInfo, perModule);
    }
    const key = `${name}\0${typeOnly ? 't' : 'v'}`;
    if (perModule.has(key)) {
        return perModule.get(key);
    }
    const kind = resolveExportKind(moduleInfo, name, typeOnly);
    perModule.set(key, kind);
    return kind;
}
export function mayExposeValue(moduleInfo, name) {
    const kind = getExportKind(moduleInfo, name);
    return (kind === null ||
        kind === 'value' ||
        kind === 'both' ||
        mayReachUnresolvedStar(moduleInfo, name));
}
export function getOwnExportNames(moduleInfo) {
    return [...moduleInfo.ownExports.keys()];
}
export function getReexports(moduleInfo) {
    return moduleInfo.reexports;
}
export function getDefaultExportSourceName(moduleInfo) {
    return moduleInfo.defaultExportSourceName;
}
export function getStarExportPaths(moduleInfo) {
    let paths = starExportPathsCache.get(moduleInfo);
    if (paths === undefined) {
        const built = [];
        for (const star of moduleInfo.starExports) {
            const target = star.resolveTarget();
            if (target != null) {
                built.push(target.path);
            }
        }
        paths = built;
        starExportPathsCache.set(moduleInfo, paths);
    }
    return paths;
}
//# sourceMappingURL=module-exports.js.map