/**
 * Photos, choix d'une photo par page et mention du bandeau des images de partage.
 * Droits : seulement la licence Unsplash (assets/photos/CREDITS.md), le CC0 ou le
 * domaine public (Wikimedia Commons), et les photos prises sur place en Colombie.
 */
const UNSPLASH = "Unsplash";
const COMMONS = "https://commons.wikimedia.org/wiki/File:";
const U = "https://unsplash.com/photos/";

/** Photos déjà dans le site (assets/photos/) : [fichier, auteur, id Unsplash, sujet, position]. */
const SITE = {
  hopital: ["article-rapatriement", "Tasha Kostyuk", "Pk-KuizxQv8", "Couloir d'hôpital"],
  bibliotheque: ["article-succession", "Michael D Beckwith", "4THEX1aryF0", "Bibliothèque"],
  aile: ["hub-assurances", "Johny Goerend", "KB9r_hTzyeQ", "Aile d'avion au-dessus des nuages"],
  escalier: ["hub-epargne", "Kate Kasiutich", "nrzV9ewQsbQ", "Escalier en forêt", "50% 65%"],
  colonnes: ["hub-fiscalite", "Paulina Milde-Jachowska", "v59Nek15a4o", "Colonnes", "50% 30%"],
  parapluie: ["hub-protection", "freddie marriage", "mYOea-xnu-k", "Parapluie sous la pluie"],
  "new-york": ["zone-amerique-du-nord", "Luca Bravo", "_QdFx92MO2U", "New York au crépuscule"],
  tokyo: ["zone-asie-pacifique", "Louie Martinez", "IocJwyqRv3M", "Tokyo"],
  paris: ["zone-europe", "Luca Micheli", "Q7htkhMW66Y", "Toits de Paris au couchant", "50% 55%"],
};

/** Photos prises sur place pour le cabinet. */
const COLOMBIE = {
  "colombie-cafe": ["cafe-travail", "Travail à la table d'un café en Colombie", "50% 100%"],
  "colombie-quartiers": ["quartiers-colline", "Quartiers à flanc de colline en Colombie"],
  "colombie-ville": ["zone-amerique-latine", "Ville de Colombie dans sa vallée", "50% 60%"],
};

/** Copies de 1280 px dans outils/og/photos/ : [sujet, auteur, licence, fichier Commons, position]. */
const LIBRES = {
  assemblee: ["Façade de l'Assemblée nationale", "Jebulon", "CC0", "Façade_Assemblée_Nationale.jpg", "50% 45%"],
  "bureau-cafe": ["Bureau avec carnet et café", "Cathryn Lavery", "CC0", "Coffee_at_work_(Unsplash).jpg"],
  cle: ["Clé posée sur une souche", "Hans", "CC0", "Key-182922.jpg"],
  foret: ["Sentier en forêt", "Seaq68", "CC0", "Forest_Away_Path.jpg", "50% 60%"],
  "lac-constance": ["Coucher de soleil sur le lac de Constance", "blickpixel", "CC0", "Sunset_at_lake_Constance.jpg", "50% 68%"],
  lecteur: ["Homme âgé lisant le journal", "Jeff Sheldon", "CC0", "Old_man_reading_newspaper_with_tea_(Unsplash).jpg", "50% 35%"],
  "luxembourg-ville": ["Ville haute de Luxembourg", "Shikhlinski", "domaine public", "Luxembourg_view_from_mountain.JPG"],
  "palais-justice": ["Palais de justice de Paris", "UHT", "domaine public", "West_facade_of_Palais_de_justice_de_Paris,_August_2009.jpg"],
  "paris-panorama": ["Panorama de Paris", "Anthony Delanoix", "CC0", "Paris_skyline_view_(Unsplash).jpg"],
  phare: ["Phare du cap Vilán", "rubns28", "CC0", "Faro-vilan-3875989_1920.jpg", "50% 40%"],
  "piles-pieces": ["Piles de pièces", "kschneider2991", "CC0", "Money-2180330_1920.jpg", "50% 70%"],
  "rendez-vous": ["Rendez-vous autour d'un café", "Alejandro Escamilla", "CC0", "Two_people_meeting_with_iphone_and_ipad_(Unsplash).jpg"],
  riquewihr: ["Maisons à Riquewihr", "burobox", "CC0", "Riquewihr_Village_France_Alsace_House_Old_Houses_Facade.jpg"],
  "salle-reunion": ["Salle de réunion", "Breather", "CC0", "Minimalist_meeting_room_(Unsplash).jpg"],
  toits: ["Toits de Paris", "Keith Ito", "CC0", "Rooftops_(Unsplash).jpg"],
  vignes: ["Vignes à Vosne-Romanée", "Urban", "domaine public", "Vineyards_vosne-Romanée2.jpg"],
  artisan: ["Artisan au travail", "Igor Ovsyannykov", "CC0", "Craft_Workshop_(Unsplash).jpg"],
};

