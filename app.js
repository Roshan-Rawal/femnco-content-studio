(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fmtDate = d => new Date(d + 'T00:00:00').toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long' });
  const web = p => p.replace('/posts/', '/posts/web/').replace('.png', '.jpg');
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  function toast(t) { const el = $('#toast'); el.textContent = t; el.classList.add('on'); setTimeout(() => el.classList.remove('on'), 1600); }
  async function copy(text) {
    try { await navigator.clipboard.writeText(text); }
    catch (e) { const ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); ta.remove(); }
    toast('Copied');
  }
  function loadScript(src) {
    return new Promise(res => { const s = document.createElement('script'); s.src = src + '?v=' + Date.now(); s.onload = res; s.onerror = res; document.head.appendChild(s); });
  }

  let MONTHS = [];      // ordered month objects
  let current = null;   // selected month id
  const POSTS = {};

  function monthPicker() {
    return `<div class="monthbar"><label for="msel">Month</label><select id="msel">${MONTHS.slice().reverse().map(m => `<option value="${m.id}" ${m.id === current ? 'selected' : ''}>${esc(m.label)}</option>`).join('')}</select></div>`;
  }
  function bindPicker(el) {
    const s = $('#msel', el); if (!s) return;
    s.onchange = () => { current = s.value; store.set('fm-month', current); renderAll(); };
  }
  const M = () => MONTHS.find(m => m.id === current);

  // ---------- Monthly plan ----------
  function renderPlan() {
    const m = M(), el = $('#plan');
    const nl = m.newsletter;
    const posted = store.get('fm-posted') || {};
    el.innerHTML = monthPicker() + `<h2>${esc(m.label)}</h2>
      <p class="sub">${m.posts.length} posts${nl ? ' + 1 newsletter' : ''}${m.theme ? ' · Theme: ' + esc(m.theme) : ''}</p>
      <div class="intro">${esc(m.note || '')}${m.plan_pdf ? ` <a class="btn ghost sm" href="${m.plan_pdf}" download>Download this month's plan (PDF)</a>` : ''}</div>` +
      m.posts.map(p => {
        POSTS[p.id] = p;
        const imgs = p.images.length > 1
          ? `<div class="strip">${p.images.map(i => `<img src="${web(i)}" alt="" loading="lazy">`).join('')}</div><div class="strip-hint">Swipe to see all ${p.images.length} slides</div>`
          : `<img src="${web(p.images[0])}" alt="" loading="lazy">`;
        const dl = p.pdf ? `<a class="btn ghost" href="${p.pdf}" download>Download carousel PDF</a>` : `<a class="btn ghost" href="${p.images[0]}" download>Download image</a>`;
        return `<div class="card post ${posted[p.id] ? 'done' : ''}" id="${p.id}">
          <div class="media">${imgs}</div>
          <div class="body">
            <div class="meta"><span class="date">${fmtDate(p.date)}</span><span class="chip n">${esc(p.time)}</span><span class="chip">${esc(p.pillar)}</span><span class="chip n">${esc(p.format)}</span>${p.where ? `<span class="chip n">${esc(p.where)}</span>` : ''}</div>
            <h3>${esc(p.title)}</h3>
            <div class="caption" id="cap-${p.id}">${esc(p.caption)}</div>
            <div class="actions"><button class="btn" data-copy="${p.id}">Copy caption</button>${dl}<button class="btn ghost" data-expand="${p.id}">Show full caption</button></div>
            ${p.script ? `<table class="script"><tr><th>Time</th><th>What you see</th><th>Voiceover</th></tr>${p.script.map(r => `<tr><td>${esc(r[0])}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join('')}</table>` : ''}
            ${(p.checks || []).map(c => `<div class="check">Before posting: ${esc(c)}</div>`).join('')}
            <label class="posted"><input type="checkbox" data-posted="${p.id}" ${posted[p.id] ? 'checked' : ''}> Posted</label>
          </div></div>`;
      }).join('') +
      (nl ? `<h2 style="margin-top:34px">Newsletter</h2><p class="sub">${esc(nl.name)} · ${esc(nl.edition)} · ${esc(nl.where || 'LinkedIn newsletter and email, same edition')}</p>
        <div class="card post" id="newsletter">
          <div class="media"><img src="${nl.coverWeb || nl.cover}" alt=""><div class="actions"><a class="btn ghost" href="${nl.cover}" download>Download cover image</a>${nl.logo ? `<a class="btn ghost" href="${nl.logo}" download>Download newsletter logo</a>` : ''}</div></div>
          <div class="body">
            <div class="meta"><span class="date">${fmtDate(nl.date)}</span><span class="chip n">${esc(nl.time)}</span><span class="chip">Newsletter</span></div>
            <h3>${esc(nl.title)}</h3>
            <div class="caption" id="cap-nl">${esc(nl.body)}</div>
            <div class="actions"><button class="btn" id="nl-copy">Copy newsletter</button><button class="btn ghost" data-expand="nl">Show full newsletter</button></div>
            ${nl.reshare ? `<div class="check grey"><b>Reshare from your profile</b> with this line:<br><span style="white-space:pre-wrap">${esc(nl.reshare)}</span><br><button class="btn ghost sm" style="margin:8px 0 0" id="nl-reshare">Copy reshare line</button></div>` : ''}
            <div class="check"><b>Email version</b><br>Subject: ${esc(nl.email.subject)}<br>Preview line: ${esc(nl.email.preview)}</div>
            ${nl.sources ? `<div class="check grey">Sources: ${nl.sources.map(x => `<a href="${x.url}" target="_blank" rel="noopener">${esc(x.label)}</a>`).join(' · ')}</div>` : ''}
          </div></div>` : '');
    bindPicker(el);
    el.querySelectorAll('[data-copy]').forEach(b => b.onclick = () => copy(POSTS[b.dataset.copy].caption));
    if (nl) $('#nl-copy', el).onclick = () => copy(nl.body);
    if (nl && nl.reshare) $('#nl-reshare', el).onclick = () => copy(nl.reshare);
    el.querySelectorAll('[data-posted]').forEach(c => c.onchange = () => { const d = store.get('fm-posted') || {}; d[c.dataset.posted] = c.checked; store.set('fm-posted', d); c.closest('.card').classList.toggle('done', c.checked); toast(c.checked ? 'Marked as posted' : 'Unmarked'); });
    el.querySelectorAll('[data-expand]').forEach(b => b.onclick = () => {
      const c = $('#cap-' + b.dataset.expand); c.classList.toggle('open');
      b.textContent = c.classList.contains('open') ? 'Collapse' : (b.dataset.expand === 'nl' ? 'Show full newsletter' : 'Show full caption');
    });
  }

  // ---------- Weekly ideas ----------
  function renderIdeas(idx = 0) {
    const weeks = window.WEEKLY_IDEAS || [], el = $('#ideas');
    if (!weeks.length) { el.innerHTML = '<h2>Ideas for next week</h2><p class="sub">New ideas appear here every Friday.</p>'; return; }
    const w = weeks[idx];
    el.innerHTML = `<h2>Ideas for next week</h2><p class="sub">Fresh ideas every Friday. Swap any scheduled post if one of these fits better.</p>
      <div class="weeksel">${weeks.slice(0, 8).map((x, i) => `<button data-w="${i}" class="${i === idx ? 'on' : ''}">${esc(x.week)}</button>`).join('')}</div>
      <div class="intro"><b>Week of ${esc(w.week)}</b> · published ${esc(w.published)}</div>` +
      w.ideas.map((d, i) => {
        const rp = POSTS[d.replaces];
        return `<div class="card idea">
          <div class="meta"><span class="chip">Idea ${i + 1}</span>${rp ? `<span class="chip n">Could replace: ${fmtDate(rp.date)} post</span>` : ''}</div>
          <div class="trend">${esc(d.trend)}</div><div class="why">${esc(d.why)}</div>
          ${d.source ? `<div class="src">Source: <a href="${d.source.url}" target="_blank" rel="noopener">${esc(d.source.label)}</a></div>` : ''}
          <div class="caption" id="idea-${idx}-${i}">${esc(d.caption)}</div>
          <div class="actions"><button class="btn" data-ic="${i}">Copy caption</button><button class="btn ghost" data-ie="${idx}-${i}">Show full caption</button></div>
        </div>`;
      }).join('');
    el.querySelectorAll('[data-w]').forEach(b => b.onclick = () => renderIdeas(+b.dataset.w));
    el.querySelectorAll('[data-ic]').forEach(b => b.onclick = () => copy(w.ideas[+b.dataset.ic].caption));
    el.querySelectorAll('[data-ie]').forEach(b => b.onclick = () => { const c = $('#idea-' + b.dataset.ie); c.classList.toggle('open'); b.textContent = c.classList.contains('open') ? 'Collapse' : 'Show full caption'; });
  }

  // ---------- Performance ----------
  const fmt = n => n == null ? '–' : Number(n).toLocaleString('en-IN');
  function renderReport(idx = 0) {
    const R = window.STUDIO_REPORTS || [], el = $('#report');
    if (!R.length) { el.innerHTML = '<h2>Performance</h2><p class="sub">The first monthly report appears here at the end of the month.</p>'; return; }
    const r = R[idx];
    el.innerHTML = `<h2>Performance</h2><p class="sub">A report at the end of every month: what worked, what didn't, what we change, and how the audience is growing.</p>
      ${R.length > 1 ? `<div class="weeksel">${R.map((x, i) => `<button data-r="${i}" class="${i === idx ? 'on' : ''}">${esc(x.label)}</button>`).join('')}</div>` : ''}
      <div class="intro"><b>${esc(r.label)}</b> · measured ${esc(r.measured)}<br>${esc(r.headline)}</div>
      <div class="stats">${r.followers.map(f => `<div class="card stat"><div class="l">${esc(f.name)}</div><div class="n">${fmt(f.now)} <span style="font-size:15px;color:var(--muted);font-weight:600">followers</span></div><div class="d">${f.change == null ? esc(f.note) : (f.change >= 0 ? '+' : '') + fmt(f.change) + ' this month'}</div></div>`).join('')}</div>
      <div class="card"><div class="tblwrap"><table class="tbl"><tr><th>Date</th><th>Post</th><th>Where</th><th>Type</th><th style="text-align:right">Impressions</th><th style="text-align:right">Reactions</th><th style="text-align:right">Comments</th></tr>
        ${r.posts.map(p => `<tr class="${p.best ? 'best' : p.worst ? 'worst' : ''}"><td>${esc(p.date)}</td><td>${esc(p.title)}${p.note ? `<div style="font-size:12px;color:var(--muted)">${esc(p.note)}</div>` : ''}</td><td>${esc(p.where)}</td><td>${esc(p.type)}</td><td class="num">${fmt(p.impressions)}</td><td class="num">${fmt(p.reactions)}</td><td class="num">${fmt(p.comments)}</td></tr>`).join('')}
      </table><div class="legend">Green edge: best performers · Red edge: weakest · – means not recorded</div></div></div>
      <div class="cols">
        <div class="card"><h3>What worked</h3><ul>${r.worked.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>
        <div class="card"><h3>What didn't</h3><ul>${r.didnt.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>
        <div class="card"><h3>What we're changing</h3><ul>${r.changes.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>
      </div>
      ${r.next ? `<div class="check grey" style="margin-top:20px">Next: ${esc(r.next)}</div>` : ''}`;
    el.querySelectorAll('[data-r]').forEach(b => b.onclick = () => renderReport(+b.dataset.r));
  }

  // ---------- Share with Roshan ----------
  function renderInbox() {
    const el = $('#inbox'), cfg = window.STUDIO_CONFIG || {};
    const wa = t => `https://wa.me/${cfg.whatsapp}?text=${encodeURIComponent(t)}`;
    const cards = [
      ['Site photos or a video', 'A shutdown, an installation, the team on site. Send it on WhatsApp with one line on what it shows and whether the client has cleared it.', 'Hi Roshan, sharing photos for FEMNCO LinkedIn: '],
      ['A project milestone', 'A handover, a commissioning, a new order or a happy client. Project stories are among our best posts.', 'Hi Roshan, a FEMNCO milestone for LinkedIn: '],
      ['An event or a visit', 'An exhibition, a conference, a client visit or a trip abroad. Personal posts from events reach the most people.', 'Hi Roshan, an event/visit for LinkedIn: '],
      ['A question or an idea', 'Something a client asked, a problem you saw on site, or a view you want to share.', 'Hi Roshan, an idea for a FEMNCO post: ']];
    el.innerHTML = `<h2>Share with Roshan</h2>
      <p class="sub">Real moments from FEMNCO's work make the best posts. Tap a card to send it on WhatsApp.</p>
      <div class="share">${cards.map(c => `<div class="card sharecard"><h3>${esc(c[0])}</h3><p>${esc(c[1])}</p><a class="btn" href="${wa(c[2])}" target="_blank" rel="noopener">Send on WhatsApp</a></div>`).join('')}
      ${cfg.photosUrl ? `<div class="card sharecard"><h3>Photo folder</h3><p>For many photos or large videos, upload them to the shared folder instead.</p><a class="btn" href="${cfg.photosUrl}" target="_blank" rel="noopener">Open photo folder</a></div>` : ''}</div>
      <p class="hint" style="margin-top:4px">Please don't share client drawings, prices or anything under NDA.</p>`;
  }

  function renderAll() { renderPlan(); renderIdeas(0); renderReport(0); }

  // Tabs
  document.querySelectorAll('#tabs button').forEach(b => b.onclick = () => {
    document.querySelectorAll('#tabs button').forEach(x => x.classList.toggle('on', x === b));
    document.querySelectorAll('main section').forEach(s => s.classList.toggle('on', s.id === b.dataset.t));
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  (async function init() {
    await loadScript('config.js');
    await loadScript('data/manifest.js');
    const ids = window.STUDIO_MANIFEST || [];
    for (const id of ids) await loadScript(`data/months/${id}.js`);
    await loadScript('data/weekly-ideas.js');
    await loadScript('data/reports.js');
    MONTHS = ids.map(id => (window.STUDIO_MONTHS || {})[id]).filter(Boolean);
    if (!MONTHS.length) { $('#plan').innerHTML = '<p class="sub">Content is on its way.</p>'; return; }
    MONTHS.forEach(m => m.posts.forEach(p => POSTS[p.id] = p));
    const saved = store.get('fm-month');
    const now = new Date().toISOString().slice(0, 7);
    current = MONTHS.some(m => m.id === saved) ? saved : (MONTHS.some(m => m.id === now) ? now : MONTHS[MONTHS.length - 1].id);
    renderAll(); renderInbox();
  })();
})();
