// The site's charts draw their numbers from src/lib/charts/chart_data.json
// (written by analysis/scripts/build_site_chart_data.py). This test reads the
// committed sources again and checks every vote-based number and every Airdrie
// share against them, and that the source hashes still match, so a chart cannot
// drift from the results it shows. It also checks the chart labels exist in English
// and the number formatter matches each language's text.
import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
import data from '../src/lib/charts/chart_data.json';
import en from '../src/lib/i18n/locales/en';
import { num, pct, rank } from '../src/lib/charts/fmt';

const ROOT = resolve(__dirname, '../..');
const read = (p: string) => readFileSync(resolve(ROOT, p));
const json = (p: string) => JSON.parse(read(p).toString('utf-8'));

describe('chart data matches its committed sources', () => {
	it('every source file still has the hash recorded', () => {
		for (const s of data.sources) {
			expect(createHash('sha256').update(read(s.path)).digest('hex'), s.path).toBe(s.sha256);
		}
	});

	it('efficiency gap, percentiles and lines are the rule P results', () => {
		const ranks = json('findings/advance_vote_profile/outputs/ensemble_ranks_p.json');
		const canon = ranks.sets.find((s: { set: string }) => s.set === 'canonical');
		const th = json('findings/advance_vote_profile/outputs/thresholds_p.json');
		expect(data.eg.plans).toBe(1010000);
		expect(data.eg.line_p95).toBe(th.canonical_p95.efficiency_gap);
		expect(data.lean.line_p95).toBe(th.canonical_p95.efficiency_gap);
		expect(data.eg.minority_reached_by).toBe(th.minority_exceedance.count);
		for (const [m, v] of Object.entries(data.eg.maps)) {
			const r = canon.ranks.find((x: { map: string; statistic: string }) => x.map === m && x.statistic === 'efficiency_gap');
			expect(v.value, m).toBe(r.value_p);
			expect(v.percentile, m).toBe(r.percentile);
			expect(data.lean.maps[m as keyof typeof data.lean.maps].eg, m).toBe(r.value_p);
			expect(data.eg.median).toBe(r.ensemble_p50);
		}
	});

	it('the published figures come out of the data as printed on the site', () => {
		expect(pct('en', data.eg.line_p95 * 100, 2, true)).toBe('+2.15%');
		expect(pct('en', data.eg.maps.minority_89.value * 100, 2, true)).toBe('+5.64%');
		expect(pct('en', data.eg.maps.majority_89.value * 100, 2, true)).toBe('−2.83%');
		expect(pct('en', data.eg.maps.enacted_2019_87.value * 100, 2, true)).toBe('−2.64%');
		expect(rank('en', data.eg.maps.minority_89.percentile, '')).toBe('99.98th percentile');
		expect(rank('en', data.eg.maps.majority_89.percentile, '')).toBe('18th percentile');
		expect(rank('en', data.eg.maps.enacted_2019_87.percentile, '')).toBe('21st percentile');
		expect(data.structural.spread).toEqual({ majority: 3180, minority: 4707, pct_wider: 48 });
		expect(data.structural.calgary_zone.majority).toBe(2.8);
		expect(data.structural.calgary_zone.minority).toBe(11.5);
	});

	it('Airdrie shares are the split file', () => {
		const a = json('data/outputs/airdrie_split_shares_2026-10-31.json');
		expect(data.airdrie.census_2021).toBe(a.airdrie_2021_census_csd);
		for (const m of ['majority', 'minority'] as const) {
			const src = a.maps[m].districts;
			expect(data.airdrie[m].length).toBe(src.length);
			for (const r of data.airdrie[m]) {
				const s = src.find((x: { district: string }) => x.district === r.district);
				expect(r.share_of_city).toBe(s.share_of_airdrie_held);
				expect(r.share_of_district).toBe(s.share_of_district_airdrie);
				expect(r.residents).toBe(s.airdrie_residents);
			}
		}
		expect(data.structural.airdrie).toEqual({ majority: 2, minority: 4 });
	});
});

describe('chart labels and number format', () => {
	it('every label key the charts use exists in English', () => {
		const c = (en as unknown as { charts: Record<string, Record<string, string>> }).charts;
		for (const k of ['enacted_2019_87', 'majority_89', 'minority_89']) expect(c.map[k]).toBeTruthy();
		for (const k of ['spread', 'zone', 'flagged', 'airdrie', 'summary']) {
			expect(c.structural[k + '_h']).toBeTruthy();
			expect(c.structural[k + '_s']).toBeTruthy();
		}
		for (const k of ['majority_h', 'minority_h', 'item', 'item_small', 'note']) expect(c.airdrie[k]).toBeTruthy();
		for (const k of ['line', 'zone', 'median', 'axis']) expect(c.eg[k]).toBeTruthy();
		for (const k of ['col_gap', 'col_flags', 'pip_on', 'pip_off', 'flags', 'flags_run', 'note']) expect(c.lean[k]).toBeTruthy();
	});

	it('formats numbers the way each language writes them', () => {
		expect(num('en', 1010000)).toBe('1,010,000');
		expect(num('de', 1010000)).toBe('1.010.000');
		expect(num('fr', 1010000)).toBe('1 010 000');
		expect(pct('fr', 54.66)).toBe('54,7 %');
		expect(pct('de', 54.66)).toBe('54,7 %');
		expect(pct('pl', 54.66)).toBe('54,7%');
		expect(pct('es', 54.66)).toBe('54.7%');
		expect(rank('fr', 99.98, '{p}e centile')).toBe('99,98e centile');
	});
});
