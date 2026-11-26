<!--
  Alberta Electoral Boundary Audit — how each commission map divides Airdrie's people
  © Will Conner 2026 | GNU GPL v3.0 <https://www.gnu.org/licenses/gpl-3.0.html>
  Uses no votes. Numbers: chart_data.json (airdrie), from
  data/outputs/airdrie_split_shares_2026-10-31.json.
-->
<script lang="ts">
	import './charts.css';
	import data from './chart_data.json';
	import { lang } from '$lib/i18n/store.svelte';
	import { t } from '$lib/i18n/dict';
	import { num, pct, fill } from './fmt';

	let { label }: { label: string } = $props();

	const SHADES = {
		majority: ['var(--c-majority)', 'var(--c-majority-2)'],
		minority: ['var(--c-minority)', 'var(--c-minority-2)', 'var(--c-minority-3)', 'var(--c-ink-3)']
	} as const;
	const MAPS = ['majority', 'minority'] as const;
	const SMALL = 0.02; // below 2% of the city: a sliver, named in the list only
</script>

<div class="chart airdrie" role="img" aria-label={label}>
	{#each MAPS as m (m)}
		{@const rows = data.airdrie[m]}
		<p class="row-h">{fill(t(lang.current, `charts.airdrie.${m}_h`), { n: rows.length })}</p>
		<div class="bar ltr" aria-hidden="true">
			{#each rows as r, i (r.district)}
				<div
					class="seg"
					class:sliver={r.share_of_city < SMALL}
					style="flex-basis: {r.share_of_city * 100}%; background: {SHADES[m][i]}; color: {i === 0 ? 'var(--c-on-1)' : 'var(--c-on-2)'}"
					title="{r.district}: {pct(lang.current, r.share_of_city * 100)}"
				>
					{#if r.share_of_city >= 0.12}<span>{pct(lang.current, r.share_of_city * 100)}</span>{/if}
				</div>
			{/each}
		</div>
		<ul class="items">
			{#each rows as r, i (r.district)}
				<li>
					<span class="swatch" style="background: {SHADES[m][i]}"></span>
					<span><strong>{r.district}</strong>:
						{#if r.share_of_city < SMALL}
							{fill(t(lang.current, 'charts.airdrie.item_small'), { n: num(lang.current, Math.round(r.residents / 10) * 10), share: pct(lang.current, r.share_of_city * 100) })}
						{:else}
							{fill(t(lang.current, 'charts.airdrie.item'), { share: pct(lang.current, r.share_of_city * 100), local: pct(lang.current, r.share_of_district * 100, 0) })}
						{/if}
					</span>
				</li>
			{/each}
		</ul>
	{/each}
	<p class="chart-note">{fill(t(lang.current, 'charts.airdrie.note'), { n: num(lang.current, data.airdrie.census_2021) })}</p>
</div>

<style>
	.row-h {
		margin: 0.25rem 0 0.4rem;
		font-weight: 650;
	}
	.bar {
		display: flex;
		gap: 2px;
		height: 2.1rem;
		margin-bottom: 0.45rem;
	}
	.seg {
		flex-grow: 0;
		flex-shrink: 1;
		display: flex;
		align-items: center;
		justify-content: center;
		min-width: 3px;
		border-radius: 3px;
		font-weight: 650;
		font-size: 0.85rem;
		overflow: hidden;
		white-space: nowrap;
	}
	.items {
		list-style: none;
		margin: 0 0 0.9rem;
		padding: 0;
		font-size: 0.85rem;
		color: var(--c-ink-2);
	}
	.items li {
		display: flex;
		align-items: baseline;
		margin: 0.15rem 0;
	}
	.items strong {
		color: var(--c-ink);
		font-weight: 600;
	}
</style>
