import fs from 'node:fs';
import path from 'node:path';
import isGlob from 'is-glob';
import { GLOBSTAR, Minimatch, braceExpand } from 'minimatch';
function walkDirectory(dir, extensions, results, recursive) {
    let entries;
    try {
        entries = fs.readdirSync(dir, { withFileTypes: true });
    }
    catch {
        return results;
    }
    for (const entry of entries) {
        const { name } = entry;
        if (name.startsWith('.') || name === 'node_modules') {
            continue;
        }
        const fullPath = path.join(dir, name);
        let stat;
        try {
            stat = fs.statSync(fullPath);
        }
        catch {
            continue;
        }
        if (stat.isDirectory()) {
            if (recursive) {
                walkDirectory(fullPath, extensions, results, recursive);
            }
        }
        else if (stat.isFile() && extensions.includes(path.extname(fullPath))) {
            results.push(fullPath);
        }
    }
    return results;
}
function addLiteralPath(resolved, exts, results) {
    let stat;
    try {
        stat = fs.statSync(resolved);
    }
    catch {
        return;
    }
    if (stat.isDirectory()) {
        const before = results.length;
        walkDirectory(resolved, exts, results, true);
        return results.length > before;
    }
    if (stat.isFile() && exts.includes(path.extname(resolved))) {
        results.push(resolved);
    }
    return true;
}
function addGlobMatches(pattern, exts, results) {
    const mm = new Minimatch(path.resolve(pattern).replaceAll('\\', '/'), {
        dot: true,
        matchBase: true,
    });
    const segments = mm.set[0] || [];
    const baseParts = [];
    while (baseParts.length < segments.length - 1 &&
        typeof segments[baseParts.length] === 'string') {
        baseParts.push(segments[baseParts.length]);
    }
    const base = baseParts.join('/') || '/';
    const globPart = segments.slice(baseParts.length);
    const recursive = globPart.length > 1 || globPart.includes(GLOBSTAR);
    let matched = false;
    for (const file of walkDirectory(base, exts, [], recursive)) {
        if (mm.match(file.replaceAll('\\', '/'))) {
            results.push(file);
            matched = true;
        }
    }
    return matched;
}
export function listFilesWithNodeFs(src, extensions) {
    const exts = extensions.map(ext => (ext.startsWith('.') ? ext : `.${ext}`));
    const results = [];
    for (const entry of src) {
        const pattern = path.sep === '\\' ? entry.replaceAll('\\', '/') : entry;
        let found = addLiteralPath(path.resolve(pattern), exts, results);
        if (found === undefined && isGlob(pattern)) {
            for (const expanded of braceExpand(pattern)) {
                if (addLiteralPath(path.resolve(expanded), exts, results) ??
                    addGlobMatches(expanded, exts, results)) {
                    found = true;
                }
            }
        }
        if (!found) {
            throw new Error(`No files matching the pattern "${entry}" were found.`);
        }
    }
    return results;
}
export function listFiles(src, extensions, api) {
    if (!api) {
        return listFilesWithNodeFs(src, extensions);
    }
    const { FileEnumerator, shouldUseFlatConfig } = api;
    const { ESLINT_USE_FLAT_CONFIG } = process.env;
    const isUsingFlatConfig = shouldUseFlatConfig
        ? ESLINT_USE_FLAT_CONFIG !== 'false'
        : !!ESLINT_USE_FLAT_CONFIG && ESLINT_USE_FLAT_CONFIG !== 'false';
    try {
        return Array.from(new FileEnumerator({ extensions }).iterateFiles(src), ({ filePath }) => filePath);
    }
    catch (error) {
        if (isUsingFlatConfig &&
            error.message.includes('No ESLint configuration found')) {
            return listFilesWithNodeFs(src, extensions);
        }
        throw error;
    }
}
//# sourceMappingURL=list-files-with-node-fs.js.map