export declare function listFilesWithNodeFs(src: string[], extensions: string[]): string[];
export interface FileEnumeratorApi {
    FileEnumerator: new (options: {
        extensions: string[];
    }) => {
        iterateFiles(src: string[]): Iterable<{
            filePath: string;
        }>;
    };
    shouldUseFlatConfig?: unknown;
}
export declare function listFiles(src: string[], extensions: string[], api?: FileEnumeratorApi): string[];
