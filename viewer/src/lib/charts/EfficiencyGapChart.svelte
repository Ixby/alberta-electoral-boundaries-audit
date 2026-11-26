<!--
  Alberta Electoral Boundary Audit — the efficiency gap on all 2023 ballots (rule P), finding 7
  © Will Conner 2026 | GNU GPL v3.0 <https://www.gnu.org/licenses/gpl-3.0.html>
  One row per map, so maps with nearly equal gaps never sit on top of each other.
  Numbers: chart_data.json (eg), from findings/advance_vote_profile/outputs/ensemble_ranks_p.json
  and thresholds_p.json. The 1,010,000 computer-drawn maps have 87 ridings.
-->
<script lang="ts">
	import './charts.css';
	import data from './chart_data.json';
	import GapTrack, { x } from './GapTrack.svelte';
	import { lang } from '$lib/i18n/store.svelte';
	import { t } from '$lib/i18n/dict';
	import { num, pct, rank, fill } from './fmt';

	let { label }: { label: string } = $props();

	const ROWS = [
		{ key: 'enacted_2019_87', colour: 'var(--c-ref)' },
		{ key: 'majority_89', colour: 'var(--c-majority)' },
		{ key: 'minority_89', colour: 'var(--c-minority)' }
	] as const;
	const TICKS = [-0.04, -0.02, 0, 0.02, 0.04, 0.06];
	const e = data.eg;
	const gap = (v: number) => pct(lang.current, v * 100, 2, true);
</script>

<div class="chart eg" role="img" aria-label={label}>
	<p class="legend">
		<span><span class="dash"></span>{fill(t(lang.current, 'charts.eg.line'), { v: gap(e.line_p95), n: num(lang.current, e.plans) })}</span>
		<span><span class="swatch zone-sw"></span>{t(lang.current, 'charts.eg.zone')}</span>
		<span><span class="med-sw"></span>{fill(t(lang.current, 'charts.eg.median'), { v: gap(e.median) })}</span>
	</p>
	{#each ROWS as r (r.key)}
		{@const m = e.maps[r.key]}
		<div class="row">
			<span class="who">{t(lang.current, `charts.map.${r.key}`)}</span>
			<GapTrack value={m.value} colour={r.colour} text="{gap(m.value)}, {rank(lang.current, m.percentile, t(lang.current, 'charts.pct'))}" />
		</div>
	{/each}
	<div class="row axis-row">
		<span class="who"></span>
		<span class="axis ltr" aria-hidden="true">
			{#each TICKS as v (v)}
				<span class="tick" style="left: {x(v)}%">{v === 0 ? num(lang.current, 0) : pct(lang.current, v * 100, 0, true)}</span>
			{/each}
		</span>
	</div>
	<p class="chart-note">{fill(t(lang.current, 'charts.eg.axis'), { n: num(lang.current, e.minority_reached_by) })}</p>
</div>

<style>
	.row {
		display: grid;
		grid-template-columns: minmax(5.5rem, 26%) 1fr;
		gap: 0.6rem;
		align-items: center;
		margin: 0.3rem 0;
	}
	.who {
		font-size: 0.82rem;
		color: var(--c-ink-2);
	}
	.axis {
		position: relative;
		display: block;
		height: 1.1rem;
	}
	.tick {
		position: absolute;
		transform: translateX(-50%);
		font-size: 0.75rem;
		color: var(--c-ink-3);
		white-space: nowrap;
	}
	.zone-sw {
		background: var(--c-zone);
		outline: 1px solid var(--c-rule);
	}
	.med-sw {
		display: inline-block;
		width: 0;
		height: 0.95rem;
		border-inline-start: 1px solid var(--c-ink-3);
		margin-inline: 0.3rem 0.45rem;
		vertical-align: -0.15rem;
	}
</style>
