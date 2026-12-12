// Saves every lesson in the Dr Fatima AKP course (All Systems, Recalls, Mocks) to one text file.
// Use: open the course Curriculum page while logged in, open the Console (Cmd+Option+J), paste this, press Enter.
// It only reads pages you can already open, one every 2.5 seconds, then downloads fatima-course.txt.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const exp = [...document.querySelectorAll('a,button,span')].find(e => /expand all sections/i.test(e.textContent || ''));
  if (exp) { exp.click(); await sleep(1500); }
  const links = [...new Set([...document.querySelectorAll('a[href]')]
    .map(a => a.href.split('#')[0])
    .filter(h => h.startsWith(location.origin) && /\/(lessons?|quizzes?|quiz|topics?)\//i.test(h)))];
  console.log('Found ' + links.length + ' lessons. Starting…');
  if (!links.length) { console.log('No lesson links found. Make sure you are on the Curriculum tab.'); return; }
  const out = [], bad = [];
  for (let i = 0; i < links.length; i++) {
    const u = links[i];
    try {
      const r = await fetch(u, { credentials: 'include' });
      if (!r.ok) { bad.push(u + ' (' + r.status + ')'); if (r.status === 429 || r.status === 403) await sleep(60000); continue; }
      const d = new DOMParser().parseFromString(await r.text(), 'text/html');
      d.querySelectorAll('script,style,nav,header,footer,noscript').forEach(e => e.remove());
      const main = d.querySelector('.content-item-description, .lp-content-area .content-item-wrap, .learn-press-content-item-summary, #learn-press-content-item, article, main') || d.body;
      const title = (d.querySelector('h1, .course-item-title') || {}).textContent || u;
      out.push('===== ' + title.trim() + ' =====\n' + u + '\n\n' + main.innerText.replace(/\n{3,}/g, '\n\n').trim() + '\n');
      console.log((i + 1) + '/' + links.length + ' ✓ ' + title.trim());
    } catch (e) { bad.push(u + ' (' + e.message + ')'); }
    await sleep(2500);
  }
  if (bad.length) out.push('===== NOT SAVED =====\n' + bad.join('\n'));
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([out.join('\n\n')], { type: 'text/plain' }));
  a.download = 'fatima-course.txt'; document.body.appendChild(a); a.click();
  console.log('Done: ' + (links.length - bad.length) + ' saved, ' + bad.length + ' not saved. File: fatima-course.txt in Downloads.');
})();
