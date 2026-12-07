export interface ScanFile {
	name: string;
	size: number;
	type: string;
}

export interface ScanResult {
	id: string;
	createdAt: string;
	files: ScanFile[];
}

const storageKey = 'diopscan.scanResults';

function isScanFile(value: unknown): value is ScanFile {
	return (
		typeof value === 'object' &&
		value !== null &&
		'name' in value &&
		typeof value.name === 'string' &&
		'size' in value &&
		typeof value.size === 'number' &&
		'type' in value &&
		typeof value.type === 'string'
	);
}

function isScanResult(value: unknown): value is ScanResult {
	return (
		typeof value === 'object' &&
		value !== null &&
		'id' in value &&
		typeof value.id === 'string' &&
		'createdAt' in value &&
		typeof value.createdAt === 'string' &&
		'files' in value &&
		Array.isArray(value.files) &&
		value.files.every(isScanFile)
	);
}

export function readScanResults(): ScanResult[] {
	const stored = localStorage.getItem(storageKey);
	if (stored === null) return [];

	let parsed: unknown;
	try {
		parsed = JSON.parse(stored);
	} catch {
		throw new Error('Saved scan history is corrupted and cannot be read.');
	}

	if (!Array.isArray(parsed) || !parsed.every(isScanResult)) {
		throw new Error('Saved scan history has an invalid format.');
	}

	return parsed;
}

export function recordScanResult(result: ScanResult): ScanResult[] {
	const results = readScanResults().filter((saved) => saved.id !== result.id);
	const updatedResults = [result, ...results];
	localStorage.setItem(storageKey, JSON.stringify(updatedResults));
	return updatedResults;
}
