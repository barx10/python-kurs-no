// Kjører hvert steg i kapittel 13 til 20 i nettleseren, slik en elev ville gjort.
// Bruk: se README.md i denne mappen.
const fs = require('fs');
const {chromium} = require('playwright');
const dir = process.env.UTDATA || 'nettlesertest-resultat';
fs.mkdirSync(dir, {recursive: true});
const base = process.env.KURS_URL || 'http://localhost:8765/course/';
const plan = JSON.parse(fs.readFileSync(process.env.PLAN || dir + '/plan.json'));
const only = process.argv[2] ? process.argv[2].split(',') : null;
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({viewport: {width: 1280, height: 900}});
  const page = await ctx.newPage();
  const consoleErrors = [];
  page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text()); });
  page.on('pageerror', e => consoleErrors.push('pageerror: ' + e.message));
  const results = [];
  const shotParsons = {};
  const st = () => page.evaluate(() => {
    const b = reduxStore.getState().book;
    const p = b.user.pagesProgress[b.user.pageSlug] || {};
    return {slug: b.user.pageSlug, step: p.step_name, running: b.running, processing: b.processing,
      pred: b.prediction.state, msgs: (b.assistant.messageSections || []).map(s => s.messages).flat(),
      error: b.error};
  });
  await page.goto(base + '#' + plan[0].slug);
  await page.waitForFunction(() => window.reduxStore && reduxStore.getState().book.pageSlugsList.length > 1, null, {timeout: 120000});
  // vent på at Pyodide er klar: kjør en tom kode
  for (const pg of plan) {
    if (only && !only.includes(String(pg.chapter)) && !only.includes(pg.slug)) continue;
    await page.evaluate(s => { window.location.hash = s; }, pg.slug);
    await page.waitForFunction(s => reduxStore.getState().book.user.pageSlug === s, pg.slug);
    await sleep(500);
    const pageRes = {chapter: pg.chapter, slug: pg.slug, title: pg.title, steps: []};
    results.push(pageRes);
    let checkedHelp = false;
    for (const step of pg.steps) {
      const r = {name: step.name, ok: false, notes: []};
      pageRes.steps.push(r);
      let s = await st();
      if (s.step !== step.name) { r.notes.push(`forventet steg ${step.name}, var ${s.step}`); }

      if (step.hints > 0 && process.env.HELP) {
        const h = {};
        const open = await page.evaluate(() => !!document.querySelector('.assistant-hints .Collapsible__trigger.is-open'));
        if (!open) await page.click('.assistant-hints .card-header');
        await sleep(400);
        for (let i = 0; i < 20; i++) {
          const st2 = await page.evaluate(() => ({n: reduxStore.getState().book.assistant.numHints, rs: reduxStore.getState().book.assistant.requestingSolution}));
          if (st2.n >= step.hints) break;
          await page.evaluate(() => document.querySelector('.hints-popup .btn-primary').click());
          await sleep(150);
        }
        h.vist = await page.locator('.hint-body').count();
        h.raatekst = await page.evaluate(() => [...document.querySelectorAll('.hint-body')].map(e => e.innerText).filter(t => t.includes('`') || t.includes('**')));
        // be om løsning
        const clickPrimary = () => page.evaluate(() => { const b = [...document.querySelectorAll('.hints-popup .btn-primary')]; if (b.length) { b[b.length-1].click(); return b[b.length-1].innerText; } return null; });
        h.knapper = [];
        for (let i = 0; i < 4; i++) {
          const t = await clickPrimary(); h.knapper.push(t); await sleep(250);
          const rs = await page.evaluate(() => reduxStore.getState().book.assistant.requestingSolution);
          if (rs === 2 && h.parsons === undefined) {
            h.parsons = await page.locator('.parsons-droppable pre').count();
            if (!shotParsons[pg.chapter]) { shotParsons[pg.chapter] = 1; await page.locator('.assistant-hints').screenshot({path: `${dir}/parsons_${pg.chapter}_${step.name}.png`}).catch(()=>{}); }
          }
          if (rs === 4) break;
        }
        h.gradvis = await page.locator('.gradual-solution').count();
        const before = await page.locator('.solution-token-hidden').count();
        await page.evaluate(() => { const b=[...document.querySelectorAll('.gradual-solution .btn-primary')]; if (b[0]) b[0].click(); });
        await sleep(200);
        h.skjulteFoer = before; h.skjulteEtter = await page.locator('.solution-token-hidden').count();
        r.help = h;
      }
      await page.evaluate(code => {
        const ed = document.querySelector('#editor').env.editor; ed.setValue(code, 1);
      }, step.program);
      await page.click('.editor-buttons .btn-primary');
      const stdin = [...step.stdin];
      const t0 = Date.now();
      let predicted = false;
      while (Date.now() - t0 < 60000) {
        await sleep(250);
        s = await st();
        if (process.env.TRACE) console.log(step.name, Date.now()-t0, JSON.stringify(s));
        if (s.running && !s.processing && stdin.length) {
          const inp = page.locator('.terminal input');
          await inp.fill(stdin.shift());
          await inp.press('Enter');
          continue;
        }
        if (s.pred === 'waiting') {
          predicted = true;
          const res = await page.evaluate(() => {
            const p = reduxStore.getState().book.prediction;
            const idx = p.choices.indexOf(p.answer);
            if (idx < 0) return 'mangler svar';
            if (p.userChoice !== p.answer) {
              const el = document.querySelectorAll('.prediction-choice')[idx];
              if (!el) return 'ingen valg';
              el.click(); return 'valgt';
            }
            const btn = document.querySelector('.submit-prediction .btn-primary');
            if (!btn) return 'ingen knapp';
            btn.click(); return 'sendt';
          });
          if (res === 'mangler svar') r.notes.push('fant ikke riktig svar blant valgene');
          continue;
        }
        if (s.step !== step.name && !s.running) { r.ok = true; await page.waitForFunction(() => reduxStore.getState().book.prediction.state === 'hidden', null, {timeout: 15000}).catch(()=>{}); await sleep(predicted ? 1500 : 300); break; }
      }
      if (!r.ok) {
        s = await st();
        r.notes.push('steget gikk ikke videre: ' + JSON.stringify(s).slice(0, 800));
        r.terminal = (await page.locator('.terminal').innerText().catch(() => '')).slice(-1500);
        await page.screenshot({path: `${dir}/fail_${pg.slug}_${step.name}.png`});
        // hopp over med utviklerknapp ved å sette steget manuelt
        break;
      }
      if (stdin.length) r.notes.push('ubrukt inndata: ' + JSON.stringify(stdin));
    }
    await page.screenshot({path: `${dir}/page_${pg.chapter}_${pg.slug}.png`});
    const okN = pageRes.steps.filter(x => x.ok).length;
    console.log(`${pg.chapter} ${pg.title}: ${okN}/${pg.steps.length}`);
    fs.writeFileSync(dir + '/results.json', JSON.stringify({results, consoleErrors}, null, 1));
  }
  await browser.close();
})();
