// Checks for One Rope. Run: node check.js  (needs Playwright and Chromium)
// 1. the changes are true: right number, no row repeated, nobody moves more than one place, back to rounds
// 2. a scripted ringer plays whole evenings, exact, sloppy and absent, and the report says so
// 3. the bells are rendered offline and measured, since the author cannot listen to them
const { chromium } = require("playwright"), path = require("path"), assert = require("assert");
const url = "file://" + path.join(__dirname, "index.html"), shots = process.argv[2];
(async () => {
  const b = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] });
  const errors = [];
  const open = async (o = {}) => { const p = await b.newPage({ viewport: { width: 900, height: 760 }, ...o });
    p.on("pageerror", e => errors.push(e.message)); p.on("console", m => m.type() === "error" && errors.push(m.text())); await p.goto(url); return p; };
  let p = await open();
  for (const [kind, n] of [["hunt", 12], ["bob", 60]]) {
    const rows = await p.evaluate(k => changes(k), kind);
    assert.equal(rows.length, n); assert.equal(new Set(rows.map(String)).size, n);
    assert.equal(String(rows[n-1]), "1,2,3,4,5,6");
    let prev = [1,2,3,4,5,6];
    for (const r of rows) { assert.deepEqual([...r].sort(), [1,2,3,4,5,6]); r.forEach((x, i) => assert(Math.abs(i - prev.indexOf(x)) <= 1)); prev = r; }
    console.log(kind, n, "changes, true, comes round.", kind === "bob" ? "Lead ends: " + [11,23,35,47,59].map(i => rows[i].join("")).join(" ") : "");
  }
  const snd = await p.evaluate(async () => {
    const out = [];
    for (const soft of [false, true]) for (const bell of [1, 6]) {
      const c = new OfflineAudioContext(1, 44100 * 6, 44100); strike(c, c.destination, bell, 0.1, soft);
      const d = (await c.startRendering()).getChannelData(0); let pk = 0, e = 0, e4 = 0;
      for (let i = 0; i < d.length; i++) { pk = Math.max(pk, Math.abs(d[i])); if (i < 44100) e += d[i]*d[i]; if (i > 4*44100 && i < 5*44100) e4 += d[i]*d[i]; }
      out.push({ bell, soft, peak:+pk.toFixed(3), rms1s:+Math.sqrt(e/44100).toFixed(4), rms5s:+Math.sqrt(e4/44100).toFixed(4) });
    } return out; });
  console.table(snd);
  await p.close();
  const play = async (name, { bell = 1, kind = "hunt", err = () => 0, skip = () => false, opts = {}, hidden = false }) => {
    const p = await open(opts);
    if (shots) await p.screenshot({ path: `${shots}/${name}-0.png` });
    await p.click(`label:has(input[name=bell][value="${bell}"])`); await p.click(`label:has(input[name=len][value=${kind}])`);
    await p.click('label:has(input[name=speed][value="0.29"])'); if (hidden) await p.click('label:has(input[name=see][value="0"])');
    await p.evaluate(([e, s]) => { const err = eval(e), skip = eval(s); let done = new Set();
      setInterval(() => { if (!S) return; if (S.phase === "twelve") return pull(); if (S.phase !== "old" && S.phase !== "new") return;
        const h = half(); h.mine.forEach((m, r) => { const k = S.phase + r; if (!done.has(k) && heard() >= due(h, r, m.place) + err(r) * S.gap) { done.add(k); if (!skip(r)) pull(); } }); }, 4); }, [String(err), String(skip)]);
    await p.click("#go");
    if (shots) { await p.waitForTimeout(12000); await p.screenshot({ path: `${shots}/${name}-1.png` });
      await p.waitForFunction(() => S.twelve.length === 5); await p.screenshot({ path: `${shots}/${name}-2.png` });
      await p.waitForFunction(() => S.phase === "new"); await p.waitForTimeout(14000); await p.screenshot({ path: `${shots}/${name}-3.png` }); }
    await p.waitForSelector("#end:not([hidden])", { timeout: 260000 });
    console.log(name + ":", await p.textContent("#report"));
    if (shots) await p.screenshot({ path: `${shots}/${name}-4.png`, fullPage: true });
    await p.close();
  };
  await Promise.all([
    play("exact", {}),
    play("sloppy", { bell: 4, kind: "bob", err: r => 0.45 * Math.sin(r * 2.3) + 0.1, skip: r => r === 9 }),
    play("phone", { bell: 3, hidden: true, opts: { viewport: { width: 375, height: 667 }, hasTouch: true, isMobile: true } }),
    play("absent", { skip: () => true }),
  ]);
  assert.deepEqual(errors, []); console.log("no script errors"); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
