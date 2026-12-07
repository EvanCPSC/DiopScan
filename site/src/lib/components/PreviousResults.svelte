<script lang="ts">
	import type { ScanResult } from '#lib/scan-results.ts';

	let {
		results,
		currentResultId,
		errorMessage = ''
	}: {
		results: ScanResult[];
		currentResultId?: string;
		errorMessage?: string;
	} = $props();
</script>

<section class="previous-results">
	<h2>Previous Results</h2>
	{#if errorMessage}
		<p class="error-message" role="alert">{errorMessage}</p>
	{:else if results.length === 0}
		<p>No previous results found.</p>
	{:else}
		<ul>
			{#each results as result (result.id)}
				<li>
					<a
						href={`/results?id=${encodeURIComponent(result.id)}`}
						class:current={result.id === currentResultId}
						aria-current={result.id === currentResultId ? 'page' : undefined}
					>
						{result.files.map((file) => file.name).join(', ')}
					</a>
					<time datetime={result.createdAt}>{new Date(result.createdAt).toLocaleString()}</time>
				</li>
			{/each}
		</ul>
	{/if}
</section>

<style>
	.previous-results {
		padding: 1.5rem;
		border-radius: 1rem;
		background-color: white;
		margin-bottom: 1.5rem;
	}

	h2 {
		font-family: "Roboto Slab", serif;
	}

	ul {
		padding-left: 1.5rem;
		overflow-wrap: anywhere;
	}

	li {
		margin-bottom: 0.75rem;
	}

	time {
		display: block;
		color: #888;
		font-size: 0.85rem;
	}

	a.current {
		color: #7b2cbf;
		font-weight: 600;
	}

	.error-message {
		color: #a32121;
	}
</style>