export const PHOTOS = {};
for (const [id, [fichier, auteur, ref, sujet, position]] of Object.entries(SITE))
  PHOTOS[id] = { fichier: `assets/photos/${fichier}.jpg`, sujet, auteur, licence: "licence Unsplash", source: U + ref, credit: `${auteur}, ${UNSPLASH}`, position };
for (const [id, [fichier, sujet, position]] of Object.entries(COLOMBIE))
  PHOTOS[id] = { fichier: `assets/photos/colombie/${fichier}.jpg`, sujet, auteur: "Expat Capital", licence: "photo du cabinet", source: "", credit: "Expat Capital", position };
for (const [id, [sujet, auteur, licence, commons, position]] of Object.entries(LIBRES))
  PHOTOS[id] = { fichier: `outils/og/photos/${id}.jpg`, sujet, auteur, licence, source: COMMONS + commons, credit: `${auteur}, ${licence}`, position };

// ── Choix de la photo ─────────────────────────────────────────────────────
const FIXES = {
  "/": "aile",
  "/a-propos/": "rendez-vous",
  "/accompagnement/": "salle-reunion",
  "/accompagnement/avant-le-depart/": "bureau-cafe",
  "/accompagnement/deja-installe/": "lecteur",
  "/contact/": "rendez-vous",
  "/questions/": "phare",
  "/mentions-legales/": "salle-reunion",
  "/confidentialite/": "cle",
  "/credits-photos/": "foret",
  "/plan-du-site/": "toits",
  "/404.html": "phare",
  "/diagnostic-colombie/": "colombie-ville",
  "/zones/": "aile",
  "/europe/": "paris-panorama",
  "/amerique-du-nord/": "new-york",
  "/asie-pacifique/": "tokyo",
  "/afrique/": "aile",
  "/amerique-latine/": "colombie-ville",
  "/moyen-orient/": "aile",
  "/amerique-latine/vivre-en-colombie-au-quotidien/": "colombie-cafe",
  "/europe/luxembourg/": "luxembourg-ville",
  "/amerique-du-nord/etats-unis/": "new-york",
  "/asie-pacifique/japon/": "tokyo",
  "/epargne-investissement/": "piles-pieces",
  "/protection-prevoyance/": "parapluie",
  "/assurances-rapatriement/": "aile",
  "/transmission-succession/": "salle-reunion",
  "/fiscalite-residence/": "colonnes",
  "/assurances-rapatriement/rapatriement-sanitaire-assistance/": "aile",
  "/assurances-rapatriement/cout-rapatriement-sanitaire/": "aile",
  "/assurances-rapatriement/grossesse-naissance-etranger/": "hopital",
  "/assurances-rapatriement/traitement-long-cours/": "hopital",
  "/assurances-rapatriement/retour-en-france-reaffiliation-sante/": "toits",
  "/assurances-rapatriement/comparer-devis-assurance-expatrie/": "bureau-cafe",
  "/assurances-rapatriement/prix-assurance-sante-internationale-expatrie/": "bureau-cafe",
  "/transmission-succession/enfants-mineurs-tutelle/": "cle",
  "/protection-prevoyance/couple-pacse-non-marie/": "lac-constance",
  "/amerique-latine/mexique/immobilier-mexique-achat-etrangers/": "cle",
  "/amerique-latine/uruguay/immobilier-uruguay-achat-expatrie/": "cle",
  "/amerique-latine/equateur/dollarisation-equateur-vivre-au-quotidien/": "piles-pieces",
  "/amerique-du-nord/etats-unis/401k-ira-reer-celi-vus-de-france/": "bureau-cafe",
  "/amerique-latine/chili/ahorro-previsional-voluntario-chili/": "bureau-cafe",
  "/asie-pacifique/singapour/cpf-mpf-epargne-retraite-locale/": "bureau-cafe",
  "/europe/suisse/2e-3e-pilier-francais/": "rendez-vous",
  "/epargne-investissement/epargne-etudes-enfants/": "bureau-cafe",
  "/epargne-investissement/placement-local-ou-france/": "rendez-vous",
  "/epargne-investissement/actions-gratuites-stock-options/": "salle-reunion",
  "/fiscalite-residence/retour-en-france-fiscal-patrimonial/": "paris-panorama",
  "/epargne-investissement/retour-en-france-assurance-vie-luxembourgeoise/": "luxembourg-ville",
  "/protection-prevoyance/independant-expatrie-protection/": "artisan",
  "/transmission-succession/succession-union-europeenne/": "palais-justice",
};

