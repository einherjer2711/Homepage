// pastfive: Sonntags-Zeitgeber für den Podcast „Kopf auf Umwegen“.
// Läuft als Cloudflare-Worker „pastfive-sonntag“ (eingerichtet 21.12.2026).
// Zeitplan (Cron, UTC): "1 5 * * SUN" und "1 6 * * SUN" → immer einer davon um 07:01 Wiener Zeit
// (Sommer bzw. Winter); ein Lauf ohne fällige Folge ändert nichts.
// Startet auf GitHub „Website veröffentlichen“ (pages.yml) auf main.
// Der Schlüssel steht als Geheimnis GITHUB_TOKEN im Worker (Fine-grained Token, nur Repo Homepage,
// „Actions: Read and write“), nie im Code. Diese Datei ist nur die Kopie zum Nachlesen – sie wird nicht veröffentlicht.
export default {
  async scheduled(event, env, ctx) {
    ctx.waitUntil(starten(env));
  },
  async fetch() {
    return new Response("pastfive Sonntags-Zeitgeber", { status: 200 });
  },
};

async function starten(env) {
  const antwort = await fetch(
    "https://api.github.com/repos/einherjer2711/Homepage/actions/workflows/pages.yml/dispatches",
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${env.GITHUB_TOKEN}`,
        Accept: "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "pastfive-sonntags-zeitgeber",
      },
      body: JSON.stringify({ ref: "main" }),
    }
  );
  if (antwort.status !== 204) {
    throw new Error(`GitHub antwortete ${antwort.status}: ${await antwort.text()}`);
  }
}
