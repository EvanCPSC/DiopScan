<script lang="ts">
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Footer from '#lib/components/Footer.svelte';
	import Navbar from '#lib/components/Navbar.svelte';
	import PreviousResults from '#lib/components/PreviousResults.svelte';
	import { readScanResults, recordScanResult, type Prediction, type ScanResult } from '#lib/scan-results.ts';

	const allowedExtensions = new Set(['jpg', 'jpeg', 'png']);
	const maxFileSize = 10 * 1024 * 1024;

	let fileInput: HTMLInputElement | undefined;
	let selectedFiles = $state<File[]>([]);
	let fileError = $state('');
	let submitError = $state('');
	let historyError = $state('');
	let previousResults = $state<ScanResult[]>([]);
	let isDragging = $state(false);
	let isSubmitting = $state(false);

	onMount(() => {
		try {
			previousResults = readScanResults();
		} catch (error) {
			historyError = error instanceof Error ? error.message : 'Unable to load previous results.';
		}
	});

	function acceptFiles(files: FileList | File[]) {
		const incomingFiles = Array.from(files);
		if (incomingFiles.length === 0) return;

		selectedFiles = [];
		fileError = '';
		submitError = '';

		const unsupportedFiles = incomingFiles.filter((file) => {
			const extension = file.name.split('.').pop()?.toLowerCase();
			return !extension || !allowedExtensions.has(extension);
		});
		if (unsupportedFiles.length > 0) {
			fileError = `Unsupported file type: ${unsupportedFiles.map((file) => file.name).join(', ')}. Choose a JPG or PNG image.`;
			return;
		}
		if (incomingFiles.length !== 1) {
			fileError = 'Choose one image per scan.';
			return;
		}

		const oversizedFiles = incomingFiles.filter((file) => file.size > maxFileSize);
		if (oversizedFiles.length > 0) {
			fileError = `Files must be 10MB or smaller: ${oversizedFiles.map((file) => file.name).join(', ')}.`;
			return;
		}

		selectedFiles = incomingFiles;
	}

	function handleFileInputChange(event: Event) {
		if (!(event.currentTarget instanceof HTMLInputElement)) return;
		acceptFiles(event.currentTarget.files ?? []);
		event.currentTarget.value = '';
	}

	function handleDragOver(event: DragEvent) {
		event.preventDefault();
		if (event.dataTransfer) event.dataTransfer.dropEffect = 'copy';
		isDragging = true;
	}

	function handleDrop(event: DragEvent) {
		event.preventDefault();
		isDragging = false;
		if (event.dataTransfer) acceptFiles(event.dataTransfer.files);
	}

	async function startScan() {
		fileError = '';
		submitError = '';
		if (selectedFiles.length !== 1) {
			fileError = 'Choose one image before starting a scan.';
			return;
		}

		isSubmitting = true;
		try {
			const form = new FormData();
			form.append('image', selectedFiles[0]);
			const response = await fetch('/api/predict', { method: 'POST', body: form });
			const responseText = await response.text();
			let body: { error?: string } & Partial<Prediction>;
			try {
				body = JSON.parse(responseText);
			} catch {
				throw new Error(
					responseText
						? `API returned an unexpected response (${response.status}). Check that the API is running on port 7860.`
						: 'The API returned an empty response. Check that it is running on port 7860.'
				);
			}
			if (!response.ok) throw new Error(body.error ?? `Analysis failed (${response.status}).`);

			const result: ScanResult = {
				id: crypto.randomUUID(),
				createdAt: new Date().toISOString(),
				files: selectedFiles.map(({ name, size, type }) => ({ name, size, type })),
				prediction: body as Prediction
			};
			recordScanResult(result);
			await goto(`/results?id=${encodeURIComponent(result.id)}`);
		} catch (error) {
			submitError = error instanceof Error ? error.message : 'Unable to connect to the analysis API.';
		} finally {
			isSubmitting = false;
		}
	}
</script>

<Navbar />

