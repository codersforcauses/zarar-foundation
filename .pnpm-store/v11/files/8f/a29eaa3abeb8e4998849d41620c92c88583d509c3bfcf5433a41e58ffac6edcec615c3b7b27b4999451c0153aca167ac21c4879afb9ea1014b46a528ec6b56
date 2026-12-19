import fs from 'node:fs';
import path from 'node:path';
import { pkgDir } from './pkg-dir.js';
import { readPkgUp } from './read-pkg-up.js';
export function getContextPackagePath(context) {
    return getFilePackagePath(context.physicalFilename) ?? context.cwd;
}
const realPackagePaths = new Map();
export function getContextPackagePathFor(context, filepath) {
    const packagePath = getContextPackagePath(context);
    if (!path.relative(packagePath, filepath).startsWith('..')) {
        return packagePath;
    }
    let realPath = realPackagePaths.get(packagePath);
    if (realPath === undefined) {
        const manifest = path.join(packagePath, 'package.json');
        try {
            realPath = fs.existsSync(manifest)
                ? path.dirname(fs.realpathSync(manifest))
                : fs.realpathSync(packagePath);
        }
        catch {
            realPath = packagePath;
        }
        realPackagePaths.set(packagePath, realPath);
    }
    return path.relative(realPath, filepath).startsWith('..')
        ? packagePath
        : realPath;
}
const realFilenames = new Map();
export function getContextFilenameFor(context, filepath) {
    const filename = context.physicalFilename;
    if (getContextPackagePathFor(context, filepath) ===
        getContextPackagePath(context)) {
        return filename;
    }
    let realFilename = realFilenames.get(filename);
    if (realFilename === undefined) {
        try {
            realFilename = fs.existsSync(filename)
                ? fs.realpathSync(filename)
                : path.join(fs.realpathSync(path.dirname(filename)), path.basename(filename));
        }
        catch {
            realFilename = filename;
        }
        realFilenames.set(filename, realFilename);
    }
    return realFilename;
}
export function getFilePackagePath(filename) {
    return pkgDir(filename);
}
export function getFilePackageName(filename) {
    const { pkg, path: pkgPath } = readPkgUp({ cwd: filename });
    if (pkg) {
        return pkg.name || getFilePackageName(path.resolve(pkgPath, '../..'));
    }
    return null;
}
//# sourceMappingURL=package-path.js.map