import express from "express";

const app = express();
app.use(express.json());

app.get("/api/health", (_req, res) => {
  res.json({ ok: true, ts: new Date().toISOString() });
});

const PORT = process.env.API_PORT || 4000;
const HOST = process.env.HOST || "127.0.0.1";

app.listen(PORT, () => {
  console.log(`API running on http://localhost:${PORT}`);
});
