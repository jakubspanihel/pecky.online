// Pomocné funkce pro sběr příspěvků z FB profilu přes zachycené GraphQL odpovědi.
// Vkládá se do stránky profilu (javascript_tool) HNED po načtení, PŘED nastavením filtru Rok/Měsíc.
// Použití: viz SKILL.md. Po scrollování: fbBuild('2026-09') -> window.__M['2026-09'] (JSON řádky), fbRead(ym, od, do) čte po kouscích.
if (!window.__G) {
  window.__G = [];
  const of = window.fetch;
  window.fetch = async function (...a) {
    const r = await of.apply(this, a);
    try { const u = (a[0] && a[0].url) || a[0]; if (/graphql/.test(u)) r.clone().text().then(t => window.__G.push(t)); } catch (e) {}
    return r;
  };
  const ox = XMLHttpRequest.prototype.open;
  XMLHttpRequest.prototype.open = function (m, u) {
    this.addEventListener('load', () => { try { if (/graphql/.test(u)) window.__G.push(this.responseText); } catch (e) {} });
    return ox.apply(this, arguments);
  };
}
window.findKey = function (o, key, skip = []) {
  const res = [];
  (function rec(x) { if (!x || typeof x !== 'object') return; for (const k in x) { if (skip.includes(k)) continue; if (k === key) res.push(x[k]); rec(x[k]); } })(o);
  return res;
};
// Všechny Story objekty (post_id + creation_time) ze zachycených odpovědí; duplicity sloučit, ponechat delší.
window.parseG = function () {
  const m = new Map();
  (function rec(x) {
    if (!x || typeof x !== 'object') return;
    if (x.__typename === 'Story' && x.post_id && x.creation_time) {
      const old = m.get(x.post_id);
      if (!old || JSON.stringify(x).length > JSON.stringify(old).length) m.set(x.post_id, x);
    }
    for (const k in x) if (k !== 'attached_story') rec(x[k]);
  })(window.__G.flatMap(t => t.split('\n').map(l => { try { return JSON.parse(l); } catch (e) { return null; } })));
  return m;
};
window.fbOldest = () => { const c = [...parseG().values()].map(s => s.creation_time); return c.length ? new Date(Math.min(...c) * 1000).toISOString() : null; };
// scrollování po ~30 s (nástroj vyprší ~40 s); vrací nejstarší čas -> opakovat, dokud není před 1. dnem měsíce
window.fbSlice = async function (steps = 8) {
  for (let i = 0; i < steps; i++) { window.scrollBy(0, 2500); await new Promise(r => setTimeout(r, 3500)); }
  return { posts: parseG().size, oldest: fbOldest() };
};
const strip = u => { try { const x = new URL(u); return x.origin + x.pathname; } catch (e) { return null; } };
const prague = ct => new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Prague', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).format(new Date(ct * 1000)).replace(' ', 'T');
const NOISE = /autoplay|inline|games_app|click_to_watch|fallback/;
window.fbBuild = function (ym) {
  const S = [...parseG().values()].sort((a, b) => b.creation_time - a.creation_time);
  const byUrl = new Map(S.map(s => [(s.permalink_url || '').split('?')[0], s]));
  const one = s => {
    const own = k => findKey(s, k, ['attached_story', 'top_level_comments', 'comments']);
    const msg = (own('message').find(x => x && typeof x.text === 'string') || {}).text || null;
    const styles = [...new Set(own('style_list').flat())].filter(x => !NOISE.test(x));
    const kind = s.attached_story ? 'sdílený příspěvek' : styles.includes('video') ? 'video' : styles.includes('album') ? 'album' : styles.includes('cover_photo') ? 'změna úvodní fotky' : styles.includes('photo') ? 'foto' : styles.includes('share') ? 'odkaz' : styles.includes('event') ? 'událost' : 'text';
    const cc = findKey(s, 'comment_rendering_instance').map(c => c && c.comments && c.comments.total_count).find(x => x != null);
    const sh = findKey(s, 'share_count').map(c => c && c.count).find(x => x != null);
    const rc = (findKey(s, 'feedback').find(f => f && f.reaction_count) || {}).reaction_count;
    const o = { id: s.post_id, url: strip(s.permalink_url), published: prague(s.creation_time), type: kind, text: msg };
    let shared = null;
    if (s.attached_story) {
      const u = strip(s.attached_story.permalink_url || ''); const m = byUrl.get(u); const mm = u && u.match(/facebook\.com\/([^\/]+)\//);
      shared = { url: u, page: mm ? mm[1] : null, post_id: m ? m.post_id : null, published: m ? prague(m.creation_time) : null };
    }
    o.shared_from = shared;
    const att = (s.attachments || []).map(a => ({ title: findKey(a, 'title_with_entities').map(x => x && x.text).find(Boolean) || null, url: findKey(a, 'external_url').find(Boolean) || null, count: findKey(a, 'all_subattachments').map(x => x && x.count).find(x => x != null) }));
    const links = att.filter(a => a.title || (a.url && !/facebook\.com/.test(a.url))).map(a => Object.fromEntries(Object.entries({ title: a.title, url: a.url && strip(a.url) }).filter(([k, v]) => v)));
    if (links.length) o.attachments = links;
    const mc = att.map(a => a.count).find(x => x != null); if (mc != null) o.media_count = mc;
    o.reactions = rc && rc.count != null ? rc.count : null; o.comments = cc ?? null; o.shares = sh ?? null;
    return o;
  };
  const all = S.map(one).filter(p => p.published.startsWith(ym));
  window.__M = window.__M || {};
  window.__M[ym] = all.map(o => JSON.stringify(o)).join(',\n');
  return { ym, posts: all.length, chars: window.__M[ym].length };
};
// Výstup nástroje blokuje URL s query stringem -> ? & = se escapují; při zápisu souboru vrátit ‹Q›→? ‹E›→= ‹A›→&
window.R = s => s.replace(/\?/g, '‹Q›').replace(/&/g, '‹A›').replace(/=/g, '‹E›');
// Čtení po kouscích (výstup jednoho volání ~6 kB): fbRead('2026-09', 0) -> R(__M[ym].slice(0,900)), další 900, 1800, …
window.fbRead = (ym, from, n = 900) => R(window.__M[ym].slice(from, from + n));
