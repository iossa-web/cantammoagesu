// Riceve nome, cognome, email da chi scarica i materiali e li salva in Redis (REST).
// Variabili d'ambiente: UPSTASH_REDIS_REST_URL + UPSTASH_REDIS_REST_TOKEN, oppure KV_REST_API_URL + KV_REST_API_TOKEN.
const URL_ = process.env.UPSTASH_REDIS_REST_URL || process.env.KV_REST_API_URL;
const TOKEN = process.env.UPSTASH_REDIS_REST_TOKEN || process.env.KV_REST_API_TOKEN;
const clean = (s, n) => String(s || "").replace(/[\u0000-\u001f<>]/g, " ").trim().slice(0, n);
async function redis(cmd) {
  const r = await fetch(URL_, { method: "POST", headers: { Authorization: "Bearer " + TOKEN, "Content-Type": "application/json" }, body: JSON.stringify(cmd) });
  if (!r.ok) throw new Error("redis " + r.status);
  return r.json();
}
module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") return res.status(405).json({ ok: false });
  if (!URL_ || !TOKEN) return res.status(503).json({ ok: false, error: "not_configured" });
  let b = req.body;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  b = b || {};
  if (b.website) return res.status(200).json({ ok: true }); // honeypot
  const nome = clean(b.nome, 80), cognome = clean(b.cognome, 80), email = clean(b.email, 160).toLowerCase();
  if (!nome || !cognome || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || b.consent !== true) return res.status(400).json({ ok: false, error: "invalid" });
  try {
    const key = "contact:" + email;
    await redis(["HSETNX", key, "created", new Date().toISOString()]);
    await redis(["HSET", key, "email", email, "nome", nome, "cognome", cognome, "consent_comunicazioni", "true", "consent_at", new Date().toISOString(), "lang", clean(b.lang, 5), "file", clean(b.file, 200)]);
    await redis(["SADD", "contacts", email]);
    return res.status(200).json({ ok: true });
  } catch (e) {
    return res.status(500).json({ ok: false, error: "store" });
  }
};
