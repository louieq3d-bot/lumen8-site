#!/usr/bin/env python3
"""Build lumen8.ai's legal pages and the feasibility-study offer page from one renderer (CORE-11, ESS-LEG-01..06,
L8-L-05, L8-KW-02).

Why a generator: the site is plain static HTML on GitHub Pages, and seven pages must share the same header, footer,
seller block and update date. The site chrome (header, mobile menu, footer) is copied from rural-electrification.html
at build time, so a nav change there flows into these pages on the next run.

Seller details are NOT invented. The Hong Kong company that will sell every EMPIRE brand is not registered yet
(owner decision D12, 2026-11-20), so every field that depends on it renders as a visible
"[pending registration: ...]" marker, the same convention HelioField uses. Fill OPERATOR below once the company
exists and re-run: `python tools/pages.py`. tools/check.py fails while any marker is left only if
`--require-seller` is passed (used at launch, not before).

Run from the repo root: python tools/pages.py
"""
from __future__ import annotations

import datetime
import html
import json
import re
from pathlib import Path

from email_off import wrap as email_off

ROOT = Path(__file__).resolve().parent.parent
UPDATED = "10 December 2026"
UPDATED_ISO = "2026-12-10"


# Interim wording while the operating company is not registered (adversarial review P0-2, 2026-12-10): say plainly who
# runs Lumen8 today and how to reach them, invent nothing. Each field still carries an invisible
# <!--pending registration: ...--> marker, so `tools/check.py --require-seller` keeps failing until OPERATOR is filled.
INTERIM_CONTACT = '<a href="mailto:hello@lumen8.ai">hello@lumen8.ai</a>'
INTERIM = {
    "registered company name": "not yet registered: Lumen8 is operated by its founder until the operating company is registered",
    "company register": "not yet registered",
    "company number": "not yet registered",
    "business registration number": "not yet registered",
    "registered office and postal address": f"not yet registered; write to {INTERIM_CONTACT}",
    "director who represents the company": "the founder of Lumen8",
    "governing law": ("to be fixed when the operating company is registered; until then, the governing law and forum "
                      "are those agreed in writing in your order form or SOW"),
    "competent courts": "as agreed in writing in your order form or SOW",
}


def pending(what: str) -> str:
    return f'<!--pending registration: {what}-->{INTERIM.get(what, "not yet registered")}'


# Fill these once the Hong Kong company is registered (D12). None renders the interim wording above.
OPERATOR = {
    "name": None,              # registered company name
    "register": None,          # e.g. Hong Kong Companies Registry
    "number": None,            # company number
    "br": None,                # business registration number
    "address": None,           # registered office = postal address
    "director": None,          # director who represents the company
    "law": None,               # governing law (counsel to confirm, D8)
    "courts": None,            # competent courts / arbitration seat
}


def op(key: str, what: str) -> str:
    v = OPERATOR.get(key)
    return html.escape(v) if v else pending(what)


SELLER = (f"{op('name', 'registered company name')}, registered with {op('register', 'company register')} under number "
          f"{op('number', 'company number')}, registered office {op('address', 'registered office and postal address')}, "
          "trading as Lumen8") if OPERATOR["name"] else (
    "<!--pending registration: seller-->Lumen8, operated by its founder pending registration of the operating company "
    f"(contact: {INTERIM_CONTACT})")

# --------------------------------------------------------------------------------------------------------- chrome
SRC = (ROOT / "rural-electrification.html").read_text(encoding="utf-8")


def _between(text: str, start: str, end: str) -> str:
    i = text.index(start)
    j = text.index(end, i)
    return text[i:j]


HEAD_FONTS = _between(SRC, '<link rel="icon" href="/favicon.ico"', '<script type="application/ld+json">')
CHROME_TOP = _between(SRC, '<div class="progress"></div>', '<main')
CHROME_TOP = CHROME_TOP.replace(' class="active"', '').replace('href="#contact"', 'href="/studies.html#request"')
CHROME_TOP = CHROME_TOP.replace('<span>Request access</span>', '<span>Request a study</span>')
CHROME_TOP = CHROME_TOP.replace('>Request access</a>', '>Request a study</a>')
FOOTER = _between(SRC, '<footer>', '</footer>') + '</footer>'

# Bahasa Indonesia chrome for every /id/ page (tools/id_pages.py, the /id/demo/ page in tools/demo_pages.py), wave 4:
# the English header, mobile menu and footer with their labels translated and links pointing at the Indonesian page
# where one exists. Every pair must match: if the English chrome changes, the generator stops instead of shipping a
# half-English menu.
ID_CHROME_SWAPS = [
    ('<a class="brand" href="/" aria-label="Lumen8 home">', '<a class="brand" href="/id/" aria-label="Beranda Lumen8">'),
    ('<b>Hydro</b>', '<b>Hidro</b>'), ('loading="lazy">Hydro</a>', 'loading="lazy">Hidro</a>'),
    ('<li><a href="/modules/hydro.html">Hydro</a></li>', '<li><a href="/modules/hydro.html">Hidro</a></li>'),
    ('<span class="tag">Sustainable Development</span>', '<span class="tag">Pembangunan Berkelanjutan</span>'),
    ('<a href="/utility-scale.html">Utility Scale</a>', '<a href="/id/plts-skala-utilitas/">Skala Utilitas</a>'),
    ('<a href="/rural-electrification.html">Rural Electrification</a>',
     '<a href="/id/elektrifikasi-desa/">Elektrifikasi Desa</a>'),
    ('<a href="/modules.html">Modules <svg', '<a href="/modules.html" hreflang="en">Modul <svg'),
    ('<a href="/modules.html">Modules</a>', '<a href="/modules.html" hreflang="en">Modul</a>'),
    ('<span class="mm-h">Clean power</span>', '<span class="mm-h">Energi bersih</span>'),
    ('<span class="mm-h">Energy access</span>', '<span class="mm-h">Akses energi</span>'),
    ('<span class="mm-h">Food, land &amp; water</span>', '<span class="mm-h">Pangan, lahan &amp; air</span>'),
    ('<span class="mm-h">Connectivity &amp; trade</span>', '<span class="mm-h">Konektivitas &amp; perdagangan</span>'),
    ('<span class="mm-h">Intelligence &amp; impact</span>', '<span class="mm-h">Kecerdasan &amp; dampak</span>'),
    ('<a href="/utility-scale.html"><img', '<a href="/id/plts-skala-utilitas/"><img'),
    ('<a href="/rural-electrification.html"><img', '<a href="/id/elektrifikasi-desa/"><img'),
    ('<small>Utility-scale solar + storage</small>', '<small>PLTS skala utilitas + baterai</small>'),
    ('<small>Wind atlas and siting</small>', '<small>Atlas angin dan pemilihan lokasi</small>'),
    ('<small>Run-of-river hydropower <em>Early</em></small>', '<small>PLTA aliran sungai <em>Awal</em></small>'),
    ('<small>Subsurface heat <em>Early</em></small>', '<small>Panas bawah permukaan <em>Awal</em></small>'),
    ('<small>Rural electrification</small>', '<small>Elektrifikasi desa</small>'),
    ('<small>Household simulation</small>', '<small>Simulasi rumah tangga</small>'),
    ('<small>Fields from orbit</small>', '<small>Lahan dari orbit</small>'),
    ('<small>Aquaculture <em class="dev">Soon</em></small>', '<small>Budidaya perairan <em class="dev">Segera</em></small>'),
    ('<small>Soil-free growing <em class="dev">Soon</em></small>',
     '<small>Bercocok tanam tanpa tanah <em class="dev">Segera</em></small>'),
    ('<small>Tower power</small>', '<small>Listrik menara</small>'),
    ('<small>Ports and shore power</small>', '<small>Pelabuhan dan listrik darat</small>'),
    ('<small>Factory to site <em>Early</em></small>', '<small>Dari pabrik ke lokasi <em>Awal</em></small>'),
    ('<small>Fleet operations <em>Early</em></small>', '<small>Operasi armada <em>Awal</em></small>'),
    ('<small>Voice intelligence</small>', '<small>Kecerdasan suara</small>'),
    ('<b>Wind</b>', '<b>Angin</b>'), ('<b>Geothermal</b>', '<b>Panas Bumi</b>'), ('<b>Village</b>', '<b>Desa</b>'),
    ('<b>Hydroponics</b>', '<b>Hidroponik</b>'), ('<b>Marine</b>', '<b>Maritim</b>'),
    ('<b>Supply Chain</b>', '<b>Rantai Pasok</b>'), ('<b>Portfolio</b>', '<b>Portofolio</b>'),
    ('<span>Fourteen modules · five pillars · one engine</span><a href="/modules.html#all">See every module</a>',
     '<span>Empat belas modul · lima pilar · satu mesin</span><a href="/modules.html#all" hreflang="en">'
     'Lihat semua modul</a>'),
    ('<a class="nav-demo" href="/demo/" data-demo-link>Demo</a>', '<a class="nav-demo" href="/id/demo/" data-demo-link>Demo</a>'),
    ('<a class="nav-demo" href="/developers.html">API</a>', '<a class="nav-demo" href="/id/pengembang/">API</a>'),
    ('</svg>Investors</a>', '</svg>Investor</a>'),
    ('title="For customers with a Lumen8 account"', 'title="Untuk pelanggan yang memiliki akun Lumen8"'),
    ('</svg>Customer sign-in</a>', '</svg>Masuk pelanggan</a>'),
    ('aria-label="Day mode" title="Switch to day mode"', 'aria-label="Mode siang" title="Beralih ke mode siang"'),
    ('<a class="btn primary sm" href="/studies.html#request"><span>Request a study</span></a>',
     '<a class="btn primary sm" href="/id/studi-kelayakan/#ajukan"><span>Ajukan studi</span></a>'),
    # mobile menu
    ('<a href="/">Home</a>\n  <a href="/utility-scale.html">Utility Scale</a>\n  <a href="/rural-electrification.html">Rural Electrification</a>',
     '<a href="/id/">Beranda</a>\n  <a href="/id/plts-skala-utilitas/">Skala Utilitas</a>\n  <a href="/id/elektrifikasi-desa/">Elektrifikasi Desa</a>'),
    ('loading="lazy">Wind</a>', 'loading="lazy">Angin</a>'), ('loading="lazy">Geothermal</a>', 'loading="lazy">Panas Bumi</a>'),
    ('loading="lazy">Village</a>', 'loading="lazy">Desa</a>'), ('loading="lazy">Hydroponics</a>', 'loading="lazy">Hidroponik</a>'),
    ('loading="lazy">Marine</a>', 'loading="lazy">Maritim</a>'), ('loading="lazy">Supply Chain</a>', 'loading="lazy">Rantai Pasok</a>'),
    ('loading="lazy">Portfolio</a>', 'loading="lazy">Portofolio</a>'),
    ('<a href="/investors.html">Investors</a>', '<a href="/investors.html" hreflang="en">Investor</a>'),
    ('<a href="/demo/" data-demo-link>Interactive demo</a>\n  <a href="/developers.html">Agent API</a>\n  <a href="/pricing.html">Pricing</a>\n  <a href="https://app.lumen8.ai" rel="noopener">Customer sign-in</a>\n  <a href="/studies.html#request">Request a study</a>',
     '<a href="/id/demo/" data-demo-link>Demo interaktif</a>\n  <a href="/id/pengembang/">Agent API</a>\n  <a href="/pricing.html" hreflang="en">Harga</a>\n  <a href="https://app.lumen8.ai" rel="noopener">Masuk pelanggan</a>\n  <a href="/id/studi-kelayakan/#ajukan">Ajukan studi</a>'),
    # footer
    ('alt="Lumen8 · Sustainable Development"', 'alt="Lumen8 · Pembangunan Berkelanjutan"'),
    ('<p>The sustainable development platform: clean power, food, water and connectivity, screened, designed and costed from a single coordinate.</p>',
     '<p>Platform pembangunan berkelanjutan: listrik bersih, pangan, air dan konektivitas, disaring, didesain dan dihitung biayanya dari satu koordinat.</p>'),
    ('<li><a href="/">Home</a></li><li><a href="/utility-scale.html">Utility Scale</a></li><li><a href="/rural-electrification.html">Rural Electrification</a></li><li><a href="/modules.html#all">Every module</a></li><li><a href="/demo/" data-demo-link>Interactive demo</a></li><li><a href="/developers.html">Agent API for developers</a></li><li><a href="/id/" hreflang="id" lang="id">Bahasa Indonesia</a></li><li><a href="/guides/">Guides</a></li><li><a href="/glossary/">Glossary</a></li><li><a href="/insights/">Insights</a></li><li><a href="/compare/">Comparisons</a></li><li><a href="/data/">Data studies</a></li><li><a href="/data/electrification-gap-explorer/">Electrification-gap explorer</a></li><li><a href="https://app.lumen8.ai" rel="noopener">Customer sign-in</a></li>',
     '<li><a href="/id/">Beranda</a></li><li><a href="/id/plts-skala-utilitas/">Skala Utilitas</a></li><li><a href="/id/elektrifikasi-desa/">Elektrifikasi Desa</a></li><li><a href="/modules.html#all" hreflang="en">Semua modul</a></li><li><a href="/id/demo/" data-demo-link>Demo interaktif</a></li><li><a href="/id/pengembang/">Agent API untuk pengembang</a></li><li><a href="/" hreflang="en" lang="en">English</a></li><li><a href="/guides/" hreflang="en">Panduan</a></li><li><a href="/glossary/" hreflang="en">Glosarium</a></li><li><a href="/insights/" hreflang="en">Wawasan</a></li><li><a href="/compare/" hreflang="en">Perbandingan</a></li><li><a href="/data/" hreflang="en">Studi data</a></li><li><a href="/data/electrification-gap-explorer/" hreflang="en">Penjelajah kesenjangan listrik</a></li><li><a href="https://app.lumen8.ai" rel="noopener">Masuk pelanggan</a></li>'),
    ('<h2 class="foot-h">Clean power &amp; access</h2>', '<h2 class="foot-h">Energi bersih &amp; akses</h2>'),
    ('<h2 class="foot-h">Food, land &amp; water</h2>', '<h2 class="foot-h">Pangan, lahan &amp; air</h2>'),
    ('<h2 class="foot-h">Trade &amp; intelligence</h2>', '<h2 class="foot-h">Perdagangan &amp; kecerdasan</h2>'),
    ('<li><a href="/utility-scale.html">Utility</a></li>', '<li><a href="/id/plts-skala-utilitas/">Utility</a></li>'),
    ('<li><a href="/modules/wind.html">Wind</a></li>', '<li><a href="/modules/wind.html">Angin</a></li>'),
    ('<li><a href="/modules/geothermal.html">Geothermal</a></li>', '<li><a href="/modules/geothermal.html">Panas Bumi</a></li>'),
    ('<li><a href="/rural-electrification.html">Village</a></li>', '<li><a href="/id/elektrifikasi-desa/">Desa</a></li>'),
    ('<li><a href="/mini-grids.html">Mini-grids</a></li>', '<li><a href="/mini-grids.html">Jaringan mini</a></li>'),
    ('<li><a href="/carbon-impact.html">Carbon &amp; impact</a></li>', '<li><a href="/carbon-impact.html">Karbon &amp; dampak</a></li>'),
    ('<li><a href="/modules/hydroponics.html">Hydroponics</a></li>', '<li><a href="/modules/hydroponics.html">Hidroponik</a></li>'),
    ('<li><a href="/modules/maritime.html">Marine</a></li>', '<li><a href="/modules/maritime.html">Maritim</a></li>'),
    ('<li><a href="/modules/supply.html">Supply Chain</a></li>', '<li><a href="/modules/supply.html">Rantai Pasok</a></li>'),
    ('<li><a href="/modules/portfolio.html">Portfolio</a></li>', '<li><a href="/modules/portfolio.html">Portofolio</a></li>'),
    ('<nav class="foot-legal" aria-label="Legal"><a href="/help/">Help</a><a href="/studies.html">Feasibility studies</a><a href="/pricing.html">Pricing</a><a href="/security.html">Security</a><a href="/changelog.html">Changelog</a><a href="/legal.html">Legal</a><a href="/terms.html">Terms</a><a href="/privacy.html">Privacy</a><a href="/dpa.html">DPA</a><a href="/subprocessors.html">Subprocessors</a><a href="/refunds.html">Cancellation and refunds</a><a href="/imprint.html">Legal notice</a></nav>',
     '<nav class="foot-legal" aria-label="Hukum"><a href="/help/" hreflang="en">Bantuan</a><a href="/id/studi-kelayakan/">Studi kelayakan</a><a href="/pricing.html" hreflang="en">Harga</a><a href="/security.html" hreflang="en">Keamanan</a><a href="/changelog.html" hreflang="en">Catatan perubahan</a><a href="/legal.html" hreflang="en">Hukum</a><a href="/terms.html" hreflang="en">Ketentuan</a><a href="/privacy.html" hreflang="en">Privasi</a><a href="/dpa.html" hreflang="en">DPA</a><a href="/subprocessors.html" hreflang="en">Subprosesor</a><a href="/refunds.html" hreflang="en">Pembatalan dan pengembalian dana</a><a href="/imprint.html" hreflang="en">Informasi hukum</a></nav>'),
    ('<span>© 2026 LUMEN8 · SUSTAINABLE DEVELOPMENT PLATFORM</span><span>DESIGN · FINANCE · BUILD · VERIFY · <a href="#" data-ph-consent-open style="color:inherit">COOKIE SETTINGS</a></span>',
     '<span>© 2026 LUMEN8 · PLATFORM PEMBANGUNAN BERKELANJUTAN</span><span>DESAIN · PEMBIAYAAN · PEMBANGUNAN · VERIFIKASI · <a href="#" data-ph-consent-open style="color:inherit">PENGATURAN COOKIE</a></span>'),
]


