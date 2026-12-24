// Vydává PDF z R2. Klíč objektu = cesta pod noviny/Data/, např. "PN 2008/2008-10.pdf".
// Umí HEAD, ETag a částečné stahování (Range), které prohlížeče PDF používají.
const PREDPONA = '/noviny/Data/';

export default {
  async fetch(request, env) {
    if (request.method !== 'GET' && request.method !== 'HEAD') {
      return new Response('Method not allowed', { status: 405, headers: { allow: 'GET, HEAD' } });
    }
    let cesta;
    try { cesta = decodeURIComponent(new URL(request.url).pathname); }
    catch { return new Response('Bad request', { status: 400 }); }
    if (!cesta.startsWith(PREDPONA) || !cesta.endsWith('.pdf')) return new Response('Not found', { status: 404 });

    const klic = cesta.slice(PREDPONA.length);
    const volby = { range: request.headers, onlyIf: request.headers };
    // wrangler r2 object put ukládá klíč s mezerou zakódovaný („PN%202008/…“)
    const objekt = await env.PDF.get(klic, volby) || await env.PDF.get(encodeURI(klic), volby);
    if (!objekt) return new Response('Not found', { status: 404 });

    const h = new Headers();
    objekt.writeHttpMetadata(h);
    h.set('content-type', 'application/pdf');
    h.set('content-disposition', 'inline');
    h.set('etag', objekt.httpEtag);
    h.set('accept-ranges', 'bytes');
    h.set('cache-control', 'public, max-age=86400');
    h.set('access-control-allow-origin', '*');

    if (!objekt.body) return new Response(null, { status: 304, headers: h });

    let status = 200;
    let delka = objekt.size;
    const r = objekt.range;
    if (request.headers.has('range') && r) {
      const od = r.suffix !== undefined ? Math.max(objekt.size - r.suffix, 0) : (r.offset || 0);
      delka = Math.min(r.length ?? objekt.size - od, objekt.size - od);
      h.set('content-range', `bytes ${od}-${od + delka - 1}/${objekt.size}`);
      status = 206;
    }
    h.set('content-length', String(delka));
    return new Response(request.method === 'HEAD' ? null : objekt.body, { status, headers: h });
  },
};
