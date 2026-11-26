// Alberta Electoral Boundary Audit — number formatting for the page-drawn charts
// © Will Conner 2026 | GNU GPL v3.0 <https://www.gnu.org/licenses/gpl-3.0.html>
//
// Charts format numbers the way each language's translated text already does
// (checked 2026-11-26 against "54.7%" and "1,010,000" in every locale file), so a
// chart label and the sentence under it never disagree on a decimal mark.
import type { Lang } from '$lib/i18n/store.svelte';

const DECIMAL_COMMA = new Set(['de', 'fr', 'pdt', 'pl', 'ru', 'uk', 'vi']);
const GROUP_DOT = new Set(['de', 'pdt', 'vi']);
const GROUP_SPACE = new Set(['fr', 'pl', 'ru', 'uk']);
const PCT_SPACE = new Set(['de', 'fr']);

export function num(lang: Lang | string, x: number, digits = 0): string {
	const neg = x < 0;
	const [int, frac] = Math.abs(x).toFixed(digits).split('.');
	const sep = GROUP_DOT.has(lang) ? '.' : GROUP_SPACE.has(lang) ? ' ' : ',';
	const grouped = int.replace(/\B(?=(\d{3})+(?!\d))/g, sep);
	const dec = DECIMAL_COMMA.has(lang) ? ',' : '.';
	return (neg ? '−' : '') + grouped + (frac ? dec + frac : '');
}

export function pct(lang: Lang | string, x: number, digits = 1, signed = false): string {
	const s = num(lang, x, digits);
	const sign = signed && x > 0 ? '+' : '';
	return sign + s + (PCT_SPACE.has(lang) ? ' %' : '%');
}

/** Percentile rank as text. English gets an ordinal suffix; other languages use their template. */
export function rank(lang: Lang | string, p: number, template: string): string {
	// Two decimals only inside the top percent (99.18th, 99.98th); whole numbers elsewhere.
	const digits = p >= 99 && p < 100 ? 2 : 0;
	const v = Number(p.toFixed(digits));
	let text = num(lang, v, digits);
	if (digits) text = text.replace(/0+$/, '').replace(/[.,]$/, '');
	if (lang === 'en') {
		const whole = Number.isInteger(v);
		const n = Math.round(v) % 100;
		const last = Math.round(v) % 10;
		const suffix = !whole || (n >= 11 && n <= 13) ? 'th' : last === 1 ? 'st' : last === 2 ? 'nd' : last === 3 ? 'rd' : 'th';
		return `${text}${suffix} percentile`;
	}
	return template.replace('{p}', text);
}

export function fill(template: string, vars: Record<string, string | number | undefined>): string {
	return template.replace(/\{(\w+)\}/g, (m, k: string) => (vars[k] !== undefined ? String(vars[k]) : m));
}