def _id_chrome() -> tuple[str, str]:
    """Apply the swaps in order, the long mobile-menu and footer blocks first and the single labels after; each one
    must still match when its turn comes."""
    text = CHROME_TOP + "\n<!--split-->\n" + FOOTER
    blocks = [x for x in ID_CHROME_SWAPS if "\n" in x[0] or x[0].startswith('<li><a href="/">')]
    for old, new in blocks + [x for x in ID_CHROME_SWAPS if x not in blocks]:
        if old not in text:
            raise SystemExit("pages.py: the English chrome changed; update ID_CHROME_SWAPS for: " + old[:90])
        text = text.replace(old, new)
    top, foot = text.split("\n<!--split-->\n")
    return top, foot


ID_CHROME_TOP, ID_FOOTER = _id_chrome()

# German, French, Italian, Spanish and Dutch chrome for the /<lang>/demo/ pages (tools/demo_pages.py), wave 5: the
# English header, mega menu, mobile menu and footer with every label in the page's language. Only the demo exists in
# these languages, so the links keep pointing at the English pages (marked hreflang="en"); the Demo links go to the
# reader's own demo. Each row: the places the label sits in the English chrome ({} = the label), the English label,
# then de, fr, it, es, nl. Every place must still match, or the generator stops (same rule as ID_CHROME_SWAPS).
LOCAL_LANGS = ["de", "fr", "it", "es", "nl"]
_A, _B, _LZ, _LI = ">{}</a>", "<b>{}</b>", 'loading="lazy">{}</a>', ">{}</a></li>"
_MMH, _FH, _SM = '<span class="mm-h">{}</span>', '<h2 class="foot-h">{}</h2>', "<small>{}"
LOCAL_CHROME = [
    (('aria-label="{}"',), "Lumen8 home",
     "Lumen8 Startseite", "Accueil Lumen8", "Home page di Lumen8", "Inicio de Lumen8", "Lumen8 startpagina"),
    (('<span class="tag">{}</span>', 'alt="Lumen8 · {}"'), "Sustainable Development",
     "Nachhaltige Entwicklung", "Développement durable", "Sviluppo sostenibile", "Desarrollo sostenible",
     "Duurzame ontwikkeling"),
    ((_A,), "Utility Scale", "Solarparks", "Centrales solaires", "Grandi impianti", "Plantas a gran escala", "Zonneparken"),
    ((_A,), "Rural Electrification", "Ländliche Elektrifizierung", "Électrification rurale", "Elettrificazione rurale",
     "Electrificación rural", "Plattelandselektrificatie"),
    ((">{} <svg", _A), "Modules", "Module", "Modules", "Moduli", "Módulos", "Modules"),
    ((_MMH,), "Clean power", "Saubere Energie", "Énergie propre", "Energia pulita", "Energía limpia", "Schone energie"),
    ((_MMH,), "Energy access", "Energiezugang", "Accès à l’énergie", "Accesso all’energia", "Acceso a la energía",
     "Toegang tot energie"),
    ((_MMH, _FH), "Food, land &amp; water", "Ernährung, Land &amp; Wasser", "Alimentation, terres &amp; eau",
     "Cibo, terra &amp; acqua", "Alimentos, tierra &amp; agua", "Voedsel, land &amp; water"),
    ((_MMH,), "Connectivity &amp; trade", "Konnektivität &amp; Handel", "Connectivité &amp; commerce",
     "Connettività &amp; commercio", "Conectividad &amp; comercio", "Connectiviteit &amp; handel"),
    ((_MMH,), "Intelligence &amp; impact", "Analyse &amp; Wirkung", "Analyse &amp; impact", "Analisi &amp; impatto",
     "Análisis &amp; impacto", "Inzicht &amp; impact"),
    # module names: the product names (Utility, Agri, Aqua, Telco, Jarvis, Behavioural Twin) stay as they are
    ((_B, _LZ, _LI), "Wind", "Wind", "Éolien", "Eolico", "Eólica", "Wind"),
    ((_B, _LZ, _LI), "Hydro", "Wasserkraft", "Hydro", "Idroelettrico", "Hidroeléctrica", "Waterkracht"),
    ((_B, _LZ, _LI), "Geothermal", "Geothermie", "Géothermie", "Geotermia", "Geotermia", "Geothermie"),
    ((_B, _LZ, _LI), "Village", "Dorf", "Village", "Villaggio", "Aldea", "Dorp"),
    ((_B, _LZ, _LI), "Hydroponics", "Hydroponik", "Hydroponie", "Idroponica", "Hidroponía", "Hydrocultuur"),
    ((_B, _LZ, _LI), "Marine", "Maritim", "Maritime", "Marittimo", "Marítimo", "Maritiem"),
    ((_B, _LZ, _LI), "Supply Chain", "Lieferkette", "Logistique", "Catena di fornitura", "Cadena de suministro",
     "Toeleveringsketen"),
    ((_B, _LZ, _LI), "Portfolio", "Portfolio", "Portefeuille", "Portafoglio", "Cartera", "Portefeuille"),
    ((_SM,), "Utility-scale solar + storage</small>", "Solarparks mit Speicher</small>",
     "Solaire à grande échelle + stockage</small>", "Fotovoltaico su larga scala + accumulo</small>",
     "Solar a gran escala + almacenamiento</small>", "Grootschalige zonne-energie + opslag</small>"),
    ((_SM,), "Wind atlas and siting", "Windatlas und Standortwahl", "Atlas éolien et choix des sites",
     "Atlante eolico e scelta dei siti", "Atlas eólico y emplazamiento", "Windatlas en locatiekeuze"),
    ((_SM,), "Run-of-river hydropower <em>", "Laufwasserkraft <em>", "Hydroélectricité au fil de l’eau <em>",
     "Idroelettrico ad acqua fluente <em>", "Hidroeléctrica de pasada <em>", "Rivierwaterkracht <em>"),
    ((_SM,), "Subsurface heat <em>", "Erdwärme <em>", "Chaleur du sous-sol <em>", "Calore del sottosuolo <em>",
     "Calor del subsuelo <em>", "Aardwarmte <em>"),
    ((_SM,), "Rural electrification</small>", "Ländliche Elektrifizierung</small>", "Électrification rurale</small>",
     "Elettrificazione rurale</small>", "Electrificación rural</small>", "Plattelandselektrificatie</small>"),
    ((_SM,), "Household simulation", "Haushaltssimulation", "Simulation des ménages", "Simulazione delle famiglie",
     "Simulación de hogares", "Huishoudsimulatie"),
    ((_SM,), "Fields from orbit", "Felder aus dem Orbit", "Les champs vus d’orbite", "Campi visti dall’orbita",
     "Cultivos desde la órbita", "Akkers vanuit de ruimte"),
    ((_SM,), "Aquaculture <em", "Aquakultur <em", "Aquaculture <em", "Acquacoltura <em", "Acuicultura <em",
     "Aquacultuur <em"),
    ((_SM,), "Soil-free growing <em", "Anbau ohne Erde <em", "Culture hors-sol <em", "Coltivazione fuori suolo <em",
     "Cultivo sin suelo <em", "Telen zonder grond <em"),
    ((_SM,), "Tower power", "Strom für Funkmasten", "Énergie des pylônes télécoms", "Energia per le torri radio",
     "Energía para torres de telecomunicación", "Stroom voor zendmasten"),
    ((_SM,), "Ports and shore power", "Häfen und Landstrom", "Ports et alimentation à quai",
     "Porti ed energia da banchina", "Puertos y suministro eléctrico en muelle", "Havens en walstroom"),
    ((_SM,), "Factory to site <em>", "Vom Werk zur Baustelle <em>", "De l’usine au chantier <em>",
     "Dalla fabbrica al cantiere <em>", "De la fábrica a la obra <em>", "Van fabriek naar bouwplaats <em>"),
    ((_SM,), "Fleet operations <em>", "Betrieb des Anlagenparks <em>", "Exploitation du parc <em>",
     "Gestione del parco impianti <em>", "Operación del parque de plantas <em>", "Beheer van het installatiepark <em>"),
    ((_SM,), "Voice intelligence", "Sprachassistent", "Assistant vocal", "Assistente vocale", "Asistente de voz",
     "Spraakassistent"),
    (("<em>{}</em>",), "Early", "Früh", "Précoce", "Iniziale", "Inicial", "Vroeg"),
    (('<em class="dev">{}</em>',), "Soon", "Bald", "Bientôt", "Presto", "Pronto", "Binnenkort"),
    (("<span>{}</span>",), "Fourteen modules · five pillars · one engine",
     "Vierzehn Module · fünf Säulen · eine Engine", "Quatorze modules · cinq piliers · un seul moteur",
     "Quattordici moduli · cinque pilastri · un solo motore", "Catorce módulos · cinco pilares · un solo motor",
     "Veertien modules · vijf pijlers · één engine"),
    ((_A,), "See every module", "Alle Module ansehen", "Voir tous les modules", "Vedi tutti i moduli",
     "Ver todos los módulos", "Alle modules bekijken"),
    (("data-demo-link>{}</a>",), "Demo", "Demo", "Démo", "Demo", "Demo", "Demo"),
    ((_A,), "Investors", "Investoren", "Investisseurs", "Investitori", "Inversores", "Investeerders"),
    (('title="{}"',), "For customers with a Lumen8 account", "Für Kunden mit einem Lumen8-Konto",
     "Pour les clients disposant d’un compte Lumen8", "Per i clienti con un account Lumen8",
     "Para clientes con una cuenta de Lumen8", "Voor klanten met een Lumen8-account"),
    ((_A,), "Customer sign-in", "Kundenzugang", "Espace client", "Area clienti", "Acceso de clientes",
     "Inloggen voor klanten"),
    (('aria-label="{}" title="Switch to day mode"',), "Day mode", "Tagmodus", "Mode jour", "Modalità giorno",
     "Modo día", "Dagmodus"),
    (('title="{}"',), "Switch to day mode", "Zum Tagmodus wechseln", "Passer en mode jour",
     "Passa alla modalità giorno", "Cambiar al modo día", "Naar dagmodus"),
    ((">{}<",), "Request a study", "Studie anfragen", "Demander une étude", "Richiedi uno studio",
     "Solicitar un estudio", "Studie aanvragen"),
    (('aria-label="{}" aria-expanded',), "Menu", "Menü", "Menu", "Menu", "Menú", "Menu"),
    ((_A,), "Home", "Startseite", "Accueil", "Home", "Inicio", "Home"),
    ((_A,), "Interactive demo", "Interaktive Demo", "Démo interactive", "Demo interattiva", "Demo interactiva",
     "Interactieve demo"),
    ((_A,), "Agent API", "Agent-API", "API pour agents", "API per agenti", "API para agentes", "Agent-API"),
    ((_A,), "Pricing", "Preise", "Tarifs", "Prezzi", "Precios", "Prijzen"),
    # footer
    (("<p>{}</p>",), "The sustainable development platform: clean power, food, water and connectivity, screened, "
     "designed and costed from a single coordinate.",
     "Die Plattform für nachhaltige Entwicklung: saubere Energie, Ernährung, Wasser und Konnektivität, bewertet, "
     "geplant und kalkuliert ausgehend von einer einzigen Koordinate.",
     "La plateforme du développement durable : énergie propre, alimentation, eau et connectivité, évaluées, conçues "
     "et chiffrées à partir d’une seule coordonnée.",
     "La piattaforma per lo sviluppo sostenibile: energia pulita, cibo, acqua e connettività, valutati, progettati "
     "e stimati nei costi a partire da una sola coordinata.",
     "La plataforma de desarrollo sostenible: energía limpia, alimentos, agua y conectividad, evaluados, diseñados "
     "y presupuestados a partir de una sola coordenada.",
     "Het platform voor duurzame ontwikkeling: schone energie, voedsel, water en connectiviteit, beoordeeld, "
     "ontworpen en doorgerekend vanuit één coördinaat."),
    ((_FH,), "Platform", "Plattform", "Plateforme", "Piattaforma", "Plataforma", "Platform"),
    ((_A,), "Every module", "Alle Module", "Tous les modules", "Tutti i moduli", "Todos los módulos", "Alle modules"),
    ((_A,), "Agent API for developers", "Agent-API für Entwickler", "API pour les développeurs",
     "API per sviluppatori", "API para desarrolladores", "Agent-API voor ontwikkelaars"),
    ((_A,), "Guides", "Leitfäden", "Guides", "Guide", "Guías", "Handleidingen"),
    ((_A,), "Glossary", "Glossar", "Glossaire", "Glossario", "Glosario", "Woordenlijst"),
    ((_A,), "Insights", "Fachbeiträge", "Analyses", "Approfondimenti", "Análisis", "Inzichten"),
    ((_A,), "Comparisons", "Vergleiche", "Comparatifs", "Confronti", "Comparativas", "Vergelijkingen"),
    ((_A,), "Data studies", "Datenstudien", "Études de données", "Studi sui dati", "Estudios de datos", "Datastudies"),
    ((_A,), "Electrification-gap explorer", "Karte der Elektrifizierungslücken", "Carte des zones sans électricité",
     "Mappa delle aree senza elettricità", "Mapa de las zonas sin electricidad", "Kaart van gebieden zonder stroom"),
    ((_FH,), "Clean power &amp; access", "Saubere Energie &amp; Zugang", "Énergie propre &amp; accès",
     "Energia pulita &amp; accesso", "Energía limpia &amp; acceso", "Schone energie &amp; toegang"),
    ((_FH,), "Trade &amp; intelligence", "Handel &amp; Analyse", "Commerce &amp; analyse", "Commercio &amp; analisi",
     "Comercio &amp; análisis", "Handel &amp; inzicht"),
    ((_A,), "Mini-grids", "Mini-Grids", "Mini-réseaux", "Mini-reti", "Minirredes", "Minigrids"),
    ((_A,), "Carbon &amp; impact", "CO₂ &amp; Wirkung", "Carbone &amp; impact", "Carbonio &amp; impatto",
     "Carbono &amp; impacto", "CO₂ &amp; impact"),
    (('<nav class="foot-legal" aria-label="{}">',), "Legal", "Rechtliches", "Informations juridiques",
     "Informazioni legali", "Información legal", "Juridisch"),
    ((_A,), "Help", "Hilfe", "Aide", "Assistenza", "Ayuda", "Help"),
    ((_A,), "Feasibility studies", "Machbarkeitsstudien", "Études de faisabilité", "Studi di fattibilità",
     "Estudios de viabilidad", "Haalbaarheidsstudies"),
    ((_A,), "Security", "Sicherheit", "Sécurité", "Sicurezza", "Seguridad", "Beveiliging"),
    ((_A,), "Changelog", "Änderungen", "Nouveautés", "Novità", "Novedades", "Wijzigingen"),
    ((_A,), "Legal", "Rechtliches", "Juridique", "Informazioni legali", "Información legal", "Juridisch"),
    ((_A,), "Terms", "AGB", "Conditions générales", "Termini e condizioni", "Condiciones", "Voorwaarden"),
    ((_A,), "Privacy", "Datenschutz", "Confidentialité", "Privacy", "Privacidad", "Privacy"),
    ((_A,), "DPA", "AV-Vertrag", "Accord de traitement", "Accordo sul trattamento", "Contrato de encargo",
     "Verwerkersovereenkomst"),
    ((_A,), "Subprocessors", "Unterauftragsverarbeiter", "Sous-traitants", "Sub-responsabili", "Subencargados",
     "Subverwerkers"),
    ((_A,), "Cancellation and refunds", "Kündigung und Erstattung", "Résiliation et remboursements",
     "Recesso e rimborsi", "Cancelación y reembolsos", "Opzegging en terugbetaling"),
    ((_A,), "Legal notice", "Impressum", "Mentions légales", "Note legali", "Aviso legal", "Colofon"),
    (("<span>© 2026 LUMEN8 · {}</span>",), "SUSTAINABLE DEVELOPMENT PLATFORM", "PLATTFORM FÜR NACHHALTIGE ENTWICKLUNG",
     "PLATEFORME DE DÉVELOPPEMENT DURABLE", "PIATTAFORMA PER LO SVILUPPO SOSTENIBILE",
     "PLATAFORMA DE DESARROLLO SOSTENIBLE", "PLATFORM VOOR DUURZAME ONTWIKKELING"),
    (('<span>{} · <a href="#"',), "DESIGN · FINANCE · BUILD · VERIFY", "PLANEN · FINANZIEREN · BAUEN · PRÜFEN",
     "CONCEVOIR · FINANCER · CONSTRUIRE · VÉRIFIER", "PROGETTARE · FINANZIARE · COSTRUIRE · VERIFICARE",
     "DISEÑAR · FINANCIAR · CONSTRUIR · VERIFICAR", "ONTWERPEN · FINANCIEREN · BOUWEN · VERIFIËREN"),
    ((_A,), "COOKIE SETTINGS", "COOKIE-EINSTELLUNGEN", "PARAMÈTRES DES COOKIES", "IMPOSTAZIONI DEI COOKIE",
     "CONFIGURACIÓN DE COOKIES", "COOKIE-INSTELLINGEN"),
]
# "Skip to content": the first link on every page (WCAG 2.4.1); every <main> carries id="main"
SKIP = {"en": "Skip to content", "de": "Zum Inhalt springen", "fr": "Aller au contenu", "it": "Vai al contenuto",
        "es": "Ir al contenido", "nl": "Naar de inhoud", "id": "Lewati ke konten"}


