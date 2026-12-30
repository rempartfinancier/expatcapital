#!/usr/bin/env node
/**
 * Images de partage (1200×630) de toutes les pages, dans assets/og/.
 *
 *   node outils/og/generer.mjs          seulement les pages nouvelles ou modifiées
 *   node outils/og/generer.mjs --tout   tout refaire
 *
 * À lancer après l'ajout d'une page ou le changement d'un titre, puis committer
 * assets/og/, outils/og/manifeste.json et site/. Il faut Node 22+ et Google
 * Chrome (variable CHROME_PATH sinon). Le script lance build.py, lit le titre
 * de chaque page dans site/, dessine les images, relance build.py et vérifie
 * les balises og:image et twitter:image sur le HTML généré.
 */
import { execFileSync, spawn } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, readdirSync } from "node:fs";
import { mkdir, mkdtemp, readFile, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { PHOTOS, TITRES, choisirPhotos, fichierOg, mention } from "./regles.mjs";

const ICI = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.resolve(ICI, "../..");
const SITE = "https://expatcapital.fr";
const CHROME = process.env.CHROME_PATH ?? "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const TOUT = process.argv.includes("--tout");
const abs = (...p) => path.join(RACINE, ...p);
const pause = (ms) => new Promise((r) => setTimeout(r, ms));
const empreinte = (x) => createHash("sha1").update(x).digest("hex").slice(0, 12);
const construire = () => execFileSync("python3", [abs("build.py")], { cwd: RACINE, stdio: ["ignore", "ignore", "inherit"] });

// ── Page de crédits, tenue à partir de la table des photos ────────────────
const lignes = Object.values(PHOTOS)
  .sort((a, b) => a.sujet.localeCompare(b.sujet, "fr"))
  .map((p) => `- ${p.sujet} : ${p.source ? `[${p.auteur}](${p.source.replace(/\(/g, "%28").replace(/\)/g, "%29")})` : p.auteur}, ${p.licence}`);
await writeFile(
  abs("contenu/pages/credits-photos.md"),
  `---
title: Crédits photos des images de partage
description: Auteurs et licences des photographies utilisées dans les aperçus qui s'affichent quand une page d'Expat Capital est partagée sur un réseau social.
url: /credits-photos/
type: page
---

Quand une page de ce site est partagée sur un réseau social ou dans une messagerie, l'aperçu montre une photographie recadrée, le titre de la page et notre nom. Ces photographies sont listées ci-dessous avec leur auteur et leur licence.

${lignes.join("\n")}
`,
);
construire();

// ── Pages : titre lu dans le HTML généré ──────────────────────────────────
const entites = (s) =>
  s.replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
const balises = (html, nom) =>
  [...html.matchAll(new RegExp(`<meta (?:property|name)="${nom}" content="([^"]*)"`, "g"))].map((m) => entites(m[1]));
const typo = (s) =>
  s
    .replace(/'/g, "’")
    .replace(/« /g, "«\u00a0")
    .replace(/(\d) (?=\d{3}(?!\d))/g, "$1\u202f")

const fichiers = readdirSync(abs("site"), { recursive: true })
  .filter((f) => f === "404.html" || (path.basename(f) === "index.html" && !f.startsWith("assets")))
  .sort();
const cheminDe = (f) => (f === "404.html" ? "/404.html" : "/" + f.slice(0, -"index.html".length));
const pages = [];
for (const f of fichiers) {
  const html = await readFile(abs("site", f), "utf8");
  const chemin = cheminDe(f);
  const titre = TITRES[chemin] ?? entites(html.match(/<title>([^<]*)</)?.[1] ?? "").replace(/\s*[|–-]\s*Expat Capital\s*$/i, "").trim();
  if (!titre) throw new Error(`${chemin} n'a pas de titre`);
  pages.push({ chemin, titre, fichier: f });
}

// ── Chrome piloté par le protocole de débogage (aucune dépendance) ────────
const travail = await mkdtemp(path.join(tmpdir(), "og-"));
const gabarit = await readFile(path.join(ICI, "gabarit.html"), "utf8");
const chrome = spawn(
  CHROME,
  ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--allow-file-access-from-files", "--remote-debugging-port=0", `--user-data-dir=${path.join(travail, "profil")}`, "about:blank"],
  { stdio: "ignore" },
);
// Chrome ne doit pas survivre à une erreur.
process.on("exit", () => chrome.kill());
let port;
for (let i = 0; i < 150 && !port; i++) {
  await pause(100);
  port = await readFile(path.join(travail, "profil/DevToolsActivePort"), "utf8")
    .then((t) => t.split("\n")[0])
    .catch(() => undefined);
}
if (!port) throw new Error("Chrome n'a pas démarré");
const cibles = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
const ws = new WebSocket(cibles.find((c) => c.type === "page").webSocketDebuggerUrl);
await new Promise((ok, ko) => ((ws.onopen = ok), (ws.onerror = ko)));
let numero = 0;
const enAttente = new Map();
ws.onmessage = ({ data }) => {
  const m = JSON.parse(data);
  const promesse = enAttente.get(m.id);
  if (!promesse) return;
  enAttente.delete(m.id);
  if (m.error) promesse.ko(new Error(m.error.message));
  else promesse.ok(m.result);
};
const cdp = (method, params = {}) =>
  new Promise((ok, ko) => {
    enAttente.set(++numero, { ok, ko });
    ws.send(JSON.stringify({ id: numero, method, params }));
  });
const evaluer = async (expression) => {
  const r = await cdp("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description);
  return r.result.value;
};
await cdp("Emulation.setDeviceMetricsOverride", { width: 1200, height: 630, deviceScaleFactor: 1, mobile: false });
await cdp("Page.navigate", { url: pathToFileURL(path.join(ICI, "gabarit.html")).href });
for (let i = 0; i < 100 && !(await evaluer("typeof window.rendre === 'function'")); i++) await pause(100);

// ── Rendu ─────────────────────────────────────────────────────────────────
const fichierManifeste = path.join(ICI, "manifeste.json");
const ancien = await readFile(fichierManifeste, "utf8").then(JSON.parse).catch(() => ({}));
const manifeste = {};
const debordements = [];
const sha = {};
for (const [id, p] of Object.entries(PHOTOS)) sha[id] = empreinte(await readFile(abs(p.fichier)));
let faites = 0;

async function produire(cle, nom, { photo, titre, droite, risque }) {
  const p = PHOTOS[photo];
  const donnees = { titre: typo(titre), droite: typo(droite), risque, credit: p.credit, position: p.position ?? "50% 50%" };
  const sortie = abs("assets/og", nom);
  manifeste[cle] = empreinte(JSON.stringify([donnees, sha[photo], gabarit]));
  if (!TOUT && ancien[cle] === manifeste[cle] && existsSync(sortie)) return;
  const r = await evaluer(`window.rendre(${JSON.stringify({ ...donnees, src: pathToFileURL(abs(p.fichier)).href })})`);
  if (!r.ok || r.hauteurPhoto < 300) debordements.push(cle);
  // Sous 150 Ko, le seuil de poids de build.py.
  let image;
  for (const quality of [78, 68, 58, 48]) {
    const { data } = await cdp("Page.captureScreenshot", { format: "jpeg", quality });
    image = Buffer.from(data, "base64");
    if (image.length <= 150 * 1024) break;
  }
  await mkdir(path.dirname(sortie), { recursive: true });
  await writeFile(sortie, image);
  if (++faites % 50 === 0) console.log(`… ${faites} images`);
}

const photos = choisirPhotos(pages.map((p) => p.chemin));
for (const { chemin, titre } of pages) await produire(chemin, fichierOg(chemin), { photo: photos[chemin], titre, ...mention(chemin) });
// Image de secours pour une page pas encore générée.
await produire("secours", "defaut.jpg", { photo: "aile", titre: "Patrimoine et protection des Français à l’étranger", droite: "", risque: false });
// Pages supprimées : leur image part aussi.
for (const cle of Object.keys(ancien))
  if (!(cle in manifeste)) await rm(abs("assets/og", fichierOg(cle)), { force: true });
await writeFile(fichierManifeste, JSON.stringify(Object.fromEntries(Object.entries(manifeste).sort()), null, 2) + "\n");

ws.close();
chrome.kill();
await new Promise((r) => chrome.once("exit", r));
await rm(travail, { recursive: true, force: true });

// ── Second build puis vérification des balises ────────────────────────────
construire();
function dimensionsJpeg(b) {
  for (let i = 2; i < b.length; i += 2 + b.readUInt16BE(i + 2))
    if (b[i + 1] >= 0xc0 && b[i + 1] <= 0xc2) return `${b.readUInt16BE(i + 7)}x${b.readUInt16BE(i + 5)}`;
}
const erreurs = [];
const distinctes = new Set();
for (const { chemin, fichier } of pages) {
  const html = await readFile(abs("site", fichier), "utf8");
  const nom = fichierOg(chemin);
  for (const balise of ["og:image", "twitter:image"]) {
    const vu = balises(html, balise);
    if (vu.length !== 1 || !vu[0].startsWith(`${SITE}/assets/og/${nom}?v=`)) erreurs.push(`${chemin} : ${balise} = ${vu.join(" + ")}`);
    else distinctes.add(vu[0]);
  }
  const image = await readFile(abs("site/assets/og", nom)).catch(() => null);
  if (!image) erreurs.push(`${chemin} : image absente de site/`);
  else if (dimensionsJpeg(image) !== "1200x630") erreurs.push(`${chemin} : image ${dimensionsJpeg(image)}`);
}
console.log(`${pages.length} pages, ${distinctes.size} images distinctes, ${faites} images (re)faites.`);
if (debordements.length) console.warn(`Titre trop long :\n  ${debordements.join("\n  ")}`);
if (erreurs.length) {
  console.error(`${erreurs.length} erreurs :\n  ${erreurs.slice(0, 20).join("\n  ")}`);
  process.exit(1);
}
console.log("og:image et twitter:image vérifiées sur toutes les pages, 1200×630.");
process.exit(0);
