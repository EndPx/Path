import { readFileSync } from "node:fs";
import { rename, writeFile } from "node:fs/promises";

// The harness owns these paths under its private, per-task scratch directory.
export function loadTaskState<T>(file?: string): T | undefined {
	if (!file) return undefined;
	let text: string;
	try {
		text = readFileSync(file, "utf8");
	} catch (error) {
		if ((error as NodeJS.ErrnoException).code === "ENOENT") return undefined;
		throw error;
	}
	const snapshot = JSON.parse(text);
	if (snapshot?.version !== 1 || !snapshot.state || typeof snapshot.state !== "object") {
		throw new Error("Invalid task state snapshot");
	}
	return snapshot.state as T;
}

export async function saveTaskState<T>(file: string | undefined, state: T): Promise<void> {
	if (!file) return;
	const temporary = file + ".next";
	await writeFile(temporary, JSON.stringify({ version: 1, state }) + "\n", { mode: 0o600 });
	await rename(temporary, file);
}
