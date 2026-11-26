<!--
  Alberta Electoral Boundary Audit — the five dated structural tests, majority map against minority map
  © Will Conner 2026 | GNU GPL v3.0 <https://www.gnu.org/licenses/gpl-3.0.html>
  Uses no votes. Each test has its own scale, so bars from different tests are never compared
  with each other. Numbers: chart_data.json (structural).
-->
<script lang="ts">
	import './charts.css';
	import data from './chart_data.json';
	import { lang } from '$lib/i18n/store.svelte';
	import { t } from '$lib/i18n/dict';
	import { num, pct, fill } from './fmt';

	let { label }: { label: string } = $props();

	const s = data.structural;
	type Panel = { key: string; maj: number; min: number; max: number; line: number | null; show: (x: number) => string; sub: Record<string, string | number | undefined> };
	const panels = $derived<Panel[]>([
		{ key: 'spread', maj: s.spread.majority, min: s.spread.minority, max: 5500, line: null, show: (x) => num(lang.current, x), sub: { p: pct(lang.current, s.spread.pct_wider, 0) } },
		{ key: 'zone', maj: s.calgary_zone.majority, min: s.calgary_zone.minority, max: 16, line: s.calgary_zone.line, show: (x) => pct(lang.current, x), sub: { line: pct(lang.current, s.calgary_zone.line, 0) } },
		{ key: 'flagged', maj: s.flagged.majority, min: s.flagged.minority, max: s.flagged.minority_flagged, line: s.flagged.line, show: (x) => num(lang.current, x), sub: { f: s.flagged.minority_flagged, c: s.flagged.minority, line: s.flagged.line } },
		{ key: 'airdrie', maj: s.airdrie.majority, min: s.airdrie.minority, max: 5, line: null, show: (x) => num(lang.current, x), sub: { n: s.airdrie.minority, p: num(lang.current, Math.round(s.airdrie_smallest_piece / 10) * 10) } },
		{ key: 'summary', maj: s.summary.majority, min: s.summary.minority, max: s.summary.of, line: s.summary.line, show: (x) => num(lang.current, x), sub: { line: s.summary.line, of: s.summary.of } }
	]);
</script>

<div class="chart structural" role="img" aria-label={label}>
	<p class="legend">
		<span><span class="swatch" style="background: var(--c-majority)"></span>{t(lang.current, 'charts.structural.majority')}</span>
		<span><span class="swatch" style="background: var(--c-minority)"></span>{t(lang.current, 'charts.structural.minority')}</span>
		<span><span class="dash"></span>{t(lang.current, 'charts.structural.line')}</span>
	</p>
	{#each panels as p (p.key)}
		<div class="panel">
			<p class="ph">{fill(t(lang.current, `charts.structural.${p.key}_h`), p.sub)}</p>
			<p class="ps">{fill(t(lang.current, `charts.structural.${p.key}_s`), p.sub)}</p>
			<div class="rows ltr">
				{#each [['majority', p.maj], ['minority', p.min]] as [who, v] (who)}
					<div class="row">
						<span class="who">{t(lang.current, `charts.structural.${who}_short`)}</span>
						<span class="track">
							<span class="bar" style="width: {(Number(v) / p.max) * 100}%; background: var(--c-{who})"></span>
							<span class="val" style="left: calc({(Number(v) / p.max) * 100}% + 0.35rem)">{p.show(Number(v))}</span>
						</span>
					</div>
				{/each}
				{#if p.line !== null}
					<span class="line" style="left: calc(var(--who-w) + (100% - var(--who-w) - var(--pad)) * {p.line / p.max})" aria-hidden="true"></span>
				{/if}
			</div>
		</div>
	{/each}
</div>

<style>
	.panel {
		margin: 0 0 0.95rem;
	}
	.ph {
		margin: 0;
		font-weight: 650;
	}
	.ps {
		margin: 0.1rem 0 0.4rem;
		font-size: 0.8rem;
		color: var(--c-ink-3);
	}
	.rows {
		--who-w: 4.6rem;
		--pad: 3.2rem;
		position: relative;
		padding-right: var(--pad);
	}
	.row {
		display: flex;
		align-items: center;
		height: 1.55rem;
	}
	.who {
		flex: none;
		width: var(--who-w);
		font-size: 0.8rem;
		color: var(--c-ink-2);
	}
	.track {
		position: relative;
		flex: 1;
		height: 1.05rem;
		border-inline-start: 1px solid var(--c-rule);
	}
	.bar {
		position: absolute;
		inset-block: 0;
		left: 0;
		min-width: 0;
		border-radius: 0 4px 4px 0;
	}
	.val {
		position: absolute;
		top: 50%;
		transform: translateY(-50%);
		font-size: 0.82rem;
		font-weight: 600;
		white-space: nowrap;
	}
	.line {
		position: absolute;
		top: 0.1rem;
		bottom: 0.1rem;
		border-inline-start: 2px dashed var(--c-ink-2);
		margin-left: -1px;
	}
</style>
