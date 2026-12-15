# Content for cloudidentifier.com (content/home_<lang>.py → HOME, content/pages_<lang>.py → PAGES)

App: **Cloud Identifier** — iOS (App Store id6737172770, iOS 17.5+) and Android (Google Play com.cloudidentifier).
Facts you may use (listing + real screenshots only): take or upload a photo of the sky; the app answers in a chat view
("New Cloud Identifier" screen, question "What type of cloud is this? What weather does it indicate? What are its
characteristics?") with Type, Weather, Altitude and Description; you can ask follow-up questions in the chat ("Enter
message…"); save and track cloud photos in a personal gallery / history; ad-free; AI-powered; Premium subscription
(weekly, with a 3-day trial on iOS) unlocks all premium features. Real examples in screenshots: Altocumulus at sunset,
Cumulus, Altocumulus, Stratocumulus.
DO NOT claim: ratings, download counts, accuracy %, number of cloud types recognized, prices, offline use, weather
alerts/forecast service, radar. Cloud knowledge (WMO classification, altitudes, weather meaning) is general meteorology —
be accurate, use approximate ranges, and say clouds are hints, not forecasts. Safety: thunderstorms/shelf clouds → seek
shelter, follow official warnings.

## home_<lang>.py — HOME dict with EXACTLY these keys
name, locale, badge (en English en_US en-us; de Deutsch de_DE de-de; es Español es_ES es-es; fr Français fr_FR fr-fr;
tr Türkçe tr_TR tr-tr; pt Português pt_BR pt-br; it Italiano it_IT it-it; ja 日本語 ja_JP ja-jp),
hubs {k1, k2, k3, t1, t2} (paths below), title (<=65), desc (140-160), nav {k1 "Cloud types", k2 "Special clouds",
k3 "Guides", t1 "Cloud finder", get "Get the app"}, eyebrow, h1, sub, compat (e.g. "Free on iPhone & Android · Premium
subscription" + for non-English " · app in English" localized), qr ("Scan to get the app"),
ex_h2, ex_lead, ex = [(1, "Altocumulus"), (2, "Cumulus"), (3, "Altocumulus"), (4, "Stratocumulus")] (cloud names stay
Latin), k1_h2, k1_lead, k2_h2, k2_lead, k3_h2, tools_h2, t1_h2, t1_p, t1_btn, t2_h2, t2_p, t2_btn,
how_h2, steps (3 tuples (title, text)), features_h2, features (6 tuples), shots_alt (4 strings for the 4 screenshots above),
faq_h2, faq (6-8 tuples), cta_h2, cta_p, footer_app, footer_k1, footer_more, footer_legal, privacy, terms, copyright
("Cloud Identifier"), sticky ("Identify a cloud"), home, related, updated, inline_cta, back, example ("Real result in
Cloud Identifier"), facts ("At a glance"), credit ("Photo"),
hub {k1, k2, k3 → (title, desc, h1, intro)},
t1 (cloud type finder quiz) {title, desc, h1, intro, btn ("Find my cloud"), result ("Your cloud is probably"),
  read ("Read the guide"), retake ("Start again"), qs = list of 5 tuples (qkey, question, [(answer, k1_key) x4]) about
  height/how high, shape (heaps, sheets, streaks, patches/ripples), thickness/sun visibility, precipitation, sky coverage;
  every k1 key used at least once; body (300-450 words), faq (3)},
t2 (cloud base calculator) {title, desc, h1, intro, temp ("Air temperature"), dew ("Dew point"), unit ("Unit"),
  btn ("Calculate"), result ("Estimated cloud base"), agl ("above ground level"), note (one sentence: rule of thumb for
  cumulus bases, ~125 m per °C / ~400 ft per °F of spread), body (350-450 words: the spread rule, why it works, limits),
  faq (3)},
disclaimer (cloud IDs are educational, not weather forecasts; follow official warnings), not_found (title, text).

## pages_<lang>.py
dict(key="cumulus", kind="k1", lang="en", path="/cloud-types/cumulus/",
     title, desc, h1, intro (2 sentences),
     facts=[("Abbreviation", "Cu"), ("Altitude", "..."), ("Looks like", "..."), ("Precipitation", "..."), ("Weather", "...")],
           # 4-6 rows for k1/k2; [] for k3
     body="""HTML 450-650 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> and
             <div class="table-scroll"><table>…</table></div>. How to recognize it, look-alikes, species/varieties where
             relevant, what weather it suggests, when/where to see it, photo tips. Mention the app 1-2 times naturally.""",
     faq=[3-4 tuples], related=[3 valid keys])

Keys (all 28, this order):
k1 cloud types: cirrus, cirrocumulus, cirrostratus, altocumulus, altostratus, nimbostratus, stratocumulus, stratus,
                cumulus, cumulonimbus
k2 special clouds: mammatus, lenticular, shelf-cloud, contrails, fog, noctilucent, kelvin-helmholtz, virga, pileus, asperitas
k3 guides: how-to-identify-clouds, cloud-types-chart, clouds-and-weather-forecast, rain-clouds, storm-clouds,
           cloud-altitude-levels, cloud-photography-tips, cloud-classification-history

Paths: EN hubs /cloud-types/ /special-clouds/ /guides/ tools /cloud-type-finder/ /cloud-base-calculator/
 DE /de/wolkenarten/ /de/besondere-wolken/ /de/ratgeber/ /de/wolken-bestimmen/ /de/wolkenbasis-rechner/
 ES /es/tipos-de-nubes/ /es/nubes-especiales/ /es/guias/ /es/identificar-nubes/ /es/calculadora-base-nubes/
 FR /fr/types-de-nuages/ /fr/nuages-rares/ /fr/guides/ /fr/identifier-nuages/ /fr/calcul-base-nuages/
 TR /tr/bulut-turleri/ /tr/ozel-bulutlar/ /tr/rehber/ /tr/bulut-bulucu/ /tr/bulut-tabani-hesaplama/
 PT /pt/tipos-de-nuvens/ /pt/nuvens-especiais/ /pt/guias/ /pt/identificar-nuvens/ /pt/calculadora-base-nuvens/
 IT /it/tipi-di-nuvole/ /it/nuvole-speciali/ /it/guide/ /it/riconoscere-nuvole/ /it/calcolo-base-nuvole/
 JA /ja/cloud-types/ /ja/special-clouds/ /ja/guides/ /ja/cloud-finder/ /ja/cloud-base-calculator/
 pages: <hub><slug>/ with a local ASCII slug (Latin cloud names may stay as slug, e.g. /de/wolkenarten/cumulus/).
Lengths: title <= 65 (ja <= 35), desc 140-160 (ja 60-110).
Verify: python3 -c "import sys;sys.path.insert(0,'/Users/asilarslan/cloudidentifier');from content.home_XX import HOME;from content.pages_XX import PAGES;print(len(PAGES))"
