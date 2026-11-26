<!--
  Alberta Electoral Boundary Audit — one map's efficiency gap on a shared number line
  © Will Conner 2026 | GNU GPL v3.0 <https://www.gnu.org/licenses/gpl-3.0.html>
  The line runs from −4% to +7%. Right of zero favours the UCP. The shaded band is the
  top 5% of the computer-drawn maps (past the 95th-percentile line); the thin line is
  their median. Used by EfficiencyGapChart and LeanStructureChart.
-->
<script module lang="ts">
	export const LO = -0.04;
	export const HI = 0.07;
	export const x = (v: number) => ((v - LO) / (HI - LO)) * 100;
</script>

<script lang="ts">
	import data from './chart_data.json';

	let { value, colour, text, title }: { value?: number; colour?: string; text?: string; title?: string } = $props();
	const line = data.eg.line_p95;
	const median = data.eg.median;
</script>

<span class="gap ltr">
	<span class="zone" style="left: {x(line)}%"></span>
	<span class="zero" style="left: {x(0)}%"></span>
	<span class="median" style="left: {x(median)}%"></span>
	<span class="p95" style="left: {x(line)}%"></span>
	{#if value !== undefined}
		<span class="dot" style="left: {x(value)}%; background: {colour}" {title}></span>
		{#if text}
			<span class="lab" class:flip={x(value) > 62} style="left: {x(value)}%">{text}</span>
		{/if}
	{/if}
</span>

<style>
	.gap {
		position: relative;
		display: block;
		height: 2rem;
		background: var(--c-track);
		border-radius: 3px;
	}
	.zone {
		position: absolute;
		inset-block: 0;
		right: 0;
		background: var(--c-zone);
		border-radius: 0 3px 3px 0;
	}
	.zero,
	.median,
	.p95 {
		position: absolute;
		inset-block: 0;
		width: 0;
	}
	.zero {
		border-left: 1px solid var(--c-rule);
	}
	.median {
		border-left: 1px solid var(--c-ink-3);
	}
	.p95 {
		border-left: 2px dashed var(--c-ink-2);
		margin-left: -1px;
	}
	.dot {
		position: absolute;
		top: 50%;
		width: 0.85rem;
		height: 0.85rem;
		border-radius: 50%;
		transform: translate(-50%, -50%);
		box-shadow: 0 0 0 2px var(--c-surface);
	}
	.lab {
		position: absolute;
		top: 50%;
		transform: translate(0.7rem, -50%);
		font-size: 0.8rem;
		font-weight: 600;
		white-space: nowrap;
		padding: 0 0.3rem;
		border-radius: 3px;
		background: var(--c-surface);
		line-height: 1.4;
	}
	.lab.flip {
		transform: translate(calc(-100% - 0.7rem), -50%);
	}
</style>