def skip_link(lang: str) -> str:
    return f'<a class="skip-link" href="#main">{SKIP[lang]}</a>\n'


def mark_english(text: str, own: str) -> str:
    """Links from a translated page to a page that exists only in English get hreflang="en"."""
    def rep(m: re.Match) -> str:
        tag, href = m.group(0), m.group(1)
        if "hreflang=" in tag or href.startswith(own) or href.startswith("/id/"):
            return tag
        return tag.replace(f'href="{href}"', f'href="{href}" hreflang="en"', 1)
    return re.sub(r'<a [^>]*?href="(/[^"]*)"[^>]*>', rep, text)


def _local_chrome(lang: str) -> tuple[str, str]:
    k = 2 + LOCAL_LANGS.index(lang)
    text = CHROME_TOP + "\n<!--split-->\n" + FOOTER
    swaps = [('href="/demo/" data-demo-link', f'href="/{lang}/demo/" data-demo-link'),
             ('<li><a href="/id/" hreflang="id" lang="id">Bahasa Indonesia</a></li>',
              '<li><a href="/" hreflang="en" lang="en">English</a></li>'
              '<li><a href="/id/" hreflang="id" lang="id">Bahasa Indonesia</a></li>')]
    for row in LOCAL_CHROME:
        swaps += [(t.format(row[1]), t.format(row[k])) for t in row[0]]
    for old, new in swaps:
        if old not in text:
            raise SystemExit(f"pages.py: the English chrome changed; update LOCAL_CHROME ({lang}) for: " + old[:90])
        text = text.replace(old, new)
    top, foot = mark_english(text, f"/{lang}/").split("\n<!--split-->\n")
    return top, foot


LOCAL_CHROME_TOP, LOCAL_FOOTER = {}, {}
for _l in LOCAL_LANGS:
    LOCAL_CHROME_TOP[_l], LOCAL_FOOTER[_l] = _local_chrome(_l)
ID_CHROME_TOP, ID_FOOTER = mark_english(ID_CHROME_TOP, "/id/"), mark_english(ID_FOOTER, "/id/")


def chrome(lang: str) -> tuple[str, str]:
    """Header + footer in the page's language (en, id, de, fr, it, es, nl)."""
    if lang == "id":
        return ID_CHROME_TOP, ID_FOOTER
    if lang in LOCAL_CHROME_TOP:
        return LOCAL_CHROME_TOP[lang], LOCAL_FOOTER[lang]
    return CHROME_TOP, FOOTER
PH = re.search(r'<script src="/assets/posthog-consent.js(?:\?v=[0-9a-f]+)?"[^>]*></script>', SRC).group(0)
PH = re.sub(r'data-ph-privacy="[^"]*"', 'data-ph-privacy="/privacy.html"', PH)

LEGAL_NAV = [("legal.html", "Overview"), ("terms.html", "Terms"), ("privacy.html", "Privacy"), ("dpa.html", "DPA"),
             ("subprocessors.html", "Subprocessors"), ("refunds.html", "Cancellation and refunds"),
             ("imprint.html", "Legal notice")]


# English pages with an Indonesian twin (tools/id_pages.py): hreflang pairs in both directions
ALTERNATES = {"studies.html": "/id/studi-kelayakan/", "developers.html": "/id/pengembang/"}


def render(slug: str, title: str, description: str, h1: str, lead: str, body: str, *, legal: bool = True,
           extra_ld: list | None = None, scripts: str = "", eyebrow: str | None = None,
           updated: tuple[str, str] | None = None) -> str:
    upd, upd_iso = updated or (UPDATED, UPDATED_ISO)   # a page changed after the shared legal date carries its own
    url = f"https://lumen8.ai/{slug}"
    nav = ""
    if legal:
        nav = '<nav class="doc-nav" aria-label="Legal">' + "".join(
            f'<a href="/{s}"{" aria-current=\"page\"" if s == slug else ""}>{n}</a>' for s, n in LEGAL_NAV) + "</nav>"
    graph = [{"@type": "WebPage", "@id": f"{url}#webpage", "url": url, "name": title, "description": description,
              "isPartOf": {"@id": "https://lumen8.ai/#website"}, "inLanguage": "en", "dateModified": upd_iso},
             {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://lumen8.ai/"},
                 {"@type": "ListItem", "position": 2, "name": h1, "item": url}]}] + (extra_ld or [])
    t = html.escape(title)
    d = html.escape(description)
    alt = (f'<link rel="alternate" hreflang="en" href="{url}">\n<link rel="alternate" hreflang="id" '
           f'href="https://lumen8.ai{ALTERNATES[slug]}">\n<link rel="alternate" hreflang="x-default" href="{url}">\n'
           if slug in ALTERNATES else "")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
{alt}<meta name="robots" content="index,follow">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Lumen8">
<meta property="og:image" content="https://lumen8.ai/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#04060c">
<script>(function(){{try{{if(localStorage.getItem('l8-theme')==='light'){{document.documentElement.setAttribute('data-theme','light');document.querySelector('meta[name="theme-color"]').setAttribute('content','#fbfcfe')}}}}catch(e){{}}}})()</script>
{HEAD_FONTS}<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>
</head>
<body class="doc-page">
<!-- generated by tools/pages.py; edit there, not here -->
{skip_link("en")}{CHROME_TOP}<main id="main">
<section class="section tight doc">
  <div class="wrap">
    <span class="eyebrow">{eyebrow or ('Legal' if legal else 'Feasibility studies')}</span>
    <h1 class="h-l">{html.escape(h1)}</h1>
    <p class="lead">{lead}</p>
    <p class="doc-updated">Updated {upd}</p>
    {nav}
    <div class="doc-body">
{body}
    </div>
  </div>