<main>
    <div class="upload-container">
        <div class="upload-header">
            <h1>New Analysis</h1>
            <p>Upload file(s) to start a new scan</p>
        </div>
        <div class="upload-flex-container">
            <div class="upload-box">
                <input
                    class="file-input"
                    id="scan-file-input"
                    type="file"
                    accept=".jpg,.jpeg,.png,image/jpeg,image/png"
                    bind:this={fileInput}
                    onchange={handleFileInputChange}
                />
                <label
                    for="scan-file-input"
                    class="upload-box-drag-drop"
                    class:dragging={isDragging}
                    ondragover={handleDragOver}
                    ondragleave={() => (isDragging = false)}
                    ondrop={handleDrop}
                >
                    <span class="material-symbols-outlined">
                        upload
                    </span>
                    <p>Drag and drop an image here</p>
                    <p>JPG or PNG — up to 10MB</p>
                </label>
                <p>or</p>
                <button class="upload-browse-button" type="button" onclick={() => fileInput?.click()}>
                    Browse Files
                </button>
                {#if selectedFiles.length > 0}
                    <ul class="selected-files" aria-label="Selected files">
                        {#each selectedFiles as file, index (`${file.name}-${index}`)}
                            <li>{file.name} ({(file.size / (1024 * 1024)).toFixed(2)} MB)</li>
                        {/each}
                    </ul>
                {/if}
                {#if fileError}
                    <p class="error-message" role="alert">{fileError}</p>
                {/if}
            </div>
            <div class="upload-container-right">
                <div class="upload-progress">
                    <div class="upload-tips">
                        <h3>Tips</h3>
                        <ul>
                            <li>Supported file types: JPG or PNG</li>
                            <li>One image, maximum 10MB</li>
                            <li>Ensure images are clear and well-lit for best results.</li>
                        </ul>
                    </div>
                    <div class="progress-bar"></div>
                </div>
                <button class="upload-button" type="button" onclick={startScan} disabled={isSubmitting}>
                    {isSubmitting ? 'Analyzing…' : 'Start Scan'}
                </button>
            </div>
        </div>
        {#if submitError}
            <p class="error-message" role="alert">{submitError}</p>
        {/if}
    </div>
    <PreviousResults results={previousResults} errorMessage={historyError} />
</main>

<Footer />

<style>
    .file-input {
        position: absolute;
        width: 1px;
        height: 1px;
        padding: 0;
        margin: -1px;
        overflow: hidden;
        clip: rect(0, 0, 0, 0);
        white-space: nowrap;
        border: 0;
    }
    .upload-container,
    .upload-container * {
        box-sizing: border-box;
    }
    .upload-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding: 2rem;
        width: 100%;
        font-size: 0.8rem;
    }
    .upload-header {
        text-align: left;
        h1 {
            font-size: 2rem;
            font-family: "Roboto Slab", serif;
        }
        p {
            font-size: 1rem;
            color: #aaa;
        }
    }
    .upload-flex-container {
        display: flex;
        gap: 2rem;
        margin-top: 1rem;
        width: 100%;
    }
    .upload-box {
        border: 2px solid #ddd;
        border-radius: 25px;
        flex: 2 1 0;
        min-width: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 2rem;
        background-color: #eee;
    }
    .upload-box-drag-drop {
        text-align: center;
        border: 2px dashed #bbb;
        border-radius: 15px;
        background-color: #ddd;
        padding: 1rem;
        width: 70%;
        cursor: pointer;
        &.dragging {
            border-color: var(--diop-dark);
            background-color: #d7f0ed;
        }
        span {
            font-size: 3rem;
            color: #555;
        }
    }
    .upload-browse-button {
        padding: 0.5rem 1rem;
        background-color: #ddd;
        border: 1px solid #bbb;
        border-radius: 5px;
        cursor: pointer;
    }
    .upload-container-right {
        flex: 1 1 0;
        min-width: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .upload-progress {
        width: 100%;
        border: 2px solid #ddd;
        border-radius: 25px;
        background-color: #eee;
        overflow: hidden;
        margin-bottom: 1rem;
    }
    .upload-tips {
        text-align: left;
        margin-bottom: 1rem;
        h3 {
            font-size: 1rem;
            font-family: "Roboto Slab", serif;
            margin-bottom: 0.5rem;
            text-align: center;
        }
        ul {
            list-style-type: disc;
            padding-left: 1.5rem;
            li {
                margin-bottom: 0.25rem;
                font-size: 0.9rem;
                color: #888;
            }
            li::marker {
                color: var(--text-color);
            }
        }
        padding: 0.5rem;
    }
    .progress-bar {
        width: 0%;
        height: 20px;
        background: var(--diop-gradient);
        transition: width 0.3s;
    }
    .upload-button {
        width: 100%;
        padding: 0.5rem 1rem;
        background: var(--diop-gradient);
        color: white;
        border: none;
        border-radius: 5px;
        cursor: pointer;
    }
    .selected-files {
        width: 100%;
        padding-left: 1.5rem;
        overflow-wrap: anywhere;
    }
    .selected-files {
        margin-bottom: 0;
    }
    .error-message {
        color: #a32121;
    }
    @media (max-width: 736px) {
        .upload-flex-container {
            flex-direction: column;
        }
        .upload-box,
        .upload-container-right {
            flex: none;
            width: 100%;
        }
    }
</style>