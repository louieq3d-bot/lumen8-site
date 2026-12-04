# Lumen8 messaging

How Lumen8 talks about itself. Every claim here comes from the live site (`index.html`, `studies.html`, `llms.txt`
in this repo) or the launch plan (`businesses/mothership/docs/launch/LUMEN8.md`). If a sentence is not backed there,
don't use it.

## The name

- In running text, write **Lumen8**: capital L, lower-case "umen", the numeral 8, one word. This is how lumen8.ai
  writes it in titles, headings and body copy ("Lumen8 turns a point on a map into...").
- **LUMEN8** in capitals belongs to the logo and to all-capitals labels only (the site footer reads
  "© 2026 LUMEN8 · SUSTAINABLE DEVELOPMENT PLATFORM"). Don't write LUMEN8 in a sentence.
- Never Lumen 8, Lumen-8, LumenEight, Lumeneight, Lumen8.ai as the company name, or L8 in public copy.
  (L8 is only an internal ticket prefix.)
- The domain is lumen8.ai, in lower case. The app is app.lumen8.ai; the agent API is api.lumen8.ai.

## Names that must not appear in Lumen8 copy

- **Old names and old brands:** Ampowr, AmpiTOWER, Helioflux. They are retired. Never use them in public, and don't
  explain that they existed. (The site's own check, `tools/check.py`, already fails a page that names Ampowr or
  Helioflux.)
- **Sister brands:** HelioAtlas, HelioField, AgrosIQ and dBCAD are separate businesses. They left the Lumen8 platform
  and lumen8.ai in October 2026. Don't mix them into Lumen8 copy, don't list them as Lumen8 modules or products,
  and don't borrow their lines, numbers or screenshots. The same goes for the other group businesses, such as
  Amproteq and The Old World Atlas. Cross-links between brands are a separate decision (launch plan L8-GRO-18).

## Descriptor and line

| Use | Text | Source |
|---|---|---|
| Descriptor (beside or under the logo, in titles) | Sustainable development platform | Lockup, site footer, hero eyebrow |
| Line (headlines, social, decks) | Infrastructure for a sustainable world. | Home hero headline |
| Support line | Pick a point on a map. Get the project, with the numbers behind it. | Social library line (`social-library/lumen8/brand/brand.json`), built from the home page's "Start with a point" step |
| Study line | Feasibility studies for clean power and energy access, built on one geospatial engine. | Paraphrase of `llms.txt` and `studies.html` |
| Call to action | Request a study. Secondary: Request access. | Site buttons |
| Contact | Studies and sales: sales@lumen8.ai. Everything else: hello@lumen8.ai. | `llms.txt` |

## One-liner

Lumen8 turns a point on a map into a project for clean power, energy access, food, water and connectivity: screened,
designed, costed and financed on one engine.

## Descriptions

Use these word for word in listings and directories (launch plan L8-LNK-01). Word counts are given in brackets.

**About 25 words** (25)

Lumen8 is a sustainable development platform. It sells feasibility studies for utility-scale solar and storage,
mini-grids and rural electrification, built on its geospatial planning engine.

**About 50 words** (50)

Lumen8 is a geospatial planning engine and feasibility-study service for clean power and energy access. It
delivers pre-feasibility screens, feasibility studies and programme plans for utility-scale solar and storage,
mini-grids and rural electrification. Study customers use the platform at app.lumen8.ai, and teams can run the engine
through its agent API.

**About 150 words** (150)

Lumen8 is a sustainable development platform: one geospatial engine for the infrastructure sustainable development
runs on, from clean power and energy access to food, water and connectivity. Start with a coordinate, a village
name or a drawn boundary. The engine reads the site from satellite imagery, building footprints, terrain, solar
resource and grid maps, then produces the layout, the electrical design, the energy model, the cost and the financial
model. Every value is stamped with its source and its date, and modelled data is labelled as modelled.

Lumen8 sells this as fixed-price feasibility studies: a pre-feasibility screen for one site or district, a full
feasibility study for a site you intend to build, or a programme plan that ranks every unelectrified settlement in a
province or country. An analyst checks and explains every result. Study customers get the platform for their
study area, and an agent API runs the engine.

**About 300 words** (300)

Lumen8 is a sustainable development platform. It turns a point on a map into a project for clean power, energy
access, food, water and connectivity, on one geospatial engine and one standard of evidence.

The input is small: a coordinate, a village name, a drawn boundary or a list of sites. The engine reads the site from
orbit, fusing satellite imagery, building footprints, terrain, solar resource, grid proximity, hazards and climate
projections into one profile. It then designs the asset: layout, electrical design, storage sizing and code checks,
followed by cost, tariff, yield and risk in a financial model with scenarios and funding stacks. Every number carries
its source and date. Real, modelled and placeholder data are labelled differently, and each run is hashed so a
reviewer can confirm a document matches the analysis behind it.

