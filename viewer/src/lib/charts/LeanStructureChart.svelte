<!--
  Alberta Electoral Boundary Audit — two kinds of evidence side by side, one row per map
  © Will Conner 2026 | GNU GPL v3.0 <https://www.gnu.org/licenses/gpl-3.0.html>
  Left: the efficiency gap on all 2023 ballots (rule P). Right: how many of the five dated
  structural tests flag the map (no votes). The 2019 map ran four of them; the Calgary zone
  test was never run on it. Numbers: chart_data.json (lean).
-->
<script lang="ts">
	import './charts.css';
	import data from './chart_data.json';
	import GapTrack, { x } from './GapTrack.svelte';
	import { lang } from '$lib/i18n/store.svelte';
	import { t } from '$lib/i18n/dict';
	import { num, pct, fill } from './fmt';

	let { label }: { label: string } = $props();

	const ROWS = [
		{ key: 'enacted_2019_87', colour: 'var(--c-ref)' },
		{ key: 'majority_89', colour: 'var(--c-majority)' },
		{ key: 'minority_89', colour: 'var(--c-minority)' }
	] as const;
	const l = data.lean;
	const TICKS = [-0.04, -0.02, 0, 0.02, 0.04, 0.06];
	const gap = (v: number) => pct(lang.current, v * 100, 2, true);
</script>

<div class="chart lean" role="img" aria-label={label}>
	<p class="legend">
		<span><span class="dash"></span>{fill(t(lang.current, 'charts.eg.line'), { v: gap(l.line_p95), n: num(lang.current, data.eg.plans) })}</span>
		<span><span class="med-sw"></span>{fill(t(lang.current, 'charts.eg.median'), { v: gap(data.eg.median) })}</span>
		<span><span class="pip on"></span>{t(lang.current, 'charts.lean.pip_on')}</span>
		<span><span class="pip"></span>{t(lang.current, 'charts.lean.pip_off')}</span>
	</p>
	<div class="row head">
		<span></span>
		<span>{t(lang.current, 'charts.lean.col_gap')}</span>
		<span>{t(lang.current, 'charts.lean.col_flags')}</span>
	</div>
	{#each ROWS as r (r.key)}
		{@const m = l.maps[r.key]}
		<div class="row">
			<span class="who">{t(lang.current, `charts.map.${r.key}`)}</span>
			<GapTrack value={m.eg} colour={r.colour} text={gap(m.eg)} />
			<span class="flags">
				<span class="pips ltr" aria-hidden="true">
					{#each Array(5) as _, i (i)}
						<span class="pip" class:on={i < m.flags} class:none={i >= m.of} style={i < m.flags ? `background: ${r.colour}` : ''}></span>
					{/each}
				</span>
				<span class="ft">{fill(t(lang.current, m.of < 5 ? 'charts.lean.flags_run' : 'charts.lean.flags'), { n: num(lang.current, m.flags), of: num(lang.current, m.of) })}</span>
			</span>
		</div>
	{/each}
	<div class="row">
		<span></span>
		<span class="axis ltr" aria-hidden="true">
			{#each TICKS as v (v)}
				<span class="tick" style="left: {x(v)}%">{v === 0 ? num(lang.current, 0) : pct(lang.current, v * 100, 0, true)}</span>
			{/each}
		</span>
		<span></span>
	</div>
	<p class="chart-note">{t(lang.current, 'charts.lean.note')}</p>
</div>

<style>
	.row {
		display: grid;
		grid-template-columns: minmax(5.5rem, 24%) 1fr minmax(6.5rem, 26%);
		gap: 0.6rem;
		align-items: center;
		margin: 0.3rem 0;
	}
	.head {
		font-size: 0.78rem;
		font-weight: 600;
		color: var(--c-ink-2);
		align-items: end;
	}
	.who {
		font-size: 0.82rem;
		color: var(--c-ink-2);
	}
	.flags {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.2rem 0.45rem;
	}
	.pips {
		display: inline-flex;
		gap: 3px;
	}
	.pip {
		display: inline-block;
		width: 0.7rem;
		height: 0.7rem;
		border-radius: 50%;
		border: 1.5px solid var(--c-ink-3);
		margin-inline-end: 0.3rem;
	}
	.pips .pip {
		margin: 0;
	}
	.pip.on {
		border-color: transparent;
		background: var(--c-ink-2);
	}
	.pip.none {
		border-style: dotted;
		opacity: 0.45;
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
	.med-sw {
		display: inline-block;
		width: 0;
		height: 0.95rem;
		border-inline-start: 1px solid var(--c-ink-3);
		margin-inline: 0.3rem 0.45rem;
		vertical-align: -0.15rem;
	}
	.ft {
		font-size: 0.8rem;
		font-weight: 600;
	}
</style>