</section>
</main>

{FOOTER}

{PH}
<script src="/site.js"></script>
{scripts}</body>
</html>
"""


def sec(n: int, title: str, inner: str) -> str:
    anchor = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return f'<h2 id="{anchor}">{n}. {html.escape(title)}</h2>\n{inner}\n'


CONTACT = '<a href="mailto:hello@lumen8.ai">hello@lumen8.ai</a>'
PRIV = CONTACT  # no separate privacy@ mailbox exists; hello@ lands in Mothership Mail

# ---------------------------------------------------------------------------------------------------------- pages
PAGES: dict[str, str] = {}

PAGES["legal.html"] = render(
    "legal.html", "Legal — Lumen8", "Terms, privacy notice, data processing addendum, subprocessors, cancellation "
    "and refunds, and the legal notice for Lumen8 studies, the platform and lumen8.ai.",
    "Legal", "The documents that govern Lumen8 feasibility studies, access to the Lumen8 platform and API, and this "
    "website.", f"""
<p>Lumen8 sells geospatial feasibility studies for clean power and energy access (rural electrification, mini-grids,
utility-scale solar and storage) and gives study customers and selected partners access to the Lumen8 platform at
app.lumen8.ai and the agent API at api.lumen8.ai. These pages apply to all of it.</p>
<ul class="doc-list">
<li><a href="/terms.html">Terms of service</a>: the agreement for studies, platform and API access, and the website.</li>
<li><a href="/privacy.html">Privacy notice</a>: what personal data we hold, why, for how long, and your rights.</li>
<li><a href="/dpa.html">Data processing addendum</a>: our commitments when we process personal data for you.</li>
<li><a href="/subprocessors.html">Subprocessors</a>: every outside service that touches your data, and where.</li>
<li><a href="/refunds.html">Cancellation and refunds</a>: how a study or a subscription is cancelled and what is refunded.</li>
<li><a href="/imprint.html">Legal notice</a>: who we are and how to reach us.</li>
</ul>
<p>The seller is {SELLER}. The company registration is in progress; its details appear here as soon as it is
registered. Questions: {CONTACT}.</p>
""")

PAGES["terms.html"] = render(
    "terms.html", "Terms of Service — Lumen8", "The agreement between your organisation and Lumen8 for "
    "feasibility studies, access to the Lumen8 platform and API, and the lumen8.ai website.",
    "Terms of service", "The agreement between your organisation and Lumen8 for studies, the platform at "
    "app.lumen8.ai, the API at api.lumen8.ai and this website.", f"""
<div class="doc-summary"><p><b>In short.</b></p><ul>
<li>Lumen8 is for professionals: governments, utilities, development-finance programmes, developers and their advisers.</li>
<li>Each study is defined by a statement of work (SOW) or order form, which wins over these terms where they differ.</li>
<li>Study results are planning and feasibility estimates. They are not a detailed engineering design, a bankable
independent engineer's report, a permit or a guarantee.</li>
<li>Your data stays yours. Our total liability is capped (section 11).</li></ul></div>
{sec(1, "Who these terms are between", f'''<p>These terms govern feasibility studies and related services (Studies), access to
the Lumen8 platform at app.lumen8.ai and the Lumen8 API at api.lumen8.ai (together the Platform), and the website at
lumen8.ai (all together, the Service). The Service is provided by {SELLER} (Lumen8, we, us). Formal notices go to that
address or to {CONTACT}.</p>
<p>By signing an order form or SOW, or by using the Service, you accept these terms on behalf of the organisation you
represent (you, the Customer). If you cannot bind that organisation, do not use the Service. The Service is built for
organisations, not consumers; where a law nevertheless treats you as a consumer, the protection it gives you applies and
nothing here limits it.</p>''')}
{sec(2, "Studies", '''<p>The scope, deliverables, inputs you provide, timeline, milestones, price and acceptance of each
Study are set out in its SOW or order form. We perform Studies with reasonable skill and care, using the methods and
data sources named in the deliverables.</p>
<p>Unless the SOW says otherwise, a deliverable is accepted when you approve it in writing or 10 working days after
delivery if you have not reported a material non-conformity with the SOW. We correct a non-conformity you report in
that window at no extra charge. Changes to scope are agreed in writing and may change price and timeline.</p>
<p>Timelines depend on you providing the inputs and access the SOW lists. Where an input arrives late or is
incomplete, the timeline moves accordingly.</p>''')}
{sec(3, "What results are, and what they are not", '''<p>Studies and Platform outputs are planning and feasibility
estimates built from models, public and licensed data, and the inputs and assumptions supplied. Every output names its
data sources and key assumptions.</p>
<p>They are not a detailed engineering design, an energy-yield guarantee, an independent engineer's or lender's
technical-adviser report, a permit, a grid-connection approval, an investment recommendation, or legal, tax or
financial advice. Before you build, finance, tender, connect to a grid or apply for a permit, have the design and the
figures checked by qualified people under local law and grid rules.</p>''')}
{sec(4, "Platform and API access", f'''<p>Access to the Platform is by arrangement: as part of a Study, as a pilot, or under
an order form. Credentials and API keys are personal to the organisation they are issued to; keep them secret and tell
us at once at {CONTACT} if one may have leaked, so we can revoke it. You are responsible for use made with your
credentials. API usage is logged per key; the log is the basis for any usage-based fees in your order form.</p>''')}
{sec(5, "Fees, invoices and payment", '''<p>Fees are set in the SOW or order form, in the currency it states, and exclude
VAT, sales tax and similar taxes, which are added where they apply. Studies are invoiced by milestone as the SOW sets
out. Invoices are payable within 30 days unless the order form says otherwise. Payment may be taken through our
reseller and merchant of record (for card and online payments, Paddle), in which case its buyer terms also apply to
the payment.</p>
<p>If an invoice is unpaid 14 days after a written reminder, we may pause work and Platform access until it is
settled. Cancellation and refunds are covered on the <a href="/refunds.html">cancellation and refunds</a> page.</p>''')}
{sec(6, "Acceptable use", '''<p>You may not resell or sublicense the Platform, scrape it or extract its data in bulk outside
the export and API features you were given, probe or bypass its security, rate limits or quotas, reverse engineer it,
use it to build a competing product, overload it, or use it to break any law or sanction.</p>''')}
{sec(7, "Your data", f'''<p>You own the site boundaries, files, measurements, demand data and other material you give us
(Customer Data). You give us the rights we need to host, process and back up Customer Data to deliver the Service to
you, and nothing more. Where Customer Data contains personal data, we process it as your processor under our
<a href="/dpa.html">data processing addendum</a>, which forms part of these terms. Our own use of personal data is
described in the <a href="/privacy.html">privacy notice</a>.</p>
<p>We keep Customer Data confidential. After a Study or your access ends, we keep Customer Data for 90 days so you can
ask for a copy, then delete it, except where the law requires us to keep it longer. We may use aggregated statistics
that identify no person, customer or site to run and improve the Service.</p>''')}
{sec(8, "Intellectual property", '''<p>The Platform, its software, models, data compilations and documentation, and the
Lumen8 name and marks, belong to us or our licensors. On full payment, you may use the Study deliverables for any
purpose of your organisation, including sharing them with lenders, partners, contractors and public authorities, keeping
the source credits and the assumptions they carry. Third-party data in a deliverable stays under its own licence. We
keep the right to reuse our general methods, tools and know-how.</p>''')}
{sec(9, "Confidentiality", '''<p>Each side keeps the other's non-public information confidential, uses it only for the
Service, and shares it only with people who need it and are bound by the same duty. This does not cover information
that is public, already known, independently developed, or that must be disclosed by law. A separate signed NDA, if
any, prevails.</p>''')}
{sec(10, "Warranties", '''<p>We perform the Service with reasonable skill and care. Apart from that, and to the extent the
law allows, the Service is provided without other warranties, express or implied, including fitness for a particular
purpose and the accuracy of results built on third-party data.</p>''')}
{sec(11, "Limitation of liability", '''<p>To the extent the law allows: neither side is liable for indirect or consequential
loss, or for lost profits, revenue, savings, financing, tariffs, subsidies, data or goodwill; and each side's total
liability arising from the Service in any 12 months is capped at the fees paid and payable for the Study or order form
the claim relates to in those 12 months. Nothing limits liability for fraud, wilful misconduct, death or personal
injury caused by negligence, your payment obligations, or anything else that cannot be limited by law.</p>''')}
{sec(12, "Suspension and termination", '''<p>Either side may end an order form or SOW by written notice if the other
materially breaches it and does not cure the breach within 30 days. We may suspend access at once where needed to stop
a security risk, unlawful use or a breach of section 6. Sections 7 to 11, 13 and accrued payment obligations survive
termination.</p>''')}
{sec(13, "Governing law and disputes", f'''<p>Governing law: {op('law', 'governing law')}. Competent courts:
{op('courts', 'competent courts')}. Before going to court, both sides first try in good faith for 30 days to settle a
dispute by talking. The United Nations Convention on Contracts for the International Sale of Goods does not apply.</p>''')}
{sec(14, "Changes to these terms", f'''<p>We may update these terms. We tell existing customers at least 30 days before a
material change applies to them; a change never applies to a Study already under a signed SOW. The date at the top
shows the current version. Questions: {CONTACT}.</p>''')}
""")

SUBPROCESSORS = [
    ("Cloudflare, Inc.", "Content delivery, DNS, TLS, bot protection, email routing for @lumen8.ai, the website form "
     "endpoint and its lead store (Workers, D1)", "Global edge; United States", "Website visitors, form submissions, "
     "email to @lumen8.ai"),
    ("GitHub, Inc. (Microsoft)", "Hosting of the static lumen8.ai website (GitHub Pages)", "United States",
     "Website visitors (IP address in server logs)"),
    ("Google LLC", "Web fonts loaded by the platform (the lumen8.ai website serves its own fonts)", "United States",
     "Platform users (IP address)"),
    ("Sendinblue SAS (Brevo)", "Sending transactional and service email from @lumen8.ai", "France (EU)",
     "Recipients' names and email addresses, message content"),
    ("PostHog Inc. (EU Cloud)", "Website and product analytics: anonymous page views, and linked visits only after you "
     "consent", "Germany (EU)", "Usage events (no IP address kept)"),
    ("MapTiler AG", "Base maps in the platform", "Switzerland", "Platform users (IP address, map tile requests)"),
    ("Anthropic, PBC", "AI assistant inside the platform, when a user chooses to use it", "United States",
     "Prompts and context the user sends to the assistant"),
    ("OpenAI, L.L.C.", "AI assistant and speech features inside the platform, when a user chooses to use them",
     "United States", "Prompts, context and audio the user sends to the assistant"),
]

sub_rows = "\n".join(
    f"<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td><td>{html.escape(d)}</td></tr>"
    for a, b, c, d in SUBPROCESSORS)

# Outside services the platform's pages make the visitor's browser call directly (ESS-LEG-02). Taken from the app's
# code (its index.html Content-Security-Policy and the hosts fetched in js/), not from guesses. Re-check when the
# app adds a data source. (service and host, what for and when, what the browser sends besides IP and user agent)
DIRECT = [
    ("jsDelivr (cdn.jsdelivr.net)", "A script library for on-device AI features, loaded each time the platform opens",
     "Nothing more"),
    ("Esri ArcGIS Online (server.arcgisonline.com)", "Dark, light and satellite base maps and place labels, whenever "
     "a map is shown", "Which map tiles are needed, so the area on screen"),
    ("OpenStreetMap (tile.openstreetmap.org)", "Street map, when no MapTiler map is available", "The area on screen"),
    ("OpenTopoMap (tile.opentopomap.org)", "Terrain map, when you choose it", "The area on screen"),
    ("CARTO (basemaps.cartocdn.com)", "Fonts for map labels, whenever a map is shown", "Nothing more"),
    ("Overpass API (overpass-api.de, overpass.kumi.systems, overpass.private.coffee)", "OpenStreetMap data on power "
     "lines, roads, buildings and facilities near a site, when you open or analyse a site", "The area around the site"),
    ("Nominatim, OpenStreetMap (nominatim.openstreetmap.org)", "Finding a place by name, or naming a point on the map, "
     "when you search or pick a location", "Your search text, or the point's coordinates"),
    ("Photon, komoot (photon.komoot.io)", "Finding a place by name for the assistant, when you ask it about a place",
     "Your search text"),
    ("Open-Meteo (api., archive-api. and marine-api.open-meteo.com)", "Weather, climate, sea state and elevation for a "
     "site, when you open a feature that needs them", "The site's coordinates"),
    ("NASA POWER (power.larc.nasa.gov)", "Solar and climate data for a site, when a feature needs it",
     "The site's coordinates"),
    ("PVGIS, European Commission JRC (re.jrc.ec.europa.eu)", "Solar data for a site, only when our own server cannot "
     "fetch it for you", "The site's coordinates"),
    ("USGS (earthquake.usgs.gov)", "Recent earthquakes, in the monitoring and hazard views", "For a site, its "
     "coordinates"),
    ("World Bank (api.worldbank.org)", "Country indicators, in country and carbon-market views", "The country code"),
    ("Frankfurter (api.frankfurter.dev)", "Currency exchange rates, when prices are converted", "Nothing more"),
    ("EOX (tiles.maps.eox.at)", "Satellite imagery in the hydropower 3D view, when you open it", "The area shown"),
    ("Copernicus DEM on Amazon S3 (copernicus-dem-30m.s3.amazonaws.com)", "Terrain elevation, when a feature models "
     "terrain", "Which elevation tiles are needed, so the area"),
    ("Source Cooperative (data.source.coop)", "Field boundary data in the agriculture map layer, when you turn it on",
     "The area on screen"),
    ("NLR, formerly NREL (developer.nlr.gov)", "Solar data, only if you enter your own NLR API key in settings",
     "Your NLR key and the site's coordinates"),
]

direct_rows = "\n".join(f"<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>"
                        for a, b, c in DIRECT)

PAGES["subprocessors.html"] = render(
    "subprocessors.html", "Subprocessors — Lumen8", "Every outside service that processes personal data for "
    "Lumen8, what it does, and where.", "Subprocessors", "Every outside service that processes personal data for "
    "Lumen8, what it does, and where.", f"""