Lumen8 sells feasibility studies built on the engine. A pre-feasibility screen covers one site or district and
answers whether to go further. A feasibility study covers a site or cluster you intend to build, with an
8,760-hour energy model, storage sizing, CAPEX and OPEX, LCOE, a financial model and a risk register. A programme plan
screens and ranks every unelectrified settlement in a country, province or funding programme, picks the least-cost
option for each (grid, mini-grid or standalone) and sets a phased build order. Each study has a fixed price in a
statement of work, and an analyst checks and explains every result.

The platform was built and proven on Indonesia, where it indexed 8,493 villages. The utility-scale engine runs
anywhere on Earth. Lumen8 is for developers and EPCs, governments and agencies, and development-finance lenders.
Results are planning and feasibility estimates, not detailed engineering design; lenders usually still appoint
their independent engineer, and Lumen8's deliverables are built so that engineer can check every number.

## Boilerplate (press releases, decks, the foot of a post)

**About Lumen8.** Lumen8 is a sustainable development platform. Its geospatial planning engine screens, designs and
costs clean power and energy-access projects, from utility-scale solar and storage to village mini-grids, and Lumen8
delivers fixed-price feasibility studies built on it. Study customers get the platform at app.lumen8.ai; an agent
API is available at api.lumen8.ai. Learn more at lumen8.ai.

## Proof points (present tense; all on lumen8.ai)

Use these exactly as worded. The figures are the site's own; don't round them up or add to them.

- **Built on a whole country.** The platform was built and proven across Indonesia, with national-scale data and
  its provenance on every module.
- **Indonesia numbers on the home page:** 8,493 villages indexed and screened; 5,018 port facilities mapped;
  34,371 tower sites scored for solar; 15.1 M ha of agricultural land classified by crop; 174 turbine models
  compared; 203,708 km of grid network predicted.
- **Every number carries its source.** Each dataset is stamped with where it came from and how fresh it is; real,
  modelled and placeholder data are labelled differently.
- **Every run is reproducible.** The same inputs give the same outputs, and each run is hashed.
- **Every design is checked against code.** Electrical designs run through standards-based rule sets; failures are
  reported, not hidden.
- **The full pack from one run:** a fourteen-tab engineering pack, the drawing set in DXF, LandXML civil surfaces,
  the financial model, an executive briefing, grant drafts, the carbon ledger and an offline field pack.
- **Three study types** with typical times of 2 to 3 weeks (pre-feasibility screen), 4 to 8 weeks (feasibility
  study) and 6 to 12 weeks (programme plan). Each has a fixed price per statement of work, billed by milestone.
- **You own the results.** Once paid, study deliverables can be used for any purpose of the customer's
  organisation and shared with lenders, partners, contractors and authorities.

## Who it is for (the site's three readers)

- **Developers and EPCs:** screen a portfolio, then take the best sites straight to engineering.
- **Governments and agencies:** see every candidate on one map with cost, impact and grid-arrival timing.
- **Capital, DFIs and insurers:** underwrite from evidence, with every figure traced to its source.

## Voice and tone

- Plain, exact and calm. Say what the engine does and what comes out of it. Let the numbers carry the weight.
- Sentence case for headlines. No exclamation marks. British spelling, as on the site (programme, electrification
  planning, organisation).
- Short sentences with concrete nouns: site, boundary, village, mini-grid, layout, yield, tariff, CAPEX, LCOE,
  statement of work, analyst.
- Be honest about limits. The site says "Does it replace an engineer? No." Copy should sound the same.
- Name the data, not the hype: "from satellite imagery, terrain and grid maps", never "AI magic".
- Write units the standard way: MW, kWh, km, ha, tCO2e. Use a comma for thousands (8,493).

## Words and claims we never use

- **"Bankable" as a promise about a study.** The site's FAQ says a Lumen8 study is a planning and feasibility study,
  and lenders usually appoint their own independent engineer. "Bankable dossier" is only the name of one deliverable.
- "Guaranteed", "certified", "approved", "accurate to", "independent engineer's report", "detailed design".
- "Revolutionary", "game-changing", "disruptive", "magic", "AI-powered" as decoration, "world's first", "best-in-class".
- "Beta", "pilot" (as a product label), "roadmap" or "coming soon" in public copy. Modules the site labels Early or
  Soon (Hydro, Geothermal, Aqua, Hydroponics, Supply Chain, Portfolio) are named with that label or not at all.
- A price or price range. No list price is set (launch plan D-L1); studies are "priced per site or per programme".
- Customer names, testimonials, partner logos, case-study results or endorsements. None are published yet. The
  Sustainable Development Goals are the United Nations'; say "mapped to the goals", never "UN-endorsed".
- A module count other than fourteen. modules.html numbers fourteen modules (01 Utility to 14 Jarvis) and the site says
  "fourteen modules" everywhere (L8-KW-07, fixed 2026-12-04). If a module is added or retired, change every mention at once.

The name has not been trademark-checked (launch plan L8-L-18). Check it before registering marks or filing.
