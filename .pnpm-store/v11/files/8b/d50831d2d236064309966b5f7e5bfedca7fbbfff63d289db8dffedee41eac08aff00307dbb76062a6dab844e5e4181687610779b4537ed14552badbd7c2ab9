import fs from 'node:fs';
import path from 'node:path';
import { mayExposeValue, ModuleInfo } from '../core/index.js';
import { parseComment } from '../core/module-doc.js';
import { importDeclaration, createRule, declaredScope, getValue, parse, } from '../utils/index.js';
import { reportModuleParseErrors } from '../utils/report-module-parse-errors.js';
function processBodyStatement(context, namespaces, declaration) {
    if (declaration.type !== 'ImportDeclaration') {
        return;
    }
    if (declaration.specifiers.length === 0) {
        return;
    }
    const imports = ModuleInfo.get(declaration.source.value, context);
    if (imports == null) {
        return;
    }
    if (imports.parseError) {
        reportModuleParseErrors(context, imports, declaration);
        return;
    }
    for (const specifier of declaration.specifiers) {
        switch (specifier.type) {
            case 'ImportNamespaceSpecifier': {
                if (!imports.hasExports) {
                    context.report({
                        node: specifier,
                        messageId: 'noNamesFound',
                        data: {
                            module: declaration.source.value,
                        },
                    });
                }
                namespaces.set(specifier.local.name, imports);
                break;
            }
            case 'ImportDefaultSpecifier':
            case 'ImportSpecifier': {
                const meta = imports.getExport('imported' in specifier
                    ? getValue(specifier.imported)
                    :
                        'default');
                const metaNamespace = meta?.getNamespace?.();
                if (!metaNamespace) {
                    break;
                }
                namespaces.set(specifier.local.name, metaNamespace);
                break;
            }
            default:
        }
    }
}
function hasValueExport(namespace, name) {
    return namespace.hasExport(name) && mayExposeValue(namespace, name);
}
const TYPESCRIPT_FILE = /\.[cm]?tsx?$/;
const jsdocTypeNames = new WeakMap();
function getJsdocTypeNames(namespace) {
    let names = jsdocTypeNames.get(namespace);
    if (names === undefined) {
        names = readJsdocTypeNames(namespace);
        jsdocTypeNames.set(namespace, names);
    }
    return names;
}
function readJsdocTypeNames({ path: filePath, starExports, context, }) {
    if (starExports.length > 0 ||
        filePath.split(path.sep).includes('node_modules')) {
        return null;
    }
    try {
        const { comments } = parse(filePath, fs.readFileSync(filePath, 'utf8'), context).ast;
        return comments
            ? new Set(comments
                .filter(c => c.type === 'Block' && c.value.startsWith('*'))
                .flatMap(c => parseComment(c.value).tags)
                .filter(tag => tag.tag === 'typedef' || tag.tag === 'callback')
                .map(tag => tag.name))
            : null;
    }
    catch {
        return null;
    }
}
function inTypePosition(node) {
    let current = node;
    while (current.parent?.type === 'MemberExpression' &&
        current.parent.object === current) {
        current = current.parent;
    }
    const { parent } = current;
    return (parent?.type === 'TSClassImplements' ||
        parent?.type === 'TSInterfaceHeritage');
}
function makeMessage(last, namepath, node = last) {
    const messageId = namepath.length > 1 ? 'notFoundInNamespaceDeep' : 'notFoundInNamespace';
    return {
        node,
        messageId,
        data: {
            name: last.name,
            namepath: namepath.join('.'),
        },
    };
}
export default createRule({
    name: 'namespace',
    meta: {
        type: 'problem',
        docs: {
            category: 'Static analysis',
            description: 'Ensure imported namespaces contain dereferenced properties as they are dereferenced.',
        },
        schema: [
            {
                type: 'object',
                properties: {
                    allowComputed: {
                        description: 'If `false`, will report computed (and thus, un-lintable) references to namespace members.',
                        type: 'boolean',
                        default: false,
                    },
                },
                additionalProperties: false,
            },
        ],
        messages: {
            noNamesFound: "No exported names found in module '{{module}}'.",
            computedReference: "Unable to validate computed reference to imported namespace '{{namespace}}'.",
            namespaceMember: "Assignment to member of namespace '{{namespace}}'.",
            topLevelNames: 'Only destructure top-level names.',
            notFoundInNamespace: "'{{name}}' not found in imported namespace '{{namepath}}'.",
            notFoundInNamespaceDeep: "'{{name}}' not found in deeply imported namespace '{{namepath}}'.",
        },
    },
    defaultOptions: [
        {
            allowComputed: false,
        },
    ],
    create(context) {
        const { allowComputed } = context.options[0] || {};
        const namespaces = new Map();
        return {
            Program({ body }) {
                for (const x of body) {
                    processBodyStatement(context, namespaces, x);
                }
            },
            ExportNamespaceSpecifier(namespace) {
                const declaration = importDeclaration(context, namespace);
                const imports = ModuleInfo.get(declaration.source.value, context);
                if (imports == null) {
                    return null;
                }
                if (imports.parseError) {
                    reportModuleParseErrors(context, imports, declaration);
                    return;
                }
                if (!imports.hasExports) {
                    context.report({
                        node: namespace,
                        messageId: 'noNamesFound',
                        data: {
                            module: declaration.source.value,
                        },
                    });
                }
            },
            MemberExpression(dereference) {
                if (dereference.object.type !== 'Identifier') {
                    return;
                }
                if (!namespaces.has(dereference.object.name)) {
                    return;
                }
                if (declaredScope(context, dereference.object) !== 'module') {
                    return;
                }
                const parent = dereference.parent;
                if (parent?.type === 'AssignmentExpression' &&
                    parent.left === dereference) {
                    context.report({
                        node: parent,
                        messageId: 'namespaceMember',
                        data: {
                            namespace: dereference.object.name,
                        },
                    });
                }
                let namespace = namespaces.get(dereference.object.name);
                const namepath = [dereference.object.name];
                let deref = dereference;
                const typePosition = inTypePosition(dereference);
                while (namespace instanceof ModuleInfo &&
                    deref?.type === 'MemberExpression') {
                    if (deref.computed) {
                        if (!allowComputed) {
                            context.report({
                                node: deref.property,
                                messageId: 'computedReference',
                                data: {
                                    namespace: 'name' in deref.object && deref.object.name,
                                },
                            });
                        }
                        return;
                    }
                    if (!(typePosition
                        ? namespace.hasExport(deref.property.name) ||
                            (!TYPESCRIPT_FILE.test(namespace.path) &&
                                (getJsdocTypeNames(namespace)?.has(deref.property.name) ??
                                    true))
                        : hasValueExport(namespace, deref.property.name))) {
                        context.report(makeMessage(deref.property, namepath));
                        break;
                    }
                    const exported = namespace.getExport(deref.property.name);
                    if (exported == null) {
                        return;
                    }
                    namepath.push(deref.property.name);
                    namespace = exported.getNamespace?.();
                    deref = deref.parent;
                }
            },
            VariableDeclarator(node) {
                const { id, init } = node;
                if (init == null) {
                    return;
                }
                if (init.type !== 'Identifier') {
                    return;
                }
                if (!namespaces.has(init.name)) {
                    return;
                }
                if (declaredScope(context, init) !== 'module') {
                    return;
                }
                const initName = init.name;
                function testKey(pattern, namespace, path = [initName]) {
                    if (!(namespace instanceof ModuleInfo)) {
                        return;
                    }
                    if (pattern.type !== 'ObjectPattern') {
                        return;
                    }
                    for (const property of pattern.properties) {
                        if (property.type === 'ExperimentalRestProperty' ||
                            property.type === 'RestElement' ||
                            !property.key) {
                            continue;
                        }
                        if (property.key.type !== 'Identifier') {
                            context.report({
                                node: property,
                                messageId: 'topLevelNames',
                            });
                            continue;
                        }
                        if (!hasValueExport(namespace, property.key.name)) {
                            context.report(makeMessage(property.key, path, property));
                            continue;
                        }
                        path.push(property.key.name);
                        const dependencyExport = namespace.getExport(property.key.name);
                        if (dependencyExport != null) {
                            testKey(property.value, dependencyExport.getNamespace?.(), path);
                        }
                        path.pop();
                    }
                }
                testKey(id, namespaces.get(init.name));
            },
            JSXMemberExpression({ object, property }) {
                if (!('name' in object) ||
                    typeof object.name !== 'string' ||
                    !namespaces.has(object.name)) {
                    return;
                }
                const namespace = namespaces.get(object.name);
                if (!hasValueExport(namespace, property.name)) {
                    context.report(makeMessage(property, [object.name]));
                }
            },
        };
    },
});
//# sourceMappingURL=namespace.js.map