/** Guides pays : intérieurs et objets qui ne désignent aucun pays, pour ne pas en montrer un autre. */
const NEUTRES = ["aile", "bureau-cafe", "rendez-vous", "cle", "salle-reunion"];
/** En Europe tempérée, des paysages en plus. */
const TEMPERES = [...NEUTRES, "foret", "escalier", "lac-constance"];
const SUD = /\/(chypre|grece|malte|espagne|portugal|italie)\//;
/** Articles d'un pays : ni institution ni paysage français. */
const ARTICLES_PAYS = {
  "transmission-succession": ["cle", "bibliotheque", "salle-reunion"],
  "fiscalite-residence": ["bureau-cafe", "salle-reunion", "colonnes"],
  "epargne-investissement": ["piles-pieces", "bureau-cafe", "rendez-vous", "cle"],
};
const POOLS = {
  "epargne-investissement": ["piles-pieces", "bureau-cafe", "vignes", "rendez-vous", "foret", "cle", "lecteur"],
  "protection-prevoyance": ["parapluie", "phare", "lac-constance", "lecteur", "rendez-vous", "foret"],
  "assurances-rapatriement": ["aile", "phare", "parapluie", "lac-constance", "bureau-cafe", "rendez-vous"],
  "transmission-succession": ["bibliotheque", "cle", "palais-justice", "lecteur", "salle-reunion"],
  "fiscalite-residence": ["colonnes", "assemblee", "bureau-cafe", "palais-justice", "paris-panorama", "salle-reunion"],
};
const IMMOBILIER = /(^|-)(immobilier|scpi|sci)(-|\/|$)/;

/** Attribue une photo à chaque chemin ; l'ordre trié évite deux voisines identiques. */
export function choisirPhotos(chemins) {
  const rangs = {};
  const choix = {};
  let precedent = "";
  const chemins_tries = [...chemins].sort();
  let parent = "";
  const suivant = (nom, liste) => {
    let photo;
    for (let i = 0; i < liste.length; i++) {
      photo = liste[(rangs[nom] = (rangs[nom] ?? -1) + 1) % liste.length];
      if (photo !== precedent && photo !== parent) break;
    }
    return photo;
  };
  for (const c of chemins_tries) {
    const [zone, pays, article] = c.split("/").filter(Boolean);
    parent = choix[c.replace(/[^/]+\/$/, "")] ?? "";
    precedent = choix[chemins_tries[chemins_tries.indexOf(c) - 1]] ?? "";
    if (FIXES[c]) choix[c] = FIXES[c];
    else if (zone === "amerique-latine" && pays === "colombie")
      choix[c] = suivant("colombie", ["colombie-quartiers", "colombie-ville", "colombie-cafe"]);
    else if (POOLS[zone] && zone === "epargne-investissement" && IMMOBILIER.test(pays))
      choix[c] = suivant("immobilier", ["toits", "riquewihr", "cle", "paris-panorama"]);
    else if (POOLS[zone]) choix[c] = suivant(zone, POOLS[zone]);
    else if (article) choix[c] = suivant(`${zone}-articles`, ARTICLES_PAYS[themeArticle(article)]);
    else if (zone === "europe" && !SUD.test(c)) choix[c] = suivant("temperes", TEMPERES);
    else choix[c] = suivant("neutres", NEUTRES);
  }
  return choix;
}

function themeArticle(slug) {
  if (/succession/.test(slug)) return "transmission-succession";
  if (/fiscalite/.test(slug)) return "fiscalite-residence";
  return "epargne-investissement";
}

// ── Bandeau : mention de risque, sinon rubrique ───────────────────────────
const NON_GARANTI = "Rendement non garanti · Risque de perte en capital";
const PERTE = "Risque de perte en capital";
const CHANGE = "Rendement non garanti · Risques de perte en capital et de change";
/** Dépôts bancaires couverts par un fonds de garantie local (Fogafín, FGC). */
const DEPOT = "Garantie des dépôts plafonnée · Risque de change";
const PER = "Risque de perte en capital · Épargne bloquée jusqu’à la retraite, sauf exceptions";