<p>The platform (app.lumen8.ai), the API (api.lumen8.ai), study files and their backups run on servers we operate
ourselves in the Netherlands (EU); no hosting provider has access to them. The services below process personal data on
our behalf. Transfers outside the EU and the United Kingdom rely on the European Commission's adequacy decisions
(including the EU-US Data Privacy Framework where the provider is certified) or on the Standard Contractual Clauses.</p>
<div class="doc-table"><table>
<thead><tr><th>Provider</th><th>Purpose</th><th>Location</th><th>Data</th></tr></thead>
<tbody>
{sub_rows}
</tbody></table></div>
<p>Customers under our <a href="/dpa.html">data processing addendum</a> are told at least 30 days before we add or replace a
subprocessor, and may object on reasonable data-protection grounds. To be told, write to {PRIV}.</p>
<h2 id="direct">Services your browser contacts directly in the platform</h2>
<p>When you use the platform at app.lumen8.ai, your browser also fetches maps, place searches and public data straight
from the services below. We do not instruct them or pass them data ourselves; your browser contacts them when you open the platform or a feature that needs them. They receive
the request from your browser and handle it under their own terms and privacy policies. Each request carries your IP
address, your browser's user agent and the address app.lumen8.ai, plus what the table says. No Lumen8 account details
are sent.</p>
<div class="doc-table"><table>
<thead><tr><th>Service</th><th>Used for, and when</th><th>What your browser sends as well</th></tr></thead>
<tbody>
{direct_rows}
</tbody></table></div>
""", updated=("18 December 2026", "2026-12-18"))

PAGES["privacy.html"] = render(
    "privacy.html", "Privacy Notice — Lumen8", "What personal data Lumen8 holds about website visitors, "
    "enquirers, study customers and platform users, why, for how long, who processes it, and your rights.",
    "Privacy notice", "What personal data we hold, why, for how long, who helps us process it, and your rights.", f"""
{sec(1, "Who is responsible", f'''<p>The controller of the personal data described here is {SELLER}. Contact for anything
about your data: {PRIV} (or {CONTACT}). Where we process personal data inside Customer Data on a customer's
instructions, that customer is the controller and we are its processor under the <a href="/dpa.html">DPA</a>.</p>''')}
{sec(2, "What we collect, why, and on what basis", '''<div class="doc-table"><table>
<thead><tr><th>When</th><th>What</th><th>Why</th><th>Legal basis</th><th>How long</th></tr></thead><tbody>
<tr><td>You visit lumen8.ai</td><td>IP address, browser and page requested, in the logs of our hosting and delivery
providers</td><td>Deliver and protect the site</td><td>Legitimate interest</td><td>Provider log periods, at most 30 days</td></tr>
<tr><td>You browse lumen8.ai</td><td>Anonymous page views (PostHog EU) with no cookie, no browser storage and no IP
address kept. Nothing is counted when your browser sends Do Not Track or Global Privacy Control.</td><td>Know which pages
help visitors</td><td>Legitimate interest</td><td>12 months</td></tr>
<tr><td>You accept analytics</td><td>The same events, linked across your visits through a PostHog cookie and browser
storage. You can change your choice at any time under "Cookie settings" in the footer.</td><td>Understand how visitors
use the site over time</td><td>Consent</td><td>12 months</td></tr>
<tr><td>You request a study or write to us</td><td>Name, work email, organisation, country, your message, how you heard
about us, the campaign tags of your visit</td><td>Answer you and prepare a proposal</td><td>Steps before a contract;
legitimate interest</td><td>24 months after our last exchange, unless it becomes a customer record</td></tr>
<tr><td>You are a customer or user</td><td>Contact details of your team, platform credentials, API keys (stored hashed
where possible), usage logs, support messages, invoices</td><td>Deliver the Study and the Platform, bill, support,
secure the service</td><td>Contract; legal obligation (invoices)</td><td>The contract plus 90 days; invoices as long as
tax law requires</td></tr>
</tbody></table></div>
<p>We do not sell personal data, use it for advertising profiles, or make decisions about you by automated means that
have legal or similarly significant effects.</p>''')}
{sec(3, "Who receives it", '''<p>Only the providers listed on the <a href="/subprocessors.html">subprocessors</a> page,
under contracts that bind them to our instructions; professional advisers and authorities where the law requires it;
and a buyer of our business, under the same protections, if that ever happens.</p>
<p>In the platform, your browser also fetches maps, place searches and public data directly from outside services,
which then see your IP address and the area or place you look up; they are listed under
<a href="/subprocessors.html#direct">services your browser contacts directly</a>.</p>''')}
{sec(4, "Transfers outside the EU", '''<p>Some providers are in the United States or Switzerland. We rely on the European
Commission's adequacy decisions (including the EU-US Data Privacy Framework where the provider is certified) or on the
Standard Contractual Clauses, as listed per provider on the subprocessors page.</p>''')}
{sec(5, "Security", '''<p>Encryption in transit everywhere (HTTPS with HSTS), access limited to the people who need it,
encrypted backups held on separate machines, and per-organisation API keys that we can revoke at once.</p>''')}
{sec(6, "Your rights", f'''<p>You may ask for access to, correction of, deletion of, or a copy of your personal data, ask us
to restrict or stop processing it, and withdraw consent at any time (without affecting what was done before). Write to
{PRIV}; we answer within one month. You may also complain to a data protection authority, for example the one where you
live or work.</p>''')}
{sec(7, "Cookies", '''<p>lumen8.ai sets no cookie and stores nothing in your browser until you accept analytics in the consent banner;
before that, only anonymous page views are counted, as described above.
The platform at app.lumen8.ai uses only the cookies and browser storage it needs to keep you signed in and remember your
settings, and analytics only after consent.</p>''')}
{sec(8, "Changes", f'''<p>We update this notice when our processing changes; the date at the top shows the current
version. Material changes are announced to customers by email.</p>''')}
""", updated=("18 December 2026", "2026-12-18"))

PAGES["dpa.html"] = render(
    "dpa.html", "Data Processing Addendum — Lumen8", "Lumen8's commitments when it processes personal data on a "
    "customer's behalf during a study or on the platform (GDPR Article 28).", "Data processing addendum",
    "Our commitments when we process personal data for you during a Study or on the Platform. It forms part of the "
    "terms of service; a countersigned copy is available on request.", f"""
{sec(1, "Roles and scope", '''<p>You are the controller and we are the processor of personal data contained in Customer
Data (for example names of village contacts, household survey answers, staff contact lists, meter data linked to a
person). This addendum applies to that data only, for as long as we process it, and meets Article 28 of the GDPR and the
UK GDPR.</p>''')}
{sec(2, "Instructions", '''<p>We process the personal data only to deliver the Service under your SOW, order form and these
terms, which are your documented instructions, unless the law requires otherwise (in which case we tell you first where
the law allows). We tell you if we think an instruction breaks data-protection law.</p>''')}
{sec(3, "Confidentiality and security", '''<p>Everyone who can access the data is bound to confidentiality. We keep
technical and organisational measures appropriate to the risk: encryption in transit, encrypted backups on separate
machines, least-privilege access, logged administrative access, revocable per-organisation credentials, and tested
restores.</p>''')}
{sec(4, "Subprocessors", f'''<p>You authorise the subprocessors listed on the <a href="/subprocessors.html">subprocessors</a>
page. We bind each one by contract to terms that protect the data at least as well as this addendum, stay responsible
for them, and tell you at least 30 days before adding or replacing one; you may object on reasonable grounds, and if we
cannot resolve the objection either side may end the affected service.</p>''')}
{sec(5, "Assistance", '''<p>We help you, taking into account the nature of the processing, to answer data-subject requests,
to secure the data, and with impact assessments and consultations with authorities.</p>''')}
{sec(6, "Personal data breaches", '''<p>We tell you without undue delay, and in any case within 48 hours of becoming aware,
of a breach affecting your personal data, with what we know, and keep you updated.</p>''')}
{sec(7, "Transfers", '''<p>We transfer personal data outside the EU/EEA only under an adequacy decision or the Standard
Contractual Clauses, as listed per subprocessor.</p>''')}
{sec(8, "Deletion and return", '''<p>When the service ends we return the personal data on request and delete it within 90
days, including from backups as they rotate, unless the law requires us to keep it.</p>''')}
{sec(9, "Audits", f'''<p>We make available the information needed to show compliance with this addendum and allow for and
contribute to audits by you or an auditor you appoint, on reasonable notice, at most once a year unless a breach or an
authority requires it. Requests: {PRIV}.</p>''')}
""")

PAGES["refunds.html"] = render(
    "refunds.html", "Cancellation and Refunds — Lumen8", "How a Lumen8 feasibility study, platform access or "
    "API plan is cancelled, and what is refunded.", "Cancellation and refunds",
    "How a Study, Platform access or an API plan is cancelled, and what is refunded.", f"""
{sec(1, "Studies", '''<p>You may cancel a Study at any time by written notice. You pay for the milestones delivered and
for work done on the current milestone up to the notice, as the SOW sets out; any amount you prepaid for work not yet
done is refunded within 30 days. If we cancel a Study for reasons that are not yours, we refund everything you paid for
work not delivered.</p>''')}
{sec(2, "Platform access and API plans", '''<p>A plan under an order form runs for the term it states and can be cancelled
for the end of that term. Where a plan is billed monthly, you may cancel at any time and access runs to the end of the
month already paid. We do not refund part-used periods unless the law requires it or we end the service early, in which
case we refund the unused part.</p>''')}
{sec(3, "Payments through our merchant of record", '''<p>When you pay online, our reseller and merchant of record (Paddle)
processes the payment and any refund, and its buyer terms apply to the payment. Refunds go back to the original payment
method.</p>''')}
{sec(4, "How to ask", f'''<p>Write to {CONTACT} with the invoice or order number. We confirm within 2 working days.</p>''')}
""")

PAGES["imprint.html"] = render(
    "imprint.html", "Legal Notice (Impressum) — Lumen8", "Who provides lumen8.ai, Lumen8 studies and the Lumen8 "
    "platform, and how to reach us.", "Legal notice", "Who provides this website, Lumen8 studies and the Lumen8 "
    "platform, and how to reach us. This page is the Impressum and mentions légales for lumen8.ai.", f"""
{sec(1, "Provider", f'''<div class="doc-table"><table><tbody>
<tr><th>Service</th><td>Lumen8 feasibility studies, the Lumen8 platform (app.lumen8.ai), the Lumen8 API (api.lumen8.ai) and
lumen8.ai</td></tr>
<tr><th>Trading name</th><td>Lumen8</td></tr>
<tr><th>Company</th><td>{op('name', 'registered company name')}</td></tr>
<tr><th>Registered office and postal address</th><td>{op('address', 'registered office and postal address')}</td></tr>
<tr><th>Register</th><td>{op('register', 'company register')}, number {op('number', 'company number')}</td></tr>
<tr><th>Business registration / tax number</th><td>{op('br', 'business registration number')}</td></tr>
<tr><th>Represented by</th><td>{op('director', 'director who represents the company')}</td></tr>
<tr><th>Email</th><td>{CONTACT}</td></tr>
<tr><th>Responsible for content</th><td>{op('director', 'director who represents the company')}, at the address above</td></tr>
</tbody></table></div>''')}
{sec(2, "Liability for content and links", '''<p>We take care with the content of these pages but cannot guarantee that it
is complete, correct or current. Figures on this site are illustrations, not study results. We are not responsible for
the content of external websites we link to; when we learn that a linked page breaks the law, we remove the link.</p>''')}
{sec(3, "Copyright", '''<p>The texts, images, software and design of this website are protected by copyright. Map and data
credits appear where the data is shown.</p>''')}
{sec(4, "Dispute resolution", '''<p>Lumen8 is offered to organisations. We are not obliged and not willing to take part in
dispute settlement proceedings before a consumer arbitration board.</p>''')}
""")

# ------------------------------------------------------------------------------------------------- study offer page
FAQ = [
    ("What does a Lumen8 feasibility study cost?",
     "Each study is priced per site or per programme after a short scoping call, because a single 50 MW solar site "
     "and a 300-village electrification plan are different jobs. You get a fixed price and a milestone schedule in "
     "the statement of work before anything starts."),
    ("How long does a study take?",
     "A pre-feasibility screen of one site or one district takes about two to three weeks from receiving the inputs. "
     "A full feasibility study with design, yield, cost and finance takes about four to eight weeks. The statement of "
     "work fixes the dates."),
    ("What do you need from us?",
     "The site boundary or the area of interest (KMZ, shapefile or coordinates), what you already know about demand "
     "and the grid, any tariff and financing assumptions you must use, and a contact who can answer questions. We "
     "fill the rest from satellite, weather, grid and census data and say where each input came from."),
    ("Is the study bankable?",
     "A Lumen8 study is a planning and feasibility study that names its data sources, assumptions and uncertainty. "
     "Lenders usually still appoint their own independent engineer for financial close; our deliverables are built so "
     "that engineer can check every number."),
    ("Who owns the results?",
     "You do. Once paid, you may use the deliverables for any purpose of your organisation and share them with "
     "lenders, partners, contractors and authorities."),
    ("Can we use the platform ourselves?",
     "Yes. Study customers get access to the Lumen8 platform for their study area during the study, and the agent API "
     "is available to teams that want to run the engine from their own tools; developers can try it with a free "
     "sandbox key from the developer page."),
]
faq_html = "\n".join(f"<details><summary>{html.escape(q)}<i></i></summary><p>{html.escape(a)}</p></details>"
                     for q, a in FAQ)
faq_ld = {"@type": "FAQPage", "@id": "https://lumen8.ai/studies.html#faq", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
svc_ld = {"@type": "Service", "@id": "https://lumen8.ai/studies.html#service",
          "name": "Solar, mini-grid and rural electrification feasibility studies",
          "serviceType": "Feasibility study", "provider": {"@id": "https://lumen8.ai/#organization"},
          "areaServed": "Worldwide", "url": "https://lumen8.ai/studies.html"}

HEARD = [("", "Choose one (optional)"), ("search", "Search engine"), ("ai", "AI assistant"), ("linkedin", "LinkedIn"),
         ("referral", "A colleague or partner"), ("event", "Event or conference"), ("press", "Article or press"),
         ("other", "Other")]
heard_opts = "".join(f'<option value="{v}">{html.escape(n)}</option>' for v, n in HEARD)
# "What do you need?" on the study forms (wave 4). The API's own docs send people to studies.html#request "choose API
# access"; lead-form.js files that choice as kind "api" (the Worker's API key request), the others as "study".
NEED = [("study", "A feasibility study"), ("platform", "Platform access"), ("api", "API access (production key)")]
need_opts = "".join(f'<option value="{v}">{html.escape(n)}</option>' for v, n in NEED)

PAGES["studies.html"] = render(
    "studies.html", "Solar and Mini-Grid Feasibility Studies — Lumen8",
    "Geospatial feasibility studies for utility-scale solar and storage, mini-grids and rural electrification: "
    "scope, deliverables, timeline and how to request one.", "Feasibility studies",
    "Pre-feasibility and feasibility studies for utility-scale solar and storage, mini-grids and rural "
    "electrification programmes, built on the Lumen8 engine and delivered by people who answer your questions.", f"""
