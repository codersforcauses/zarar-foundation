import type { TSESLint, TSESTree } from '@typescript-eslint/utils';
import type { ChildContext, FileExtension, PluginSettings, RuleContext } from '../types.js';
export declare function stripUnicodeBOM(text: string): string;
export declare function getParsersNext(settings: PluginSettings): readonly import("../types.js").ParserNext[];
export declare function normalizeExtension(extension: string): FileExtension;
export declare function hasAlternateParser(path: string, context: ChildContext | RuleContext): boolean;
export declare function parse(path: string, content: string, context: ChildContext | RuleContext, needDocs?: boolean): {
    ast: TSESTree.Program;
    visitorKeys: TSESLint.Parser.VisitorKeys | null;
};
export declare function getAlternateParserPath(path: string, context: ChildContext | RuleContext): string | undefined;