/** Liste explicite, par dernier segment de l'adresse : un motif sur le slug se trompe. */
const RISQUES = {
  "epargne-investissement": PERTE,
  "actions-gratuites-stock-options": PERTE,
  "assurance-vie-apres-depart": PERTE,
  "assurance-vie-luxembourgeoise-ou-francaise-expatrie": PERTE,
  "assurance-vie-luxembourgeoise": PERTE,
  "guide-achat-assurance-vie-expatrie": PERTE,
  "guide-achat-assurance-vie-luxembourgeoise": PERTE,
  "rachat-assurance-vie-non-resident-cas-chiffre": PERTE,
  "retour-en-france-assurance-vie-luxembourgeoise": PERTE,
  "bien-immobilier-france-expatriation": PERTE,
  "compte-titres-non-resident": PERTE,
  "crypto-actifs-expatrie": "Risque de perte totale du capital",
  "epargne-etudes-enfants": NON_GARANTI,
  "guide-achat-per-expatrie": PER,
  "per-apres-depart": PER,
  "per-non-resident-avantage-fiscal-reel": PER,
  "guide-achat-scpi-non-resident": NON_GARANTI,
  "scpi-non-resident": NON_GARANTI,
  "scpi-non-resident-revenu-net-apres-impot": NON_GARANTI,
  "investir-versements-reguliers": NON_GARANTI,
  "pea-apres-depart": PERTE,
  "placement-local-ou-france": NON_GARANTI,
  "plan-epargne-investissement-expatrie": NON_GARANTI,
  "risque-de-change-expatrie": "Risques de perte en capital et de change",
  "sci-expatrie": PERTE,
  "401k-ira-reer-celi-vus-de-france": CHANGE,
  "cdb-lci-lca-bresil-comparatif": DEPOT,
  "fii-fonds-immobiliers-bresil-expatrie": CHANGE,
  "previdencia-privee-pgbl-vgbl-bresil": CHANGE,
  "tesouro-direto-bresil-expatrie": CHANGE,
  "afp-chili-retraite-expatrie": CHANGE,
  "ahorro-previsional-voluntario-chili": CHANGE,
  "bourse-colombie-acces-expatrie": CHANGE,
  "comparatif-cdt-colombie-depot-terme": DEPOT,
  "fonds-collectifs-colombie-comparatif": CHANGE,
  "pension-volontaire-colombie-expatrie": CHANGE,
  "titres-tes-uvr-colombie-inflation": CHANGE,
  "afore-mexique-retraite-expatrie": CHANGE,
  "cetes-mexique-epargne-expatrie": CHANGE,
  "fonds-inversion-mexique-comparatif": CHANGE,
  "immobilier-mexique-achat-etrangers": "Risques de perte en capital et de change",
  "udibonos-mexique-protection-inflation": CHANGE,
  "afp-perou-retraite-expatrie": CHANGE,
  "immobilier-uruguay-achat-expatrie": "Risques de perte en capital et de change",
  "uruguay-placements-expatrie-comparatif": CHANGE,
  "cpf-mpf-epargne-retraite-locale": CHANGE,
  "gratuity-epargne-golfe": CHANGE,
  "2e-3e-pilier-francais": CHANGE,
  "epargne-franc-cfa-ou-euro": "Risque de change",
  "dollarisation-equateur-vivre-au-quotidien": "Risque de change",
  "comptes-devises-transfert-fonds-maghreb": "Risque de change",
};

const ZONES = {
  europe: "Europe",
  "amerique-latine": "Amérique latine",
  "amerique-du-nord": "Amérique du Nord",
  afrique: "Afrique",
  "asie-pacifique": "Asie-Pacifique",
  "moyen-orient": "Moyen-Orient",
};
const THEMES = {
  "epargne-investissement": "Épargne et investissement",
  "protection-prevoyance": "Protection et prévoyance",
  "assurances-rapatriement": "Assurances et rapatriement",
  "transmission-succession": "Transmission et succession",
  "fiscalite-residence": "Fiscalité et résidence",
};

export function mention(chemin) {
  const segments = chemin.split("/").filter(Boolean);
  const risque = RISQUES[segments.at(-1)];
  if (risque) return { droite: risque, risque: true };
  const tete = segments[0];
  const droite = THEMES[tete] ?? (ZONES[tete] ? `Vivre à l’étranger · ${ZONES[tete]}` : "Français de l’étranger");
  return { droite, risque: false };
}

/** Titres d'image différents du <title>, quand celui-ci répète le mot-symbole. */
export const TITRES = {
  "/": "Patrimoine et protection des Français qui vivent à l’étranger",
  "/404.html": "Patrimoine et protection des Français à l’étranger",
};

/** Nom du fichier image, repris à l'identique par gabarits.py. */
export const fichierOg = (chemin) =>
  (chemin === "/" ? "accueil" : chemin.replace(/\.html$/, "").split("/").filter(Boolean).join("--")) + ".jpg";
