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
            {#if currentResult.prediction}
                <div class="prediction" class:uncertain={currentResult.prediction.uncertain}>
                    <h3>{currentResult.prediction.prediction}</h3>
                    <p>{currentResult.prediction.message}</p>
                    <p>Confidence: {(currentResult.prediction.confidence * 100).toFixed(1)}%</p>
                    {#if currentResult.prediction.uncertainty_reasons.length > 0}
                        <ul>
                            {#each currentResult.prediction.uncertainty_reasons as reason}
                                <li>{reason}</li>
                            {/each}
                        </ul>
                    {/if}
                </div>
                <h3>Class probabilities</h3>
                <ul>
                    {#each Object.entries(currentResult.prediction.probabilities) as [label, probability]}
                        <li>{label}: {(probability * 100).toFixed(1)}%</li>
                    {/each}
                </ul>
            {:else}
                <p class="placeholder">This saved scan does not contain a prediction.</p>
            {/if}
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
    .prediction {
        padding: 1rem;
        border-left: 4px solid var(--diop-dark);
        background: var(--primary-bg);
    }
    .prediction.uncertain {
        border-color: #a32121;
    }
    .error-message {
        color: #a32121;
    }
</style>