<h2 id="offer">What you get</h2>
<div class="doc-table"><table>
<thead><tr><th></th><th>Pre-feasibility screen</th><th>Feasibility study</th><th>Programme plan</th></tr></thead>
<tbody>
<tr><th>For</th><td>One site or one district, to decide whether to go further</td><td>One site or a cluster you intend to
build</td><td>A country, province or funding programme: which villages, in what order, with what</td></tr>
<tr><th>Deliverables</th><td>Resource and constraint screen, indicative layout and size, yield range, cost and tariff
range, red flags, a short report</td><td>Layout and electrical concept, 8,760-hour energy model with losses, storage
sizing, grid-connection or mini-grid concept, CAPEX and OPEX build-up, LCOE, financial model with funding stack,
risk register, report and data files</td><td>Every unelectrified settlement screened and ranked, least-cost option per
settlement (grid, mini-grid, standalone), phased build order, investment plan, map files and dashboard access</td></tr>
<tr><th>Typical time</th><td>2 to 3 weeks</td><td>4 to 8 weeks</td><td>6 to 12 weeks</td></tr>
<tr><th>Price</th><td colspan="3">Fixed price per study, set in the statement of work after a scoping call. Billed by
milestone.</td></tr>
</tbody></table></div>
<h2 id="how">How it works</h2>
<ol class="doc-list">
<li><b>Scoping call</b> (30 minutes): your sites, your decision, the inputs you have.</li>
<li><b>Statement of work</b>: scope, deliverables, dates, milestones and a fixed price, for you to sign.</li>
<li><b>Study</b>: the engine runs, an analyst checks and explains every result; you see interim results on the
platform.</li>
<li><b>Delivery and review</b>: report, data files and a walk-through; corrections within the acceptance window.</li>
</ol>
<p>Every study names its data sources and assumptions and is governed by the <a href="/terms.html">terms of
service</a> and the statement of work.</p>
<p>Before you commission one, our guides explain what goes into a study and how to scope it:
<a href="/guides/mini-grid-feasibility-study/">the mini-grid feasibility study guide</a>,
<a href="/guides/mini-grid-feasibility-study/terms-of-reference/">terms of reference for a study</a>,
<a href="/guides/least-cost-electrification-planning/">least-cost electrification planning</a> and
<a href="/guides/">every guide</a>; terms are defined in the <a href="/glossary/">glossary</a>.</p>
<h2 id="request">Request a study</h2>
<form class="lead-form" id="lead-form" data-kind="study" novalidate>
  <label><span>Your name <span class="req">(required)</span></span><input name="name" autocomplete="name" required maxlength="120"></label>
  <label><span>Work email <span class="req">(required)</span></span><input name="email" type="email" autocomplete="email" required maxlength="200"></label>
  <label><span>Organisation <span class="req">(required)</span></span><input name="organisation" autocomplete="organization" required maxlength="160"></label>
  <label>What do you need?<select name="need">{need_opts}</select></label>
  <label><span>Sites or area, and what you need to decide <span class="req">(required)</span></span><textarea name="message" rows="4" required maxlength="2000"></textarea></label>
  <label>How did you hear about us?<select name="heard">{heard_opts}</select></label>
  <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <p class="form-note">We use these details only to answer you and prepare a proposal; see the
  <a href="/privacy.html">privacy notice</a>.</p>
  <button class="btn primary" type="submit"><span>Request a study</span></button>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>
<p>Prefer email? Write to <a href="mailto:sales@lumen8.ai?subject=Feasibility%20study">sales@lumen8.ai</a>.</p>
<h2 id="faq">Questions</h2>
<div class="faq">
{faq_html}
</div>
""", legal=False, extra_ld=[faq_ld, svc_ld], scripts='<script src="/lead-form.js" defer></script>\n')


# ---------------------------------------------------------------------------------------------- developers.html
# The API contract (OpenAPI), its developer page and llms.txt are linked only while they answer without a key. Checked
# by hand when this page is regenerated (curl -s -o /dev/null -w '%{http_code}' https://api.lumen8.ai/v1/openapi.json):
# all public since API v21 (api-06e096cc, 2026-12-10, re-checked 200 at 21:15 CET). If they ever need a key again, set
# False and the page sends people to the key request form instead. tools/check.py re-checks nothing online.
API_DOCS_PUBLIC = True
API = "https://api.lumen8.ai"

if API_DOCS_PUBLIC:
    contract = f"""<p>The whole contract is public, no key needed to read it:</p>
<ul class="doc-list">
<li><a href="{API}/docs" rel="noopener">API developer page</a>: quick start, MCP client set-up and webhook
verification.</li>
<li><a href="{API}/v1/openapi.json" rel="noopener">OpenAPI 3.1 document</a>: every route and tool, the error schema,
rate-limit headers, <code>Idempotency-Key</code> and the <code>job.finished</code> webhook.</li>
<li><a href="{API}/v1/tools" rel="noopener">Tool list with JSON schemas</a>: the same list the MCP
<code>tools/list</code> call returns.</li>
<li><a href="{API}/llms.txt" rel="noopener">llms.txt</a> for AI agents and the
<a href="{API}/.well-known/mcp.json" rel="noopener">MCP server card</a>.</li>
</ul>
<p>Calls that read or create your sites, designs and jobs need a key.</p>"""
    open_rows = (f'<a href="{API}/docs" rel="noopener">developer page</a>, '
                 f'<a href="{API}/v1/openapi.json" rel="noopener">OpenAPI</a>, '
                 f'<a href="{API}/v1/tools" rel="noopener">tools</a>, '
                 f'<a href="{API}/llms.txt" rel="noopener">llms.txt</a>, '
                 f'<a href="{API}/.well-known/mcp.json" rel="noopener">MCP server card</a>, '
                 f'<a href="{API}/v1/status" rel="noopener">status</a>, '
                 f'<a href="{API}/v1/changelog" rel="noopener">changelog</a>')
else:
    contract = """<p>The OpenAPI document (<code>GET /v1/openapi.json</code>) and the tool list with every argument
(<code>GET /v1/tools</code>, or the MCP <code>tools/list</code> call) come with your key.
<a href="#request-key">Request a key</a> to read them.</p>"""
    open_rows = (f'<a href="{API}/" rel="noopener">service card</a>, <a href="{API}/v1/status" rel="noopener">status</a>, '
                 f'<a href="{API}/v1/changelog" rel="noopener">changelog</a>')

# Sandbox keys (API 1.4.0, tightened in 1.5.0): POST /v1/keys/sandbox with {"name", "use_case"?}, no key needed; an
# l8_test_ key in its own organisation, 5 interactive design runs a day, 10 calls a minute, one job at a time (10-minute
# limit), run_batch <= 3 variants, optimise_plant <= 12 evaluations, sites <= 100 ha, 10 sites and 5 weather files per
# org, 14 days, not billed, shown once; issued at most 2 a day per address (IPv6 /64) and 50 a day overall. Any key can
# revoke itself (revoke_this_key, DELETE /v1/keys/self). Source: OpenAPI + /v1/changelog at 1.5.0, checked 2026-12-10.
SANDBOX_CURL = f"""<pre><code># 1. get a sandbox key: no sign-up, no key needed for this call
curl -X POST {API}/v1/keys/sandbox -H "Content-Type: application/json" \\
     -d '{{"name":"Your name or company","use_case":"what you want to try (optional)"}}'
# 2. the answer holds the key (shown once), its organisation, limits and expiry
export LUMEN8_KEY=l8_test_…
curl -H "Authorization: Bearer $LUMEN8_KEY" {API}/v1/me</code></pre>"""
SANDBOX_LIMITS = """<ul class="doc-list">
<li>An <code>l8_test_</code> key in its own organisation: it sees only the sites, designs and jobs it creates.</li>
<li>5 design runs a day at the interactive tier, one job at a time (up to 10 minutes each), and 10 calls a minute;
a dry run (<code>validate_design</code>) does not count as a run.</li>
<li>Smaller searches than a production key: <code>run_batch</code> up to 3 variants, <code>optimise_plant</code> up to
12 evaluations; sites up to 100 ha, 10 sites and 5 weather files per sandbox. Sites must be in Indonesia.</li>
<li>Valid for 14 days and not billed. The key is shown once, so store it when you get it; it can revoke itself
(<code>revoke_this_key</code>).</li>
<li>At most 2 sandbox keys a day per address, 6 per network and 50 in total.</li>
</ul>"""

dev_faq = [
    ("Which countries does the API cover?", "Indonesia today. A site boundary outside Indonesia is refused with a clear "
     "error. Other markets are run as feasibility studies, not through the API."),
    ("How do I get a key?", "For a first test, get a free sandbox key yourself with one request: 14 days, 5 design "
     "runs a day, not billed. For production work, request an organisation key with the form on this page or write "
     "to hello@lumen8.ai; production keys are issued by hand after a short call, and there is no public price list "
     "yet."),
    ("Is MCP the same API as REST?", "Yes. Both interfaces read one tool registry, so every tool has the same "
     "arguments and returns the same result through either."),
    ("Are the results bankable?", "No. The API gives planning and feasibility estimates with every assumption and "
     "warning stated. It is not an independent engineer's report or a detailed design."),
]
dev_faq_html = "\n".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in dev_faq)
dev_faq_ld = {"@type": "FAQPage", "@id": "https://lumen8.ai/developers.html#faq", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in dev_faq]}
dev_api_ld = {"@type": "WebAPI", "@id": "https://lumen8.ai/developers.html#api", "name": "Lumen8 Agent API",
              "description": "REST and MCP API that designs utility-scale solar and battery storage plants in "
              "Indonesia from a site boundary: layout, hourly energy yield, costs, finance and drawings.",
              "url": "https://lumen8.ai/developers.html", "provider": {"@id": "https://lumen8.ai/#organization"},
              "documentation": "https://lumen8.ai/developers.html"}

PAGES["developers.html"] = render(
    "developers.html", "Agent API for Solar and Storage Design (REST + MCP) — Lumen8",
    "The Lumen8 Agent API designs utility-scale solar and battery plants in Indonesia from a site boundary: layout, "
    "8,760-hour yield, costs, finance and drawings, over REST or MCP for AI agents.", "Agent API",
    "One API, two doors: REST for your software and MCP for AI agents. Send a site boundary in Indonesia and get "
    "back a solar and battery plant with its layout, hourly energy, costs, finance and drawings.", f"""
