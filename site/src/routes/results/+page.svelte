<script lang="ts">
	import { afterNavigate } from '$app/navigation';
	import { onMount } from 'svelte';
	import Footer from '#lib/components/Footer.svelte';
	import Navbar from '#lib/components/Navbar.svelte';
	import PreviousResults from '#lib/components/PreviousResults.svelte';
	import { readScanResults, type ScanResult } from '#lib/scan-results.ts';

	let currentResult = $state<ScanResult | null>(null);
	let previousResults = $state<ScanResult[]>([]);
	let historyError = $state('');
	let currentError = $state('');
	let historyLoaded = false;

	function updateCurrentResult() {
		const scanId = new URLSearchParams(window.location.search).get('id');
		currentResult = scanId ? previousResults.find((result) => result.id === scanId) ?? null : null;
		currentError =
			scanId && !currentResult && !historyError ? 'The requested scan result could not be found.' : '';
	}

	afterNavigate(() => {
		if (historyLoaded) updateCurrentResult();
	});

	onMount(() => {
		try {
			previousResults = readScanResults();
		} catch (error) {
			historyError = error instanceof Error ? error.message : 'Unable to load scan results.';
		}
		historyLoaded = true;
		updateCurrentResult();
	});
</script>

<Navbar />

<main>
    <h1>Results</h1>
    {#if currentError}
        <p class="error-message" role="alert">{currentError}</p>
    {/if}
    {#if currentResult}
        <section class="current-result">
            <h2>Current Scan</h2>
            <p class="placeholder">Results for this scan will appear here once analysis is available.</p>
            <h3>Files analyzed</h3>
            <ul>
                {#each currentResult.files as file}
                    <li>{file.name} ({(file.size / (1024 * 1024)).toFixed(2)} MB)</li>
                {/each}
            </ul>
            <time datetime={currentResult.createdAt}>Submitted {new Date(currentResult.createdAt).toLocaleString()}</time>
        </section>
    {/if}

    <PreviousResults results={previousResults} currentResultId={currentResult?.id} errorMessage={historyError} />
</main>

<Footer />

<style>
    main {
        padding: 2rem;
    }
    .current-result {
        padding: 1.5rem;
        border-radius: 1rem;
        background-color: white;
        margin-bottom: 1.5rem;
    }
    h2,
    h3 {
        font-family: "Roboto Slab", serif;
    }
    .placeholder {
        color: #666;
    }
    .error-message {
        color: #a32121;
    }
</style>