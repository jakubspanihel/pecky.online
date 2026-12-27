import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import worker, { type Env } from "../src/index.ts";

const root = new URL("../../../", import.meta.url);
globalThis.fetch = (async (input: any) => {
  const url = typeof input === "string" ? input : input.url;
  if (url.startsWith("https://site.test/")) {
    const path = url.replace("https://site.test/", "").split("?")[0];
    return new Response(readFileSync(new URL(path, root)), { headers: { "Content-Type": "application/json" } });
  }
  throw new Error("neočekávané volání " + url); // MCP nesmí volat Claude API
}) as typeof fetch;

const env = (over: Partial<Env> = {}) => ({ SITE_URL: "https://site.test", ALLOWED_ORIGINS: "https://dopecek.cz", ...over }) as Env;
const rpc = (body: unknown, headers: Record<string, string> = {}) =>
  new Request("https://w.test/mcp", { method: "POST", headers: { "Content-Type": "application/json", ...headers }, body: JSON.stringify(body) });
const legacy = (method: string, params?: unknown) => rpc({ jsonrpc: "2.0", id: 1, method, params });
const meta = { "io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientCapabilities": {} };
const modern = (method: string, params: any = {}, headers: Record<string, string> = {}) =>
  rpc(
    { jsonrpc: "2.0", id: 1, method, params: { ...params, _meta: meta } },
    { "MCP-Protocol-Version": "2026-07-28", "Mcp-Method": method, ...(params.name ? { "Mcp-Name": params.name } : {}), ...headers },
  );
const run = async (req: Request, e = env()) => {
  const r = await worker.fetch(req, e);
  const t = await r.text();
  return { status: r.status, body: t ? JSON.parse(t) : undefined };
};

test("starší klient: initialize, oznámení, seznam nástrojů", async () => {
  const i = await run(legacy("initialize", { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "t", version: "1" } }));
  assert.equal(i.body.result.protocolVersion, "2025-06-18");
  assert.deepEqual(i.body.result.capabilities, { tools: {} });
  assert.equal((await run(rpc({ jsonrpc: "2.0", method: "notifications/initialized" }))).status, 202);
  const l = await run(legacy("tools/list"));
  assert.equal(l.body.result.tools.length, 7);
  assert.equal(l.body.result.resultType, undefined);
});

test("nový klient: server/discover a tools/list s údaji o cache", async () => {
  const d = await run(modern("server/discover"));
  assert.equal(d.status, 200);
  assert.equal(d.body.result.resultType, "complete");
  assert.deepEqual(d.body.result.supportedVersions, ["2026-07-28"]);
  const l = await run(modern("tools/list"));
  assert.equal(l.body.result.cacheScope, "public");
});

test("nový klient: chyby hlaviček, verze a metody", async () => {
  const h = await run(modern("tools/list", {}, { "Mcp-Method": "jine" }));
  assert.deepEqual([h.status, h.body.error.code], [400, -32020]);
  const v = await run(
    rpc(
      { jsonrpc: "2.0", id: 1, method: "tools/list", params: { _meta: { ...meta, "io.modelcontextprotocol/protocolVersion": "2030-01-01" } } },
      { "MCP-Protocol-Version": "2030-01-01", "Mcp-Method": "tools/list" },
    ),
  );
  assert.deepEqual([v.status, v.body.error.code], [400, -32022]);
  const m = await run(modern("nic"));
  assert.deepEqual([m.status, m.body.error.code], [404, -32601]);
});

test("volání nástrojů nad skutečnými daty, odkazy jsou absolutní", async () => {
  const calls: [string, object][] = [
    ["hledej_text", { dotaz: "tělocvična" }],
    ["osoba", { jmeno: "starosta" }],
    ["slozeni", { organ: "rada" }],
    ["jednani", { typ: "rada", nejnovejsi: true }],
    ["uredni_deska", { hledej: "záměr" }],
    ["pocet_bodu", { klicova_slova: "tělocvična" }],
  ];
  for (const [name, args] of calls) {
    const r = await run(modern("tools/call", { name, arguments: args }));
    assert.equal(r.body.result.isError, false, name);
    const zdroje = JSON.parse(r.body.result.content[1].text).zdroje;
    for (const z of zdroje) assert.match(z.url, /^https:\/\//, name);
    assert.doesNotMatch(r.body.result.content[0].text, /"url":"\//, name);
  }
  const j = await run(legacy("tools/call", { name: "jednani", arguments: { typ: "rada", nejnovejsi: true } }));
  const id = JSON.parse(j.body.result.content[0].text).jednani[0].id;
  const c = await run(legacy("tools/call", { name: "cti_dokument", arguments: { id } }));
  assert.equal(c.body.result.isError, false);
});

test("neznámý nástroj, limit, cizí Origin, GET", async () => {
  assert.equal((await run(legacy("tools/call", { name: "nic" }))).body.error.code, -32602);
  const limited = env({ MCP_LIMIT: { limit: async () => ({ success: false }) } as any });
  assert.equal((await run(legacy("tools/call", { name: "osoba", arguments: { jmeno: "x" } }), limited)).status, 429);
  assert.equal((await run(legacy("tools/list"), limited)).status, 200);
  assert.equal((await worker.fetch(rpc({}, { Origin: "https://evil.example" }), env())).status, 403);
  assert.equal((await worker.fetch(new Request("https://w.test/mcp"), env())).status, 405);
});