<h2 id="what">What it does</h2>
<p>The API runs the same engine as the Lumen8 platform, stage by stage:</p>
<ol class="doc-list">
<li><b>Site</b>: you send a boundary (KMZ, KML or GeoJSON). The API returns the area, the province and district, and
the grid around it: the medium-voltage network, substations, power plants and high-voltage lines, with distances,
and the utility's expansion plans for the province.</li>
<li><b>Resource</b>: an hourly weather year for the site from the satellite record, terrain, far
horizon, soiling from the rain record and ground albedo. You can also upload your own measured weather file.</li>
<li><b>Layout</b>: modules, structures (fixed tilt or single-axis trackers), inverters, strings and roads placed
inside the boundary, with near shading.</li>
<li><b>Energy yield</b>: an 8,760-hour simulation from irradiance to the connection point, with the loss chain,
clipping, export limits and battery dispatch.</li>
<li><b>Finance</b>: capital and operating costs, the grid connection, LCOE, IRR, NPV and debt cover, with a cash flow
you can open in a spreadsheet.</li>
</ol>
<p>Each run states its assumptions and warnings, records the engine version, and can be exported as a layout
(GeoJSON, KMZ, DXF, LandXML), a single-line diagram, a bill of quantities, an hourly CSV, a cash-flow workbook, a
PVsyst or SAM case, or a design report in English or Indonesian.</p>
<p>Want to see the steps before writing code? The <a href="/demo/" data-demo-link>interactive demo</a> walks through a
simplified, illustrative version in your browser.</p>

<h2 id="interfaces">REST and MCP</h2>
<div class="doc-table"><table><tbody>
<tr><th>MCP (for AI agents)</th><td><code>POST {API}/mcp</code>: Streamable HTTP, stateless JSON</td></tr>
<tr><th>REST</th><td><code>{API}/v1/…</code></td></tr>
<tr><th>Authentication</th><td><code>Authorization: Bearer l8_live_…</code> (production) or <code>l8_test_…</code>
(sandbox), or the same key in <code>X-API-Key</code>, on every call</td></tr>
<tr><th>Open without a key</th><td>{open_rows}</td></tr>
</tbody></table></div>
{contract}
<p>A typical MCP client entry (the exact file depends on your agent):</p>
<pre><code>{{"mcpServers": {{"lumen8": {{"url": "{API}/mcp",
  "headers": {{"Authorization": "Bearer l8_live_…"}}}}}}}}</code></pre>

<h2 id="tools">The tools</h2>
<div class="doc-table"><table>
<thead><tr><th>Group</th><th>Tools</th></tr></thead>
<tbody>
<tr><th>Site and grid</th><td><code>create_site</code>, <code>get_site</code>, <code>list_sites</code>,
<code>update_site</code>, <code>delete_site</code>, <code>grid_context</code>, <code>upload_weather</code></td></tr>
<tr><th>Design runs</th><td><code>validate_design</code> (dry run, under a second, not billed), <code>run_design</code>,
<code>run_batch</code> (2 to 20 variants on one site), <code>optimise_plant</code> (search for the best LCOE, IRR, NPV
or debt cover), <code>rerun_design</code>, <code>size_storage</code></td></tr>
<tr><th>Jobs</th><td><code>get_job</code> (long-poll), <code>list_jobs</code>, <code>cancel_job</code></td></tr>
<tr><th>Results</th><td><code>get_design</code>, <code>list_designs</code>, <code>compare_designs</code>,
<code>shading_report</code>, <code>export_design</code> (signed one-hour links)</td></tr>
<tr><th>Reference</th><td><code>list_catalog</code>, <code>get_schema</code>, <code>changelog</code>, <code>whoami</code></td></tr>
<tr><th>Keys and webhooks</th><td><code>revoke_this_key</code>, <code>rotate_webhook_secret</code>,
<code>test_webhook</code>, <code>replay_webhook</code>, <code>get_usage</code></td></tr>
</tbody></table></div>
<p>Runs are asynchronous jobs: pass <code>wait_s</code> to wait inline, or poll. An <code>Idempotency-Key</code> header
returns the same job for the same request, a <code>callback_url</code> receives the finished job signed with HMAC, and
<code>engine_version</code> refuses a silent engine change. Requests the engine would refuse fail at once with HTTP 400
and are never queued.</p>
<p>Reference pages: <a href="/help/api/tool-create-site.html">create_site</a>,
<a href="/help/api/tool-validate-design.html">validate_design</a>,
<a href="/help/api/tool-export-design.html">export_design</a>,
<a href="/help/api/tool-upload-weather.html">upload_weather</a>,
<a href="/help/api/handle-api-errors.html">errors</a> and the <a href="/help/">help centre</a>.</p>

<h2 id="sandbox">Try it: get a free 14-day sandbox key</h2>
<p>You can start without talking to us. One request returns a sandbox key:</p>
{SANDBOX_CURL}
{SANDBOX_LIMITS}
<p>When you need more runs, your own limits or a key that does not expire, <a href="#request-key">request a
production key</a>.</p>

<h2 id="example">A first call</h2>
<pre><code>K="Authorization: Bearer $LUMEN8_KEY"
# a design on an existing site: 20 MW export limit, 10 MW / 4 h battery; wait up to 50 s inline
curl -H "$K" -H "Content-Type: application/json" -X POST {API}/v1/sites/site_…/designs \\
     -d '{{"design":{{"export_limit_mw":20,"bess":{{"power_mw":10,"duration_h":4}}}},"wait_s":50}}'
curl -H "$K" "{API}/v1/jobs/job_…?wait_s=50"</code></pre>

<h2 id="request-key">Request a production key</h2>
<p>Tell us what you want to build. Production keys are issued per organisation by hand, usually with a short call
first; we answer from hello@lumen8.ai. To try the API first, <a href="#sandbox">get a sandbox key</a>. How access is
scoped and priced: <a href="/pricing.html">how engagements work</a>.</p>
<form class="lead-form" id="lead-form" data-kind="api" novalidate>
  <label><span>Your name <span class="req">(required)</span></span><input name="name" autocomplete="name" required maxlength="120"></label>
  <label><span>Work email <span class="req">(required)</span></span><input name="email" type="email" autocomplete="email" required maxlength="200"></label>
  <label><span>Organisation <span class="req">(required)</span></span><input name="organisation" autocomplete="organization" required maxlength="160"></label>
  <label><span>What you want to build, and roughly how many sites <span class="req">(required)</span></span><textarea name="message" rows="4" required maxlength="2000"></textarea></label>
  <label>How did you hear about us?<select name="heard">{heard_opts}</select></label>
  <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <p class="form-note">We use these details only to answer you; see the <a href="/privacy.html">privacy notice</a>.</p>
  <button class="btn primary" type="submit"><span>Request a production key</span></button>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>
<p>Prefer email? Write to <a href="mailto:hello@lumen8.ai?subject=Lumen8%20API%20key">hello@lumen8.ai</a>. Need the
answer rather than the API? <a href="/studies.html">Request a feasibility study</a>.</p>

<h2 id="faq">Questions</h2>
<div class="faq">
{dev_faq_html}
</div>
""", legal=False, extra_ld=[dev_faq_ld, dev_api_ld], eyebrow="For developers",
    scripts='<script src="/lead-form.js" defer></script>\n')



# ------------------------------------------------------------------------------------------------- pricing.html
# Launch readiness (review 2026-12-10, GTM/Pay lines): an honest "how engagements work" page. No price is invented:
# studies are fixed-price per statement of work, platform and API access are quoted on request (owner decision D-L1
# open). Limits quoted for the API are the code defaults (services/utility-api, origin/master 06e096cc).
eng_faq = [
    ("Why is there no price list?", "Every study is scoped to its sites and the decision it has to support, so it is "
     "priced in the statement of work after a scoping call. API and platform access are quoted per organisation "
     "while the first customers are onboarded. A public price list will appear on this page when there is one."),
    ("Can I try it before I pay?", "Yes. The interactive demo shows the steps in your browser without an account, and "
     "the agent API gives anyone a free sandbox key with one request (14 days, 5 design runs a day, not billed). "
     "Platform access and production API keys start with a short call."),
    ("How do I pay?", "Against invoice, by milestone, as the statement of work or order form sets out. When online "
     "payment is offered, it runs through our reseller and merchant of record, as the cancellation and refunds page "
     "explains."),
    ("Which countries do you work in?", "Studies anywhere the data supports them; the agent API designs sites in "
     "Indonesia only."),
]
eng_faq_html = "\n".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in eng_faq)
eng_faq_ld = {"@type": "FAQPage", "@id": "https://lumen8.ai/pricing.html#faq", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in eng_faq]}

PAGES["pricing.html"] = render(
    "pricing.html", "Pricing and How Engagements Work — Lumen8",
    "How working with Lumen8 runs: a scoping call, a fixed-price feasibility study, then platform or API access. "
    "Prices are set per engagement and given on request; API sandbox keys are free.", "How engagements work",
    "Most work starts with a feasibility study at a fixed price agreed before it starts. Platform and API access "
    "follow for teams that want to run the engine themselves, and developers can try the API with a free sandbox key. "
    "Prices are on request: we do not publish a price list yet.", f"""
<h2 id="stages">The stages</h2>
<div class="doc-table"><table>
<thead><tr><th>Stage</th><th>What happens</th><th>Price</th></tr></thead>
<tbody>
<tr><th>1. Scoping call</th><td>About 30 minutes: your sites or area, the decision you need to make and the data you
already have. You leave knowing which study fits, if any.</td><td>Leads to a written proposal with the price</td></tr>
<tr><th>2. Feasibility study</th><td>A pre-feasibility screen (typically 2 to 3 weeks), a feasibility study (4 to 8
weeks) or a programme plan (6 to 12 weeks). Scope, deliverables, dates and milestones are fixed in a statement of
work. <a href="/studies.html">What each study delivers</a>.</td><td>Fixed price per study, in the statement of work;
billed by milestone</td></tr>
<tr><th>3. Platform access</th><td>Study customers work with their results on the Lumen8 platform: interim results
during the study, then the sites, designs and files afterwards. Access is set up for your team by us.</td><td>On
request, in the order form</td></tr>
<tr><th>4. API access</th><td>Developers and AI agents run the utility-scale engine (Indonesia) over REST or MCP with
an organisation key. The <a href="/developers.html">contract is public</a>. Try it first with a free 14-day
<a href="#sandbox">sandbox key</a>; production keys are issued by hand after a short call.</td><td>Sandbox: free.
Production: on request, in the order form</td></tr>
</tbody></table></div>

<h2 id="sandbox">Try it: get a free 14-day sandbox key</h2>
<p>Developers and AI agents can try the API without a call or a contract:</p>
{SANDBOX_CURL}
{SANDBOX_LIMITS}
<p>The <a href="/developers.html#sandbox">developer page</a> shows the next calls.</p>

<h2 id="api">Production API access in detail</h2>
<ul class="doc-list">
<li>One key per organisation, or several; every site, design and job belongs to that organisation.</li>
<li>Default limits per production key: 60 requests a minute and 200 design runs a day. Other limits are set in the
order form.</li>
<li>Only design runs count as runs. A dry run (<code>validate_design</code>) and a job that fails are not billed.</li>
<li>Every response carries rate-limit headers, and <code>get_usage</code> shows calls and runs per day.</li>
</ul>

<h2 id="not-yet">What we do not offer yet</h2>
<ul class="doc-list">
<li>A public price list, or a self-serve sign-up for the platform or for production API keys (only sandbox keys
are self-serve).</li>
<li>Online card payment.</li>
<li>Results that replace an independent engineer's report: studies and API runs are planning and feasibility
estimates with every assumption stated.</li>
</ul>
<p>Cancellation and refunds are set out on the <a href="/refunds.html">cancellation and refunds page</a>, and every
engagement is governed by the <a href="/terms.html">terms of service</a>.</p>
<div class="actions"><a class="btn primary" href="/studies.html#request"><span>Request a study</span></a>
<a class="btn ghost" href="/developers.html#request-key"><span>Request a production API key</span></a></div>

<h2 id="faq">Questions</h2>
<div class="faq">
{eng_faq_html}
</div>
""", legal=False, extra_ld=[eng_faq_ld], eyebrow="Pricing")


# ------------------------------------------------------------------------------------------------ security.html
# Only what the code or the live service shows (checked 2026-12-10 against the app and API at origin/master 06e096cc
# and live headers; the backup line from the 2026-11-13 ops audit, re-verified by the 2026-12-10 re-review: daily,
# encrypted, to two other servers in NL, no off-site copy). Wave 4 (re-review P1-4): one shared sign-in per
# deployment, hosting without provider names, sandbox keys; key self-revoke (revoke_this_key, DELETE /v1/keys/self),
# webhook secret rotation, delete_site removing job records and the sandbox purge are live since API 1.5.0 (OpenAPI
# and /v1/changelog checked 2026-12-10 23:25 CET). No certification, audit or test is claimed that
# does not exist; the "not in place yet" list says so.
PAGES["security.html"] = render(
    "security.html", "Security and Data Handling — Lumen8",
    "How Lumen8 protects the platform, the agent API and your data: where it runs, organisation-scoped API keys, "
    "signed webhooks and links, backups, and what is not in place yet.", "Security and data handling",
    "What protects your sites, designs and files today, stated plainly, including what is not in place yet.", f"""
