// TradeEcho Dealer Edge capture — run in the browser on https://app.tradeecho.com while signed in
// (DevTools console, or Claude's browser javascript tool). Your session token never leaves the page.
//
// Output: compact JSON snapshot used by build.py.
//   - In DevTools: a file ts_capture_YYYY-MM-DD.json is downloaded -> move it to data/raw/YYYY-MM-DD.json
//     (ts_, not te_: the gex_weekly nightly uses te_capture_DATE.json for a different file)
//   - Via Claude: same download, then the file is read from Downloads
//
// Units: gamma = shares dealers trade per $1 move; vex = $M per 100 vol points (2dp); last field = open interest.
// te / atmIv are TradeEcho's own dollar totals and at-the-money vols, used by check.py to verify ours.

(async () => {
  const TICKERS = (window.TE_TICKERS || ['NVDA', 'TSLA', 'AAPL', 'AMZN', 'GOOGL', 'AVGO', 'TSM']);
  const KEEP_EXPIRIES = window.TE_KEEP || 6;          // per-strike rows kept for the next N expiries
  const tok = localStorage.getItem('access_token');
  if (!tok) throw new Error('Not signed in to TradeEcho (no access_token in this tab)');

  const today = new Date().toLocaleDateString('en-CA', { timeZone: 'America/New_York' });   // New York date, so a run after midnight UTC is still filed under its close
  const nextOpex = (after) => {                        // next third-Friday expiry after a date
    let y = +after.slice(0, 4), m = +after.slice(5, 7) - 1;
    for (let i = 0; i < 3; i++, m++) {
      const first = new Date(Date.UTC(y, m, 1));
      const tf = new Date(Date.UTC(y, m, 1 + (5 - first.getUTCDay() + 7) % 7 + 14)).toISOString().slice(0, 10);
      if (tf > after) return tf;
    }
  };
  const OPEX = nextOpex(today), OPEX2 = nextOpex(OPEX);   // the next two monthly opex dates
  const out = { capturedAt: new Date().toISOString(), source: 'tradeecho gamma-analysis', rowFields: ['expiry', 'strike', 'gamma', 'vex$M', 'openInterest'], tickers: {} };

  for (const t of TICKERS) {
    const res = await fetch('https://api.tradeecho.com/api/gamma-analysis/' + t, {
      headers: { Authorization: 'Bearer ' + tok }, credentials: 'include'
    });
    const j = await res.json();
    if (!j || !j.data) { out.tickers[t] = { error: (j && j.message) || ('HTTP ' + res.status) }; continue; }
    const d = j.data, m = d.metadata;
    const exps = [...new Set(d.data.map(r => r.expiration.slice(0, 10)))].sort();
    // keep the next N expiries, everything through the next monthly opex, and the following monthly opex
    const keep = exps.filter(e => e > today).filter((e, i) => i < KEEP_EXPIRIES || e <= OPEX || e === OPEX2);
    const sums = {};
    for (const r of d.data) {
      const e = r.expiration.slice(0, 10);
      sums[e] = sums[e] || [0, 0];
      sums[e][0] += r.gamma; sums[e][1] += r.vex;
    }
    for (const e in sums) sums[e] = [Math.round(sums[e][0]), Math.round(sums[e][1] / 1e4) / 100];
    const rows = d.data
      .filter(r => keep.includes(r.expiration.slice(0, 10)))
      .map(r => [r.expiration.slice(5, 10), r.strike, Math.round(r.gamma), Math.round(r.vex / 1e4) / 100, r.open_interest]);
    const van = m.vanna || {}, ng = d.netGex || {};
    out.tickers[t] = {
      spot: m.currentPrice, rating: m.gexRating, kl: m.keyLevels,
      outlook: ((d.aiAnalysis && d.aiAnalysis.marketOutlook) || '').slice(0, 90),
      updated: d.dataUpdatedAt, posDate: d.freshness && d.freshness.positionsDate, stale: d.stale,
      te: { netUsdBnPer1pct: +((ng.byStrike || []).reduce((a, x) => a + x.net, 0)).toFixed(4), units: ng.units,
            flip: ng.profile && ng.profile.flip, vexPerVolPt: van.netPerVolPt },
      atmIv: Object.fromEntries((van.atmIvByExp || []).map(x => [x.expiration.slice(0, 10), x.atmIv])),
      sums, rows
    };
  }

  const json = JSON.stringify(out);
  if (!window.TE_NO_DOWNLOAD) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([json], { type: 'application/json' }));
    a.download = 'ts_capture_' + today + '.json';
    a.click();
  }
  return json;
})();
