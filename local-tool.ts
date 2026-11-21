import { execFile } from "node:child_process";

export function runLocalTool<T>(script: string, input: object, signal?: AbortSignal): Promise<T> {
	const python = process.env.PATH_TOOL_PYTHON;
	if (!python) throw new Error("The harness Python interpreter is not configured");
	return new Promise((resolve, reject) => {
		const child = execFile(python, [script], { timeout: 45_000, maxBuffer: 8 * 1024 * 1024, signal }, (error, stdout, stderr) => {
			if (error) {
				reject(new Error(stderr.trim().slice(0, 1000) || error.message));
				return;
			}
			try {
				resolve(JSON.parse(stdout) as T);
			} catch {
				reject(new Error("The local helper returned an invalid result"));
			}
		});
		child.stdin?.on("error", reject);
		child.stdin?.end(JSON.stringify(input));
	});
}