<h2 id="where">Where your data lives</h2>
<p>The platform (app.lumen8.ai) and the agent API (api.lumen8.ai) run on a server in the Netherlands (EU) that we
operate ourselves. The API's data is backed up to a second and a third server, also ours and also in the Netherlands
(see <a href="#backups">backups</a>). Traffic reaches the servers through a content
delivery and security network, over HTTPS only: plain HTTP is redirected and browsers are told to use HTTPS (HSTS).
The outside services that touch personal data are listed on the <a href="/subprocessors.html">subprocessors
page</a>.</p>
<p>Your sites, designs and files are yours: we use them to deliver your study or run your requests, as the
<a href="/terms.html">terms</a> and the <a href="/dpa.html">data processing addendum</a> set out.</p>

<h2 id="api">Agent API</h2>
<ul class="doc-list">
<li><b>Organisation-scoped keys.</b> Every key belongs to one organisation. Sites, designs, jobs, exports and usage
are filtered by that organisation; asking for another organisation's record returns "not found". An automated test
with two organisations tries to cross that line, and it has to pass before each API release ships.</li>
<li><b>Keys stored as hashes.</b> A key is shown once when it is issued; we keep only a SHA-256 hash of it and
compare in constant time. Keys carry scopes (read, write, grid data). A key holder can revoke their own key at once
(<code>revoke_this_key</code>, or <code>DELETE /v1/keys/self</code>), and so can we.</li>
<li><b>Sandbox keys.</b> Anyone can get a sandbox key (<code>l8_test_…</code>) without signing up, through
<code>POST /v1/keys/sandbox</code>. It works in its own isolated organisation, so it sees only what it created; it is
valid for 14 days, rate limited (10 calls a minute, 5 design runs a day, one job at a time), held to small sites and
searches, runs on a shared lane of its own, and is not billed. At most 2 are issued a day per address, 6 per
network and 50 in total. A sandbox organisation is deleted 30 days after its key expires. <a href="/developers.html#sandbox">How to get
one</a>.</li>
<li><b>Limits.</b> Per-key request and daily run limits, a queue cap per organisation, and invalid keys throttled
per address after 20 failures a minute.</li>
<li><b>Strict input.</b> Every tool has a schema that refuses unknown fields; contradictory requests are refused
before they are queued; request bodies have a size cap.</li>
<li><b>Signed webhooks.</b> Finished-job callbacks are signed with HMAC-SHA256 under a secret per organisation, with
a timestamp in the <code>X-Lumen8-Signature</code> header. Callbacks go only to public HTTPS addresses: private,
loopback and local-network targets are refused, the address is checked again when the connection is made, and
redirects are not followed. An organisation can replace its webhook secret at any time
(<code>rotate_webhook_secret</code>).</li>
<li><b>Expiring download links.</b> Export links are signed and expire after one hour. Downloaded drawings and
reports are served inert (no scripts run from them).</li>
<li><b>Request logs hold metadata, not content.</b> The usage log records organisation, key id, tool, time and result
code for each call, not the request body.</li>
<li><b>Idempotency.</b> An <code>Idempotency-Key</code> returns the same job for the same request for 24 hours and is
refused if the request body changes.</li>
</ul>

<h2 id="platform">Platform</h2>
<ul class="doc-list">
<li>Access is by invitation, for study customers. Sign-in is one shared access password per deployment, checked in
front of the application, with repeated wrong attempts throttled; it is not a password per customer team or per
person (see <a href="#not-yet">not in place yet</a>).</li>
<li>A Content Security Policy without <code>unsafe-eval</code>; the application cannot be framed by other sites.</li>
<li>Requests that change data must come from the platform itself: cross-site and anonymous write requests are
refused.</li>
<li>Responses carry <code>nosniff</code>, a strict referrer policy and a permissions policy.</li>
</ul>

<h2 id="website">This website</h2>
<ul class="doc-list">
<li>Security headers on every page: a Content Security Policy, <code>frame-ancestors 'none'</code>,
<code>nosniff</code>, a strict referrer policy and HSTS.</li>
<li>Fonts are served from lumen8.ai itself, so reading a page sends your address to no font service.</li>
<li>Analytics are cookieless until you consent, in the EU; see the <a href="/privacy.html">privacy notice</a>.</li>
<li>The study and API key forms are rate limited and keep only what you type into them.</li>
</ul>

<h2 id="backups">Backups</h2>
<p>The API's data (sites, designs, jobs and key hashes) is backed up every day, encrypted, to a second and a third
server that we operate, both also in the Netherlands. A restore from that backup was tested when it was set up, in
November 2026. There is no copy with a separate hosting provider or outside the Netherlands yet.</p>

<h2 id="not-yet">Not in place yet</h2>
<p>So you can weigh the above fairly:</p>
<ul class="doc-list">
<li>No security certification (such as ISO 27001 or SOC 2) and no independent penetration test yet.</li>
<li>No individual user accounts, single sign-on or two-step sign-in on the platform yet. Sign-in is one shared
access password per deployment, not one per customer team: everyone who has it signs in to the same deployment.</li>
<li>No published retention period for production API data: sites, designs and jobs stay until you delete them
(<code>delete_site</code> removes a site with its designs, job records and uploaded weather) or ask us to. Sandbox
organisations are deleted 30 days after their key expires.</li>
<li>No backup copy with a separate hosting provider or outside the Netherlands (see <a href="#backups">backups</a>).</li>
</ul>

<h2 id="report">Reporting a security problem</h2>
<p>Write to {CONTACT} with "Security" in the subject and enough detail to reproduce it. We answer, fix what is real,
and thank the people who report problems. We do not run a paid bug bounty. The same contact is published in
<a href="/.well-known/security.txt">/.well-known/security.txt</a>.</p>
""", legal=False, eyebrow="Trust")


# ----------------------------------------------------------------------------------------------- changelog.html
# Public-facing releases only, in plain words and without data-provider names. The machine-readable API history is
# GET https://api.lumen8.ai/v1/changelog.
CHANGES = [
    ("2026-12-10", "Agent API 1.5.0", [
        "Air temperature, wind, humidity and rain for soiling now come from the same satellite record as the "
        "irradiance; yields move by about one to two per cent at the test sites.",
        "The province that sets the tariff ceiling comes from an open-licence boundary set, with a note when a site "
        "is within 3 km of a provincial border.",
        "Grid connection: small plants near a medium-voltage line get a 20 kV route to it as a second option, chosen "
        "when it is cheaper and within the voltage-drop and loss limits; the switchgear follows the connection "
        "voltage, a pricing error on lines of three or more circuits is fixed, and results show the grid "
        "connection's share of the capital cost.",
        "Sandbox keys are limited to small, interactive runs, one job at a time, on a lane of their own.",
        "Any key can revoke itself, an organisation can replace its webhook secret, deleting a site also deletes "
        "its job records, and expired sandbox organisations are deleted after 30 days.",
        "Webhook addresses are checked more strictly, and the data sources with the attribution their licences "
        "require are listed at /v1/attributions."]),
    ("2026-12-10", "Agent API 1.4.0", [
        "Sandbox keys: one request without a key returns a test key in its own organisation, valid 14 days, with 5 "
        "design runs a day and 10 calls a minute, not billed.",
        "Loss waterfall: the loss chain as energy, from the irradiation on the modules down each loss to the plant "
        "output.",
        "Webhooks: the receiving address is checked again when the connection is made, a finished job can be "
        "re-sent with the same event id, and a job lists its last ten deliveries.",
        "JSON request bodies are capped at 8 MB; a site boundary upload keeps its own larger limit.",
        "The service tests itself on a schedule: a check of the public endpoints every 15 minutes and a full design "
        "run every 6 hours."]),
    ("2026-12-10", "Agent API 1.3.0", [
        "The API contract is public: the OpenAPI document, the tool list, the developer page, llms.txt and the MCP "
        "server card answer without a key.",
        "Two runs started at once on a new site now share one weather set instead of fetching their own.",
        "Single-axis tracker yields in the humid tropics are lower where the weather came from the global archive: "
        "its split of direct and diffuse light is corrected hour by hour.",
        "Webhooks carry an event id that stays the same on retries; a signed test ping and a usage report per day "
        "and tool are new.",
        "Weather sources in API results are described as satellite record or global weather archive (some notes and "
        "warnings still carry source ids; they are being changed)."]),
    ("2026-12-10", "Website", [
        "Agent API page for developers with a key request form, now linking the public API documentation.",
        "Bahasa Indonesia pages for the home page, rural electrification, utility-scale solar, feasibility studies "
        "and the Agent API.",
        "The interactive demo in seven languages.",
        "Pricing, security and this changelog.",
        "Fonts served from lumen8.ai itself, and lighter pages on phones.",
        "The agent API page and pricing describe the free sandbox keys, with a first request to copy; the security "
        "page states the shared platform sign-in, the hosting and backups plainly, and what is not in place yet.",
        "The study request form asks what you need (a study, platform access or API access).",
        "Bahasa Indonesia menus and footer on the Indonesian pages, and a security.txt for reporting problems."]),
    ("2026-12-04", "Website", [
        "Electrification-gap explorer for Indonesia, guides with on-page calculators, and Markdown copies of every "
        "page for AI readers."]),
    ("2026-11-29", "Website", ["Help centre with platform how-tos and a reference page per API tool."]),
    ("2026-11-27", "Website", ["Terms, privacy notice, data processing addendum, subprocessors, and the feasibility "
                               "study offer with a request form."]),
    ("2026-11-14", "Agent API 1.2.0", [
        "Battery firm-capacity blocks are tested at the meter; impossible grid connections fail at the electrical "
        "stage instead of returning a result.",
        "About forty contradictory requests are refused up front, naming the field and what would be consistent.",
        "Compact design summaries, structured warnings, and failed jobs never billed.",
        "New tools: goal-seek one input for a target result, LCOE against battery size, and an export that "
        "rebuilds the headline numbers from the design's own files.",
        "A validation report comparing the engine with independent references."]),
    ("2026-11-13", "Agent API 1.1.0", [
        "Upload your own measured weather, size a battery for a firm block, and battery degradation by calendar and "
        "cycles."]),
    ("2026-11-12", "Agent API 1.0.0", [
        "First release: a site boundary in Indonesia in; layout, electrical design, 8,760-hour yield, battery, "
        "costs, finance and drawings out, over REST and MCP.",
        "Jobs that survive restarts, honest job status, validation before anything is queued, and the engine "
        "version recorded on every design."]),
]
def _rid(d: str, what: str) -> str:
    return f'r-{d}-{re.sub(r"[^a-z0-9]+", "-", what.lower()).strip("-")}'


change_html = "\n".join(
    f'<h2 id="{_rid(d, what)}"><time datetime="{d}">'
    f'{datetime.date.fromisoformat(d).day} {datetime.date.fromisoformat(d).strftime("%B %Y")}</time>: '
    f'{html.escape(what)}</h2>\n<ul class="doc-list">' + "".join(f"<li>{html.escape(c)}</li>" for c in items) + "</ul>"
    for d, what, items in CHANGES)

PAGES["changelog.html"] = render(
    "changelog.html", "Changelog: Agent API and Website — Lumen8",
    "What changed in the Lumen8 agent API, its engine and the lumen8.ai website, release by release, in plain words.",
    "Changelog", "What changed in the agent API and on this website, newest first. The machine-readable API history "
    f'is at <a href="{API}/v1/changelog" rel="noopener">api.lumen8.ai/v1/changelog</a>.', change_html,
    legal=False, eyebrow="Changelog")


def not_found_page() -> str:
    """404.html: GitHub Pages serves it for any missing path, so every link is root-absolute and it is never indexed."""
    page = render(
        "404.html", "Page not found — Lumen8", "This page does not exist on lumen8.ai. Find the modules, studies and help centre from here.", "Page not found",
        "The address may be mistyped, or the page has moved.", """
<p>Try one of these instead:</p>
<ul>
<li><a href="/">Home</a>: what Lumen8 does</li>
<li><a href="/modules.html">Modules</a>: the fourteen modules</li>
<li><a href="/utility-scale.html">Utility scale</a> and <a href="/rural-electrification.html">rural electrification</a></li>
<li><a href="/studies.html">Feasibility studies</a>: request a study</li>
<li><a href="/help/">Help centre</a>: guides and API reference</li>
</ul>
""", legal=False)
    page = page.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex,follow">')
    page = re.sub(r'<link rel="canonical"[^>]*>\n', '', page)
    page = re.sub(r'<meta property="og:url"[^>]*>\n', '', page)
    page = re.sub(r'<script type="application/ld\+json">.*?</script>', '', page, flags=re.S)
    page = page.replace('<span class="eyebrow">Feasibility studies</span>', '<span class="eyebrow">Error 404</span>')
    return page.replace(f'<p class="doc-updated">Updated {UPDATED}</p>\n', '')


PAGES["404.html"] = not_found_page()


def main() -> None:
    for name, text in PAGES.items():
        (ROOT / name).write_text(email_off(text), encoding="utf-8", newline="\n")
        print("wrote", name)


if __name__ == "__main__":
    main()
