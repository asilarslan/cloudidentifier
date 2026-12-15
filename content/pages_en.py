# English page content for cloudidentifier.com. General meteorology (WMO International Cloud Atlas level) with
# approximate ranges; app claims limited to the store listings and real screenshots.

PAGES = []

# ---------------------------------------------------------------- k1: the 10 cloud types
PAGES += [
dict(key="cirrus", kind="k1", lang="en", path="/cloud-types/cirrus/",
     title="Cirrus Clouds: Mares' Tails, Meaning and Weather",
     desc="Cirrus clouds are thin, wispy ice clouds high in the sky. Learn how to identify cirrus and mares' tails, what they say about the weather and look-alikes.",
     h1="Cirrus clouds",
     intro="Cirrus are the thin, white, hair-like streaks you see very high in the sky, often on a fine day. They are made entirely of ice crystals and can be the first sign that the weather is about to change.",
     facts=[("Abbreviation", "Ci"), ("Altitude", "High: roughly 5–13 km (16,500–43,000 ft) in mid-latitudes"),
            ("Made of", "Ice crystals"), ("Looks like", "White filaments, streaks, hooks or feathery tufts"),
            ("Precipitation", "None reaching the ground"), ("Weather", "Fair now; spreading cirrus can precede a front in 12–24 hours")],
     body="""<h2>How to recognize cirrus</h2>
<p>Cirrus (from the Latin for "curl of hair") is the highest of the common cloud types. It forms where the air is far below freezing, so it is made of ice crystals rather than water droplets. That gives cirrus its typical look: <b>fine, silky, fibrous strands</b> with soft edges, usually bright white, with no shading underneath. In the evening, cirrus is often the first cloud to light up yellow and red and the last to fade, because it is high enough to catch the sun after it has set for you.</p>
<ul>
<li>Detached white filaments, narrow bands or patches</li>
<li>A hair-like or silky sheen</li>
<li>Elements so thin that the sun shines through without being dimmed</li>
<li>Streaks that stay almost still while lower clouds drift past</li>
</ul>
<h2>Species and varieties</h2>
<p>The International Cloud Atlas describes several species. <b>Cirrus uncinus</b> has hooked or comma-shaped ends; these are the classic "mares' tails", where ice crystals fall out of a small head and are swept sideways by changing winds. <b>Cirrus fibratus</b> is made of nearly straight or gently curved filaments without hooks. <b>Cirrus spissatus</b> is dense enough to look grey against the sun, and often comes from the anvil of a thunderstorm. <b>Cirrus castellanus</b> and <b>floccus</b> show small turrets or tufts. Varieties such as <b>radiatus</b> describe bands that seem to converge on the horizon.</p>
<h2>Cirrus and the weather</h2>
<p>A few scattered cirrus in an otherwise blue sky usually mean fair weather. The pattern to watch is <b>change over time</b>. If cirrus increases, thickens and is followed by a milky veil of cirrostratus and then grey altostratus, a warm front is probably approaching, and rain or snow may follow within about 12 to 24 hours. The old sailors' saying "mares' tails and mackerel scales make tall ships take in their sails" refers to this sequence. It is a hint, not a guarantee: many cirrus skies pass without any rain at all.</p>
<p>Dense cirrus drifting away from distant thunderstorms tells you there is deep convection somewhere upwind, even if your own sky stays clear.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Contrails</b> are straight, start behind an aircraft and may spread into cirrus-like sheets. Old spreading contrails can be hard to tell apart from natural cirrus.</li>
<li><b>Cirrostratus</b> is a continuous veil rather than separate streaks; look for a halo around the sun.</li>
<li><b>Cirrocumulus</b> shows tiny grains or ripples, not fibers.</li>
<li><b>Altostratus</b> is greyer and lower, and dims the sun instead of letting it shine clearly.</li>
</ul>
<h2>When and where to see it</h2>
<p>Cirrus appears in every season and climate, from the tropics to polar regions, where it can form lower down because the air is colder. It is common ahead of weather systems and downwind of thunderstorms.</p>
<h2>Photo tips</h2>
<p>Cirrus is faint, so expose for the sky, not the ground, and use a polarizing filter or the edge of a blue sky to boost contrast. Sunrise and sunset give the most color. If you are not sure whether you are looking at cirrus, cirrostratus or an old contrail, take a picture with Cloud Identifier and it will name the type and explain the weather it usually brings.</p>""",
     faq=[("What do cirrus clouds mean for the weather?", "Scattered cirrus usually means fair weather for now. Cirrus that increases and thickens into a veil can signal an approaching warm front and rain or snow within about a day."),
          ("How high are cirrus clouds?", "Typically about 5 to 13 km (16,500 to 43,000 ft) in mid-latitudes, higher in the tropics and lower near the poles."),
          ("Why are cirrus clouds wispy?", "They are made of ice crystals that fall slowly and are stretched out by winds that change speed and direction with height, which creates streaks and hooks."),
          ("Are mares' tails the same as cirrus?", "Yes. Mares' tails is the common name for cirrus uncinus, the species with hooked or comma-shaped ends.")],
     related=["cirrostratus", "contrails", "clouds-and-weather-forecast"]),

dict(key="cirrocumulus", kind="k1", lang="en", path="/cloud-types/cirrocumulus/",
     title="Cirrocumulus Clouds: Mackerel Sky Meaning and Identification",
     desc="Cirrocumulus clouds form a mackerel sky of tiny white ripples high up. How to identify them, tell them from altocumulus, and what they mean for weather.",
     h1="Cirrocumulus clouds",
     intro="Cirrocumulus is a high, thin layer of tiny white cloudlets arranged in ripples or grains, the classic mackerel sky. It is one of the less common cloud types and rarely lasts long.",
     facts=[("Abbreviation", "Cc"), ("Altitude", "High: roughly 5–12 km (16,500–40,000 ft)"),
            ("Made of", "Mostly ice crystals, sometimes supercooled droplets"),
            ("Looks like", "Tiny white grains or ripples with no shading"),
            ("Precipitation", "None"), ("Weather", "Fair; may signal increasing moisture aloft")],
     body="""<h2>How to recognize cirrocumulus</h2>
<p>Cirrocumulus combines "cirrus" (high, icy) and "cumulus" (heap). It appears as a thin sheet or patch made of <b>very small cloudlets</b>: grains, ripples or tiny rounded tufts, often arranged in regular rows. The key features are size and shading. Each element is tiny, and cirrocumulus has <b>no grey shading</b> on its underside; it is uniformly white or pale.</p>
<ol class="checks">
<li><b>Size test:</b> hold your arm out. Each cloudlet should be narrower than your little finger. If the elements are about one to three fingers wide, you are probably looking at altocumulus.</li>
<li><b>Shading:</b> cirrocumulus is white all over. Altocumulus usually has darker shaded parts.</li>
<li><b>Texture:</b> it often looks like fish scales, sand ripples or a fine honeycomb.</li>
</ol>
<h2>Species and varieties</h2>
<p>Common species include <b>stratiformis</b> (an extended sheet), <b>lenticularis</b> (smooth lens shapes, usually near mountains), <b>castellanus</b> (small turrets) and <b>floccus</b> (small ragged tufts). The <b>undulatus</b> variety shows parallel waves, and <b>lacunosus</b> is a net of small round holes. Iridescence, pastel colors near the sun, is sometimes visible because the cloudlets can contain small, uniform droplets.</p>
<h2>Why it is short-lived</h2>
<p>Cirrocumulus often forms when a thin layer of high, moist air becomes slightly unstable and overturns in tiny cells. Any supercooled water droplets tend to freeze quickly, and the cloud then turns into cirrus or cirrostratus. That is why you may only see a mackerel sky for a short time before it blurs into a veil or streaks.</p>
<h2>Cirrocumulus and the weather</h2>
<p>On its own, cirrocumulus does not produce rain. It shows that there is moisture and some instability high up. When it appears together with spreading cirrus and cirrostratus, it can belong to the high cloud shield ahead of a warm front, so the weather may turn unsettled within a day. In the saying "mackerel sky, not 24 hours dry" the "mackerel sky" can mean cirrocumulus or altocumulus; treat it as a hint and check the forecast.</p>
<h2>Look-alikes</h2>
<div class="table-scroll"><table>
<tr><th>Cloud</th><th>Element size</th><th>Shading</th><th>Height</th></tr>
<tr><td>Cirrocumulus</td><td>Smaller than a little finger</td><td>None</td><td>High</td></tr>
<tr><td>Altocumulus</td><td>About 1–3 fingers</td><td>Usually some grey</td><td>Middle</td></tr>
<tr><td>Stratocumulus</td><td>Larger than a fist</td><td>Grey, often dark</td><td>Low</td></tr>
</table></div>
<p>Cirrus has fibrous strands rather than grains, and cirrostratus is a smooth veil without visible elements.</p>
<h2>When and where to see it</h2>
<p>Cirrocumulus occurs worldwide and in every season, but it is less common than cirrus or altocumulus and usually covers only part of the sky. Look for it on the edges of high cloud sheets, often mixed with cirrus or cirrostratus, and check again after a few minutes, since the pattern changes quickly.</p>
<h2>Photo tips</h2>
<p>Use a zoom or crop to show the fine pattern, and include a little sun-lit edge or a lower cloud for scale. Low sun at dawn and dusk brings out the texture. If you are unsure whether you have a cirrocumulus or altocumulus sky, a photo in Cloud Identifier gives you the type, typical altitude and what it suggests.</p>""",
     faq=[("What is a mackerel sky?", "A sky full of small, regularly arranged cloudlets that look like fish scales. It is usually cirrocumulus or altocumulus."),
          ("Does cirrocumulus mean rain is coming?", "Not by itself. It can be part of the cloud sequence ahead of a warm front, so it is worth watching whether high cloud keeps thickening."),
          ("How do I tell cirrocumulus from altocumulus?", "Cirrocumulus elements are tiny (narrower than a finger at arm's length) and have no shading. Altocumulus elements are bigger and usually partly grey.")],
     related=["altocumulus", "cirrus", "how-to-identify-clouds"]),

dict(key="cirrostratus", kind="k1", lang="en", path="/cloud-types/cirrostratus/",
     title="Cirrostratus Clouds: Halo Around the Sun and What It Means",
     desc="Cirrostratus is a thin, milky veil of ice cloud that makes halos around the sun and moon. How to identify it and why it often comes before rain or snow.",
     h1="Cirrostratus clouds",
     intro="Cirrostratus is a transparent, whitish veil of ice cloud that can cover the whole sky. Its best-known sign is a ring of light around the sun or moon, the 22° halo.",
     facts=[("Abbreviation", "Cs"), ("Altitude", "High: roughly 5–12 km (16,500–40,000 ft)"),
            ("Made of", "Ice crystals"), ("Looks like", "Thin, milky white veil, smooth or slightly fibrous"),
            ("Precipitation", "None"), ("Weather", "Often 12–24 hours ahead of a warm front")],
     body="""<h2>How to recognize cirrostratus</h2>
<p>Cirrostratus is so thin that it is easy to miss. The sky simply looks paler and milkier than a clear blue sky, and the sun still casts shadows. Look for these signs:</p>
<ul>
<li>A <b>whitish veil</b> over part or all of the sky, without clear individual elements</li>
<li>The sun or moon is clearly visible, its outline sharp</li>
<li>A <b>halo</b>: a ring of light about 22° from the sun or moon (roughly the span of an outstretched hand)</li>
<li>Sometimes fine fibers or streaks within the veil</li>
</ul>
<p>Halos form when sunlight is refracted through hexagonal ice crystals. Seeing one is a strong clue that the cloud is cirrostratus. You may also see sun dogs (bright spots on either side of the sun) and arcs, which come from the same crystals.</p>
<h2>Species</h2>
<p><b>Cirrostratus fibratus</b> shows a fibrous veil with fine striations. <b>Cirrostratus nebulosus</b> is a smooth, featureless veil, sometimes so faint that only a halo gives it away. The <b>duplicatus</b> and <b>undulatus</b> varieties describe layered or wavy sheets.</p>
<h2>Cirrostratus and the weather</h2>
<p>Cirrostratus is the classic middle stage of the cloud sequence ahead of a warm front. First come scattered cirrus, then a spreading cirrostratus veil, then grey altostratus that dims the sun, and finally low, thick nimbostratus with steady rain or snow. The folk rule "ring around the sun or moon, rain or snow coming soon" reflects this: a halo often appears roughly 12 to 24 hours before precipitation in that pattern. Many halos are not followed by rain, though, especially if the veil does not thicken. Watch the trend and check an official forecast.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Altostratus</b> is greyer and thicker; the sun looks like it is behind frosted glass, has no sharp outline, and there is no halo.</li>
<li><b>Cirrus</b> is made of separate strands with blue sky between them.</li>
<li><b>Haze or smoke</b> can also whiten the sky, but it does not produce a halo and often looks brownish or yellowish near the horizon.</li>
</ul>
<h2>How to check for a halo</h2>
<p>Stand in the shade of a building so the sun is hidden, then look around it. A faint ring at about the distance of an outstretched hand, reddish on the inside, confirms ice cloud. At night, a halo around a bright moon works the same way.</p>
<h2>When and where to see it</h2>
<p>Cirrostratus occurs worldwide in every season. In mid-latitudes it is most often seen ahead of frontal systems moving in from the west. It can also spread from the anvils of large thunderstorms.</p>
<h2>Photo tips</h2>
<p>To photograph a halo, block the sun with a building, tree or your hand and use a wide-angle lens; a 22° halo is larger than most people expect. Avoid looking straight at the sun. A photo of the veil in Cloud Identifier will tell you whether it is cirrostratus or the thicker altostratus, and you can ask follow-up questions about the halo in the chat.</p>""",
     faq=[("What does a halo around the sun mean?", "It means thin ice cloud, usually cirrostratus, is present. It often appears ahead of a warm front, so rain or snow may follow within a day, but not always."),
          ("How can I tell cirrostratus from altostratus?", "Through cirrostratus the sun is sharp and casts shadows, often with a halo. Through altostratus the sun is dimmed and blurred, with no halo."),
          ("Does cirrostratus produce rain?", "No. It is too thin and high. Any rain comes later from lower, thicker clouds if a front arrives.")],
     related=["cirrus", "altostratus", "clouds-and-weather-forecast"]),

dict(key="altocumulus", kind="k1", lang="en", path="/cloud-types/altocumulus/",
     title="Altocumulus Clouds: How to Identify Them and What They Mean",
     desc="Altocumulus clouds are mid-level patches of rounded white and grey cloudlets. Learn to identify altocumulus, its species and what it says about the weather.",
     h1="Altocumulus clouds",
     intro="Altocumulus is a mid-level cloud made of rounded patches, rolls or ripples, white with grey shading. It is one of the most common and most photogenic clouds, especially at sunrise and sunset.",
     facts=[("Abbreviation", "Ac"), ("Altitude", "Middle: roughly 2–7 km (6,500–23,000 ft)"),
            ("Made of", "Mostly water droplets, often supercooled"),
            ("Looks like", "Rounded cloudlets, rolls or waves in patches or sheets"),
            ("Precipitation", "Rarely; sometimes virga"), ("Weather", "Usually fair; castellanus can signal later thunderstorms")],
     body="""<h2>How to recognize altocumulus</h2>
<p>Altocumulus ("high heap", although it is a middle cloud) forms layers or patches made of many distinct elements: rounded masses, rolls, flakes or waves. They are usually white with some <b>grey shading</b>, and often lined up in rows or bands.</p>
<ol class="checks">
<li><b>Size:</b> at arm's length, most elements are about one to three fingers wide. Smaller means cirrocumulus, bigger means stratocumulus.</li>
<li><b>Shading:</b> part of each cloudlet is grey, unlike pure white cirrocumulus.</li>
<li><b>Gaps:</b> blue sky or higher cloud often shows between the elements.</li>
<li><b>Color at dusk:</b> altocumulus lights up orange and pink spectacularly at sunrise and sunset.</li>
</ol>
<h2>Species and varieties</h2>
<ul>
<li><b>Altocumulus stratiformis:</b> a broad sheet of cloudlets, the most common form.</li>
<li><b>Altocumulus lenticularis:</b> smooth lens or almond shapes, formed by waves in the air over mountains. See lenticular clouds.</li>
<li><b>Altocumulus castellanus:</b> small turrets rising from a common base. On a warm, humid morning it shows unstable air at mid-levels and can be an early sign of afternoon thunderstorms.</li>
<li><b>Altocumulus floccus:</b> ragged tufts, often with virga trailing below.</li>
<li>Varieties include <b>undulatus</b> (waves), <b>radiatus</b> (rows), <b>lacunosus</b> (holes) and <b>translucidus</b>/<b>opacus</b> (thin or thick).</li>
</ul>
<p>A <b>corona</b>, colored rings close around the sun or moon, and <b>iridescence</b> are common in thin altocumulus because its droplets are small and similar in size.</p>
<h2>Altocumulus and the weather</h2>
<p>Most altocumulus skies come with settled or changeable but dry weather. A few patterns are worth noticing. Altocumulus that thickens and merges into a grey layer may be part of an approaching front. Castellanus or floccus on a warm summer morning suggests the atmosphere is unstable and thunderstorms may develop later in the day. Lenticular altocumulus means strong winds aloft over hills or mountains. As always, these are hints, not a forecast.</p>
<h2>Look-alikes</h2>
<div class="table-scroll"><table>
<tr><th>Cloud</th><th>Height</th><th>Element size at arm's length</th></tr>
<tr><td>Cirrocumulus</td><td>High</td><td>Smaller than a little finger, no shading</td></tr>
<tr><td>Altocumulus</td><td>Middle</td><td>About 1–3 fingers, some shading</td></tr>
<tr><td>Stratocumulus</td><td>Low</td><td>Fist-sized or larger, grey</td></tr>
</table></div>
<p>The examples on this site include a real Altocumulus result photographed at sunset, with the app's description of the type, weather and altitude.</p>
<h2>When and where to see it</h2>
<p>Altocumulus is common in all seasons and climates. In mid-latitudes it often appears in the changeable weather between fronts, on summer mornings before thunderstorms, and downwind of mountains as lenticular clouds. It can occur together with almost any other cloud type, so look for the layer of rounded patches at middle height, above any low cumulus or stratocumulus and below wispy cirrus. Because it is made of small droplets, it often produces the brightest colors of any cloud at sunrise and sunset.</p>
<h2>Photo tips</h2>
<p>The best altocumulus photos are taken in the 20 minutes around sunrise and sunset, when the underside is lit. Use a wide angle to show the pattern across the sky, and include a horizon for scale. Cloud Identifier can tell altocumulus from its look-alikes in a single photo.</p>""",
     faq=[("What weather do altocumulus clouds bring?", "Usually fair or changeable weather. Thickening altocumulus may come before a front, and turreted castellanus on a warm morning can mean thunderstorms later."),
          ("How high are altocumulus clouds?", "Roughly 2 to 7 km (6,500 to 23,000 ft), depending on latitude and season."),
          ("What is the difference between altocumulus and cirrocumulus?", "Altocumulus is lower, its cloudlets are larger (one to three fingers at arm's length) and partly grey. Cirrocumulus is higher, with tiny white grains.")],
     related=["cirrocumulus", "stratocumulus", "lenticular"]),

dict(key="altostratus", kind="k1", lang="en", path="/cloud-types/altostratus/",
     title="Altostratus Clouds: Grey Sky, Watery Sun and Coming Rain",
     desc="Altostratus is a grey mid-level sheet that makes the sun look like it is behind frosted glass. How to identify it and why it often comes before steady rain.",
     h1="Altostratus clouds",
     intro="Altostratus is a grey or bluish sheet of cloud covering much or all of the sky, through which the sun appears as if behind frosted glass. It is usually a sign that a weather system is arriving.",
     facts=[("Abbreviation", "As"), ("Altitude", "Middle: base roughly 2–7 km (6,500–23,000 ft), often several km thick"),
            ("Made of", "Water droplets and ice crystals"), ("Looks like", "Uniform grey or bluish sheet; watery sun"),
            ("Precipitation", "Light rain or snow possible, often virga"), ("Weather", "Frequently precedes steady rain or snow")],
     body="""<h2>How to recognize altostratus</h2>
<p>Altostratus is one of the least dramatic clouds, but one of the most useful for reading the weather. It is a <b>featureless grey or bluish-grey layer</b> that can stretch to the horizon. Its key test is the sun:</p>
<ul>
<li>The sun or moon is visible only as a <b>dim, blurry disc</b>, "as if through ground glass".</li>
<li>Objects on the ground cast <b>no clear shadows</b>.</li>
<li>There is <b>no halo</b>; halos need the thinner ice veil of cirrostratus.</li>
<li>Thicker parts can hide the sun completely.</li>
</ul>
<h2>Varieties</h2>
<p>Altostratus has no species, only varieties: <b>translucidus</b> (thin enough to show the sun), <b>opacus</b> (thick enough to hide it), <b>duplicatus</b> (more than one layer), <b>undulatus</b> (wavy) and <b>radiatus</b> (bands). It often has features like <b>virga</b> (precipitation that evaporates before reaching the ground) or <b>mamma</b> on its underside.</p>
<h2>How it forms</h2>
<p>Altostratus forms when a large mass of air is lifted slowly over a wide area, typically along a warm front where warm, moist air glides up over colder air. Because the lifting is gentle and widespread, the cloud forms a sheet rather than heaps. It often develops from thickening cirrostratus, and it can thicken and lower further into nimbostratus.</p>
<h2>Altostratus and the weather</h2>
<p>Of all mid-level clouds, altostratus is the one most closely linked to coming precipitation. In the classic warm-front sequence, the sky goes from cirrus to cirrostratus (halo), then to altostratus (watery sun), and then to nimbostratus with steady rain or snow, sometimes within a few hours. Light rain or snow can fall from altostratus itself. If you notice the sun fading behind a thickening grey veil and the cloud base getting lower, it is a good time to check the forecast. Altostratus can also form from the spreading anvil of a thunderstorm or linger behind a front without producing much.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Cirrostratus:</b> thinner and whiter, the sun is sharp, shadows are visible, often a halo.</li>
<li><b>Nimbostratus:</b> darker, lower, with a ragged base and continuous precipitation; the sun is completely hidden.</li>
<li><b>Stratus:</b> lower and often hides hilltops; produces drizzle rather than rain. On a low stratus day, the cloud seems close; altostratus looks distant and uniform.</li>
</ul>
<h2>When and where to see it</h2>
<p>Altostratus is most common in mid-latitudes in autumn, winter and spring, when frontal systems pass most often. It can cover thousands of square kilometers, so if the whole sky turns uniformly grey over a few hours, altostratus is a likely candidate.</p>
<h2>Photo tips</h2>
<p>Altostratus is hard to make interesting on its own. Include the watery sun (with care; do not stare at it) and something on the ground to show the dim light. A time-lapse of a sky turning from cirrostratus to altostratus is a great way to document an approaching front. A photo in Cloud Identifier tells you whether you are under altostratus or nimbostratus and what to expect next.</p>""",
     faq=[("Does altostratus mean rain?", "Often, yes. It frequently comes a few hours before steady rain or snow from an approaching front, and light precipitation can fall from it directly."),
          ("Why does the sun look blurry through altostratus?", "The cloud is thick enough to scatter most of the light, so the sun appears as a dim disc without a sharp edge, as if through frosted glass."),
          ("What is the difference between altostratus and nimbostratus?", "Nimbostratus is lower, darker and thicker, hides the sun completely and brings continuous precipitation. Altostratus still lets the sun show faintly.")],
     related=["cirrostratus", "nimbostratus", "rain-clouds"]),
]

PAGES += [
dict(key="nimbostratus", kind="k1", lang="en", path="/cloud-types/nimbostratus/",
     title="Nimbostratus Clouds: The Grey Rain Cloud Explained",
     desc="Nimbostratus is the thick, dark grey cloud behind long spells of steady rain or snow. How to identify it, how it differs from cumulonimbus, how long it lasts.",
     h1="Nimbostratus clouds",
     intro="Nimbostratus is the thick, dark grey layer that brings hours of steady rain or snow. When it is overhead, the whole sky looks dull and the sun is completely hidden.",
     facts=[("Abbreviation", "Ns"), ("Altitude", "Base usually low (below about 2 km), top often 3–6 km or more"),
            ("Made of", "Water droplets, raindrops, snowflakes and ice crystals"),
            ("Looks like", "Dark grey, featureless layer with a ragged, diffuse base"),
            ("Precipitation", "Continuous rain or snow"), ("Weather", "Long periods of steady precipitation")],
     body="""<h2>How to recognize nimbostratus</h2>
<p>Nimbostratus ("rain layer") is the textbook rainy-day cloud. It covers the entire sky with a <b>dark grey, uniform</b> layer that is thick enough to hide the sun completely. Its base is diffuse, often blurred by falling rain or snow, and ragged fragments of low cloud (called pannus or scud) frequently drift beneath it.</p>
<ol class="checks">
<li><b>No sun at all:</b> you cannot tell where the sun is.</li>
<li><b>Continuous precipitation:</b> rain or snow that falls steadily, not in short bursts.</li>
<li><b>No structure:</b> no towers, rolls or patches, just an even grey.</li>
<li><b>Dim light:</b> the day feels gloomy, even at midday.</li>
</ol>
<h2>How it forms</h2>
<p>Nimbostratus forms where a deep layer of moist air is lifted slowly over a large area, typically along a warm front or in the core of a mid-latitude low-pressure system. It usually develops from altostratus that thickens and lowers. Although it is classed as a low or middle cloud depending on the convention, it is vertically thick: it can extend several kilometers upward, which is why it can produce so much precipitation.</p>
<h2>Nimbostratus and the weather</h2>
<p>Under nimbostratus you can expect <b>steady, moderate rain or snow</b> that may last for several hours, sometimes most of a day. It is usually not accompanied by lightning, thunder or hail. When the front passes, the rain tends to stop, the sky may break up and the wind often shifts. In winter, nimbostratus is responsible for many long snowfalls, and when there is a warm layer aloft it can also bring freezing rain, so follow official warnings.</p>
<h2>Nimbostratus vs cumulonimbus</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nimbostratus</th><th>Cumulonimbus</th></tr>
<tr><td>Shape</td><td>Flat, featureless layer</td><td>Huge tower, often with an anvil</td></tr>
<tr><td>Precipitation</td><td>Steady, moderate, long-lasting</td><td>Heavy showers, short bursts</td></tr>
<tr><td>Thunder and hail</td><td>Not typical</td><td>Common</td></tr>
<tr><td>Duration</td><td>Hours</td><td>Usually under an hour at one place</td></tr>
</table></div>
<p>Thunderstorms can occasionally be embedded in a nimbostratus layer, hidden from view. If you hear thunder under a grey sky, treat it as a thunderstorm and seek shelter.</p>
<h2>Other look-alikes</h2>
<ul>
<li><b>Altostratus</b> is thinner and higher; the sun shows faintly through it.</li>
<li><b>Stratus</b> is also grey and low but thinner, often lighter grey, and gives drizzle rather than rain.</li>
<li><b>Stratocumulus</b> has visible lumps and gaps.</li>
</ul>
<h2>When and where to see it</h2>
<p>Nimbostratus is most common in mid-latitudes and higher latitudes, especially in the cooler half of the year when frontal systems are frequent. It covers huge areas at once, often hundreds of kilometers, which is why a rainy day can be grey everywhere you travel.</p>
<h2>Photo tips</h2>
<p>Nimbostratus is about mood, not shape. Look for rain streaks against a darker background, scud clouds drifting low, or reflections on wet streets. Protect your phone from rain. If you are unsure whether the grey sky is nimbostratus or altostratus, Cloud Identifier can tell you from a photo and explain what to expect.</p>""",
     faq=[("What weather do nimbostratus clouds bring?", "Continuous, steady rain or snow, often lasting several hours, usually without thunder or hail."),
          ("Is nimbostratus a low or a middle cloud?", "Its base is usually low, but it is a thick cloud that extends through the middle levels. Different references list it as low or middle; the WMO treats it as a middle-level genus with a base that often reaches low levels."),
          ("Can nimbostratus produce thunderstorms?", "Not by itself, but thunderstorms can be hidden inside a nimbostratus layer. If you hear thunder, seek shelter.")],
     related=["altostratus", "rain-clouds", "stratus"]),

dict(key="stratocumulus", kind="k1", lang="en", path="/cloud-types/stratocumulus/",
     title="Stratocumulus Clouds: Identification and Weather Meaning",
     desc="Stratocumulus is the most common cloud on Earth: low grey or white lumps and rolls with gaps. How to identify it, tell it from altocumulus and what it means.",
     h1="Stratocumulus clouds",
     intro="Stratocumulus is a low layer of grey and white lumps, rolls or patches, often with blue sky between them. It is the most widespread cloud type on Earth, especially over the oceans.",
     facts=[("Abbreviation", "Sc"), ("Altitude", "Low: base roughly 0.5–2 km (1,500–6,500 ft)"),
            ("Made of", "Water droplets"), ("Looks like", "Grey-white lumps, rolls or patches in a layer"),
            ("Precipitation", "Usually none; sometimes light drizzle, rain or snow"), ("Weather", "Mostly dry, often dull; common in settled conditions")],
     body="""<h2>How to recognize stratocumulus</h2>
<p>Stratocumulus ("layered heap") sits between flat stratus and puffy cumulus. It forms a layer or patches made of <b>large, rounded masses or rolls</b>, white to dark grey, that are usually joined together or separated by narrow gaps.</p>
<ul>
<li><b>Large elements:</b> at arm's length, each lump is bigger than three fingers, often fist-sized or more.</li>
<li><b>Grey shading:</b> parts of the cloud are darker grey, especially in the middle of each lump.</li>
<li><b>Flat-topped layer:</b> unlike cumulus, the elements do not tower; the cloud tops are all at about the same height.</li>
<li><b>Gaps:</b> blue sky or sunbeams may break through between the rolls.</li>
</ul>
<h2>Species and varieties</h2>
<p><b>Stratocumulus stratiformis</b> is a widespread sheet. <b>Lenticularis</b> forms smooth lens shapes in wavy air near hills. <b>Castellanus</b> shows small turrets and can grow into cumulus. <b>Volutus</b> is a long, low, horizontal roll cloud. Varieties include <b>opacus</b> (thick, hides the sun), <b>translucidus</b> (thin), <b>perlucidus</b> (with gaps), <b>undulatus</b> and <b>radiatus</b>. The examples on this site include a real Stratocumulus result from the app.</p>
<h2>How it forms</h2>
<p>Stratocumulus often forms when a layer of moist air sits under a temperature inversion, a layer where temperature rises with height and stops air from rising further. Gentle mixing below the inversion creates the lumpy pattern. It also forms when cumulus clouds spread out in the evening, or when stratus lifts and breaks up during the day. Huge sheets of stratocumulus cover parts of the subtropical oceans, where they reflect sunlight and help cool the planet.</p>
<h2>Stratocumulus and the weather</h2>
<p>Stratocumulus usually means <b>dry but grey</b> weather. Under high pressure in autumn and winter it can persist for days, a situation sometimes called "anticyclonic gloom". It may produce light drizzle, light rain or snow flurries if it is thick. On a summer day, stratocumulus that breaks into separate cumulus suggests the air is warming and mixing. On its own it is not a storm cloud.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Altocumulus</b> looks similar but higher and with smaller elements (about one to three fingers).</li>
<li><b>Cumulus</b> clouds are separate, with domed, growing tops and flat bases.</li>
<li><b>Stratus</b> is a uniform grey layer without lumps.</li>
<li><b>Nimbostratus</b> is darker, featureless and brings continuous rain.</li>
</ul>
<h2>When and where to see it</h2>
<p>Stratocumulus can be seen almost everywhere and in every season. It is especially common over oceans and coasts, in winter under high pressure, and in the evening when daytime cumulus spreads out and flattens.</p>
<h2>Photo tips</h2>
<p>Stratocumulus looks best when the sun breaks through and creates crepuscular rays, the beams of light that spread through gaps in the cloud. Low sun brings out the relief of the rolls. Not sure if it is stratocumulus or altocumulus? Take a photo in Cloud Identifier and ask in the chat what the difference is.</p>""",
     faq=[("Do stratocumulus clouds bring rain?", "Usually not. Thick stratocumulus can produce light drizzle, light rain or snow flurries, but not heavy precipitation."),
          ("Why is stratocumulus so common?", "It forms easily under temperature inversions, which are widespread over the oceans and under high pressure, so it covers large areas of the globe."),
          ("How do I tell stratocumulus from altocumulus?", "Stratocumulus is lower, and its lumps look larger: more than three fingers wide at arm's length. Altocumulus elements are smaller.")],
     related=["altocumulus", "stratus", "cumulus"]),

dict(key="stratus", kind="k1", lang="en", path="/cloud-types/stratus/",
     title="Stratus Clouds: Low Grey Layer, Drizzle and Fog Explained",
     desc="Stratus is a low, uniform grey cloud layer that can hide hilltops and bring drizzle. How to identify stratus clouds, how they relate to fog and what they mean.",
     h1="Stratus clouds",
     intro="Stratus is a flat, grey, featureless layer of cloud close to the ground, the cloud that hides hilltops and tall buildings on a dull morning. Fog is simply stratus that touches the ground.",
     facts=[("Abbreviation", "St"), ("Altitude", "Low: base from near the surface to about 0.5 km (1,500 ft)"),
            ("Made of", "Water droplets"), ("Looks like", "Uniform grey layer, sometimes ragged fragments"),
            ("Precipitation", "Drizzle, light snow grains"), ("Weather", "Dull, damp; often clears as the day warms")],
     body="""<h2>How to recognize stratus</h2>
<p>Stratus ("layer") is the lowest of the main cloud types. It forms a <b>uniform grey sheet</b> with a fairly even base, very close to the ground. Look for:</p>
<ol class="checks">
<li><b>Low base:</b> tall buildings, towers or hilltops disappear into the cloud.</li>
<li><b>No structure:</b> no lumps, rolls or gaps, just a flat grey layer.</li>
<li><b>Sun outline:</b> when stratus is thin, the sun's outline can be clearly seen through it, but without a halo.</li>
<li><b>Drizzle:</b> fine, tiny droplets rather than raindrops.</li>
</ol>
<h2>Species and varieties</h2>
<p><b>Stratus nebulosus</b> is the smooth, featureless layer. <b>Stratus fractus</b> is made of ragged shreds; when these drift under rain clouds they are often called scud. Varieties are <b>opacus</b>, <b>translucidus</b> and <b>undulatus</b>.</p>
<h2>How it forms</h2>
<p>Stratus forms when the air near the surface is cooled to its dew point without much vertical motion. Common causes include:</p>
<ul>
<li><b>Fog lifting:</b> on a calm morning, fog warms from below and rises into a stratus layer.</li>
<li><b>Advection:</b> moist air flowing over a cold sea or cold land, as along many coastlines.</li>
<li><b>Upslope flow:</b> moist air pushed gently up a slope.</li>
<li><b>Rain cooling:</b> stratus fractus forming in moist air under nimbostratus.</li>
</ul>
<h2>Stratus and the weather</h2>
<p>Stratus means <b>grey, damp and often cool</b> weather, but not heavy rain. Drizzle, light snow grains or nothing at all are typical. Morning stratus often burns off by late morning or early afternoon as the sun heats the ground, breaking first into stratocumulus or cumulus. Coastal stratus can persist all day, especially in late spring and early summer. Low stratus is important for aviation, because it can reduce visibility and cloud ceilings to very low levels.</p>
<h2>Stratus vs fog</h2>
<p>Fog and stratus are the same kind of cloud. The only difference is where the base is: if the cloud touches the ground and visibility drops below 1 km, it is fog; if the base is above the ground, it is stratus. Driving up a hill into low cloud, you go from stratus overhead to fog around you.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Nimbostratus</b> is darker, thicker and brings continuous rain or snow.</li>
<li><b>Altostratus</b> is higher, looks more distant and makes the sun appear blurry.</li>
<li><b>Stratocumulus</b> has visible lumps and gaps.</li>
</ul>
<h2>When and where to see it</h2>
<p>Stratus is common along coasts with cool seas, in valleys after foggy nights and in hilly regions with moist air. It is often seen in autumn and winter mornings and in the "marine layer" of coastal areas in late spring and early summer.</p>
<h2>Photo tips</h2>
<p>Stratus is most striking when it wraps around hills, bridges or skyscrapers. From a hilltop above the layer, you may get a "sea of clouds". On flat grey days, focus on silhouettes and soft light. A photo in Cloud Identifier separates stratus from altostratus and nimbostratus and tells you what to expect.</p>""",
     faq=[("Does stratus mean rain?", "Stratus gives drizzle at most, not real rain. Steady rain comes from the thicker nimbostratus."),
          ("Is fog a stratus cloud?", "Yes. Fog is a stratus-type cloud whose base is at the ground. When fog lifts, it often becomes a low stratus layer."),
          ("When does stratus clear?", "Morning stratus inland often burns off by late morning or early afternoon as the ground warms. Coastal stratus can last all day.")],
     related=["fog", "nimbostratus", "stratocumulus"]),

dict(key="cumulus", kind="k1", lang="en", path="/cloud-types/cumulus/",
     title="Cumulus Clouds: Fair-Weather Puffy Clouds Explained",
     desc="Cumulus clouds are the puffy white clouds with flat bases. Learn how cumulus form, their species from humilis to congestus, and when they turn into storms.",
     h1="Cumulus clouds",
     intro="Cumulus are the classic puffy white clouds with flat grey bases and rounded, cauliflower-like tops. Small ones mean fair weather; tall, growing ones can turn into showers and thunderstorms.",
     facts=[("Abbreviation", "Cu"), ("Altitude", "Base low, roughly 0.5–2 km (1,500–6,500 ft); tops from 1 to over 6 km"),
            ("Made of", "Water droplets (ice in the tops of tall ones)"),
            ("Looks like", "Separate white heaps with flat bases and domed tops"),
            ("Precipitation", "None from small cumulus; showers from congestus"), ("Weather", "Fair; tall growth can mean showers later")],
     body="""<h2>How to recognize cumulus</h2>
<p>Cumulus ("heap") is the cloud children draw. It is a <b>detached, dense cloud with sharp outlines</b>, growing upward in mounds, domes or towers. Where the sun hits it, it is brilliant white; its <b>base is fairly flat and darker</b>. On a typical day, all the bases are at roughly the same height, as if they sit on an invisible shelf.</p>
<h2>How cumulus forms</h2>
<p>When the sun heats the ground, bubbles of warm air (thermals) rise. As they rise they cool, and at a certain height the water vapor condenses into droplets, which marks the flat base. This height, the lifting condensation level, can be estimated from the temperature and dew point; try the cloud base calculator. Cumulus usually appears in the late morning, grows through the afternoon and dissolves in the evening when heating stops.</p>
<h2>Species: from fair weather to showers</h2>
<div class="table-scroll"><table>
<tr><th>Species</th><th>Looks like</th><th>Weather</th></tr>
<tr><td>Cumulus humilis</td><td>Small, flattened, wider than tall</td><td>Fair weather</td></tr>
<tr><td>Cumulus mediocris</td><td>Moderate height, about as tall as wide</td><td>Usually fair</td></tr>
<tr><td>Cumulus congestus</td><td>Tall, cauliflower-like towers</td><td>Showers possible; may become cumulonimbus</td></tr>
<tr><td>Cumulus fractus</td><td>Ragged, torn fragments</td><td>Forming or dissolving cloud, or scud under rain</td></tr>
</table></div>
<p>Varieties include <b>radiatus</b> (lined up in rows called cloud streets). Features include <b>pileus</b> (a smooth cap above a fast-growing top) and <b>arcus</b> (a shelf at the base when cumulus becomes a storm).</p>
<h2>Cumulus and the weather</h2>
<p>Small, scattered cumulus humilis on a sunny day are a sign of fair weather: the air is mixing, but a stable layer above stops the clouds from growing. The key is to watch <b>vertical growth</b>. If by midday the clouds are taller than they are wide, with hard, crisp, cauliflower tops (congestus), showers may develop. If the tops start to look fibrous and spread out into an anvil, the cloud has become a cumulonimbus, and thunder, lightning, heavy rain or hail are possible. When you hear thunder, go indoors.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Stratocumulus</b> forms a layer of joined lumps with flat tops, not separate domes.</li>
<li><b>Altocumulus</b> is higher, with much smaller elements.</li>
<li><b>Cumulonimbus</b> is a cumulus that has grown into a full thunderstorm, with a fibrous or anvil-shaped top.</li>
</ul>
<h2>When and where to see it</h2>
<p>Cumulus is most common over land on warm, sunny days in spring and summer, and over warm seas at any time. Over coasts, cumulus often forms inland during the day while the beach stays clear, thanks to the sea breeze.</p>
<h2>Photo tips</h2>
<p>Shoot cumulus with the sun behind you for bright white tops against deep blue, or use a polarizer. A time-lapse shows how they build and dissolve. The examples on this site include a real Cumulus result from Cloud Identifier; take your own photo and ask the chat whether the clouds look likely to grow.</p>""",
     faq=[("What do cumulus clouds mean?", "Small, flat cumulus mean fair weather. Tall, growing cumulus (congestus) can bring showers and may turn into thunderstorms later in the day."),
          ("Why do cumulus clouds have flat bottoms?", "Rising air reaches its condensation level at about the same height across the area, so cloud forms from there upward and the bases line up."),
          ("How high are cumulus clouds?", "Their bases are usually about 0.5 to 2 km above the ground; small ones are a few hundred meters thick, while congestus can reach 6 km or more."),
          ("Do cumulus clouds produce rain?", "Small fair-weather cumulus do not. Cumulus congestus can produce showers, and cumulus that grows into cumulonimbus brings heavy rain and thunder.")],
     related=["cumulonimbus", "stratocumulus", "pileus"]),

dict(key="cumulonimbus", kind="k1", lang="en", path="/cloud-types/cumulonimbus/",
     title="Cumulonimbus Clouds: Thunderstorm Cloud, Anvil and Safety",
     desc="Cumulonimbus is the thunderstorm cloud: a towering cloud with an anvil top that brings lightning, heavy rain, hail and gusts. How to identify it and stay safe.",
     h1="Cumulonimbus clouds",
     intro="Cumulonimbus is the king of clouds: a towering mass that can stretch from near the ground to the top of the troposphere. It is the only cloud that produces lightning and thunder, and it can bring heavy rain, hail and damaging winds.",
     facts=[("Abbreviation", "Cb"), ("Altitude", "Base low (often 0.5–2 km); tops commonly 10–15 km or higher"),
            ("Made of", "Water droplets below, ice crystals in the upper part"),
            ("Looks like", "Huge tower, often with a flat, spreading anvil top"),
            ("Precipitation", "Heavy showers, hail, sometimes snow or graupel"), ("Weather", "Thunderstorms; seek shelter")],
     body="""<h2>How to recognize cumulonimbus</h2>
<p>Cumulonimbus ("heap rain cloud") is a cumulus that has grown so tall that its top freezes into ice. From a distance it looks like a <b>mountain of cloud</b>, with a dark, often ragged base and an upper part that becomes fibrous and spreads out. When the top hits the stable layer at the tropopause, it flattens into the famous <b>anvil</b>.</p>
<ol class="checks">
<li><b>Size:</b> far taller than other clouds, often filling a large part of the sky.</li>
<li><b>Top:</b> smooth, fibrous or anvil-shaped, not crisp like a growing cumulus.</li>
<li><b>Base:</b> dark and often with rain shafts, a shelf cloud or a lowered area.</li>
<li><b>Thunder or lightning:</b> if you hear thunder, a cumulonimbus is nearby.</li>
</ol>
<h2>Species and features</h2>
<p><b>Cumulonimbus calvus</b> has a top that is just starting to lose its crisp cauliflower shape. <b>Cumulonimbus capillatus</b> has a clearly fibrous, icy top, often with an anvil (<b>incus</b>). Many features are linked to cumulonimbus: <b>mamma</b> (pouches under the anvil), <b>arcus</b> (shelf cloud), <b>pileus</b> (cap), <b>praecipitatio</b> (rain shafts), <b>virga</b>, <b>murus</b> (wall cloud) and <b>tuba</b> (funnel cloud).</p>
<h2>Cumulonimbus and the weather</h2>
<p>A cumulonimbus can produce, often in a short time:</p>
<ul>
<li>Lightning and thunder</li>
<li>Very heavy rain and flash flooding</li>
<li>Hail, sometimes large</li>
<li>Sudden strong gusts (outflow and downbursts), often arriving before the rain</li>
<li>In some regions and conditions, tornadoes</li>
</ul>
<p>A single-cell storm may last under an hour at one place, while organized multicell storms, squall lines and supercells can last much longer and cover large areas. The weather usually turns cooler and gusty as the storm arrives.</p>
<h2>Safety</h2>
<p>If you see a cumulonimbus approaching or hear thunder, <b>go indoors or into a hard-topped vehicle</b>. Lightning can strike several kilometers ahead of the rain. Stay away from open fields, hilltops, water and isolated trees, and wait until some time after the last thunder before going back out. Always follow your national weather service and official warnings; a cloud photo is never a substitute.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Cumulus congestus</b> has hard, crisp, cauliflower tops. Once the top turns smooth or fibrous, it is cumulonimbus.</li>
<li><b>Nimbostratus</b> also rains, but as a flat layer with steady precipitation and usually no thunder.</li>
</ul>
<h2>When and where to see it</h2>
<p>Cumulonimbus is most common on hot, humid afternoons in summer over land, in the tropics year-round, and along cold fronts at any season. The best views are from a distance of 30 to 100 km, where you can see the whole tower and anvil.</p>
<h2>Photo tips</h2>
<p>Photograph storms from a safe distance, ideally with the storm moving away from you. A wide angle captures the anvil; a time-lapse shows the explosive growth. Never put yourself in danger for a picture. Afterward, Cloud Identifier can confirm whether your photo shows cumulonimbus or a tall cumulus, and you can ask about the features you captured.</p>""",
     faq=[("What weather does a cumulonimbus cloud bring?", "Thunderstorms: lightning, heavy rain, gusty winds and sometimes hail. Severe storms can produce damaging winds, large hail, flash floods or tornadoes."),
          ("Why do cumulonimbus clouds have an anvil?", "The rising air reaches a stable layer near the tropopause and can no longer rise, so it spreads out sideways, forming a flat, icy anvil."),
          ("How tall can cumulonimbus clouds get?", "Commonly 10 to 15 km, and up to about 18 km or more in strong tropical storms."),
          ("How far away can lightning strike from a storm?", "Lightning can strike well over 10 km from the parent storm. If you can hear thunder, you are close enough to be struck, so seek shelter.")],
     related=["storm-clouds", "shelf-cloud", "mammatus"]),
]

# ---------------------------------------------------------------- k2: special clouds
PAGES += [
dict(key="mammatus", kind="k2", lang="en", path="/special-clouds/mammatus/",
     title="Mammatus Clouds: Meaning, Formation and Are They Dangerous?",
     desc="Mammatus clouds are pouch-like bulges hanging under a cloud, often a storm anvil. What mammatus clouds mean, how they form and whether they signal danger.",
     h1="Mammatus clouds",
     intro="Mammatus are rounded pouches that hang from the underside of a cloud, like an upside-down egg carton. They look ominous and often appear near thunderstorms, but they are not dangerous themselves.",
     facts=[("Official name", "Mamma (a supplementary feature)"), ("Found on", "Mostly cumulonimbus anvils; also altocumulus, altostratus, cirrus, stratocumulus"),
            ("Looks like", "Smooth, rounded pouches hanging below a cloud base"),
            ("Lasts", "Usually 10–30 minutes per pouch field"), ("Weather", "Often near or after thunderstorms")],
     body="""<h2>What mammatus clouds are</h2>
<p>Mammatus (officially <b>mamma</b>, from the Latin for "udder" or "breast") is not a cloud type in its own right. It is a <b>supplementary feature</b> in the WMO classification: a pattern that appears on the underside of another cloud. The pouches can be smooth or lumpy, a few hundred meters to over a kilometer across, and can cover a large part of the sky.</p>
<h2>How to recognize them</h2>
<ul>
<li>Rounded, sagging bulges hanging <b>downward</b> from a cloud base</li>
<li>Often under the spreading <b>anvil</b> of a cumulonimbus, ahead of or behind the storm core</li>
<li>Most dramatic when lit from the side by a low sun, glowing orange or pink</li>
</ul>
<h2>How mammatus form</h2>
<p>Most clouds form in rising air. Mammatus form where cloudy air <b>sinks</b>. Under a thunderstorm anvil, air loaded with ice crystals and droplets is cooled as the particles evaporate and sublimate into the drier air below. This chilled, heavy air sinks in pockets, carrying cloud downward and creating the pouches. Scientists still debate the exact mix of processes, including evaporative cooling, sinking of heavier air and wave motions, but sinking, cooling air is at the heart of it.</p>
<h2>What do mammatus clouds mean?</h2>
<p>Mammatus are not storms themselves and do not produce tornadoes, hail or lightning. However, because they usually form on the anvils of strong thunderstorms, they tell you that <b>a large storm is or was nearby</b>. They can appear before the storm arrives, as the anvil spreads ahead of it, or after it has passed. If mammatus appear and you also see darkening skies to the west, hear thunder or notice gusty wind, treat it as a thunderstorm and seek shelter. If the storm has clearly moved away, they are simply a spectacular sight.</p>
<p>Mammatus can also hang from altostratus, altocumulus, stratocumulus or cirrus, and occasionally from volcanic ash clouds. In these cases they are usually shallower and have no storm connection.</p>
<h2>Are mammatus clouds dangerous?</h2>
<p>The pouches themselves are harmless. For aircraft, the region around them can be turbulent, which is one reason pilots avoid thunderstorm anvils. For people on the ground, the risk comes from the parent storm. Follow official warnings.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Asperitas</b> has wavy, chaotic undulations on the cloud base, not separate hanging pouches.</li>
<li><b>Cumulus fractus or scud</b> are ragged fragments drifting below a cloud, not smooth bulges attached to it.</li>
</ul>
<h2>Photo tips</h2>
<p>The best mammatus photos come near sunset, when low sun shines under the anvil and lights the pouches from the side. Use a wide-angle lens and include the landscape for scale. Take a photo in Cloud Identifier to check what cloud the mammatus is hanging from and ask in the chat what it says about the storm.</p>""",
     faq=[("What do mammatus clouds mean?", "They usually mean a strong thunderstorm is or was nearby, because they most often form under cumulonimbus anvils. They are not a storm themselves."),
          ("Are mammatus clouds a sign of a tornado?", "No. They can appear near severe storms that produce tornadoes, but they do not cause or predict tornadoes."),
          ("How long do mammatus clouds last?", "Individual pouches change within minutes; a field of mammatus typically lasts 10 to 30 minutes.")],
     related=["cumulonimbus", "storm-clouds", "asperitas"]),

dict(key="lenticular", kind="k2", lang="en", path="/special-clouds/lenticular/",
     title="Lenticular Clouds: What They Mean and How They Form",
     desc="Lenticular clouds are smooth, lens- or UFO-shaped clouds near mountains. What lenticular clouds mean, how mountain waves form them and why they stay still.",
     h1="Lenticular clouds",
     intro="Lenticular clouds are smooth, lens- or saucer-shaped clouds that sit almost motionless, often near mountains. They are sometimes mistaken for UFOs, and they reveal invisible waves in the wind.",
     facts=[("Official name", "Species lenticularis (Altocumulus, Cirrocumulus, Stratocumulus)"), ("Altitude", "Mostly middle level; also low or high"),
            ("Looks like", "Smooth lens, almond or saucer shapes, sometimes stacked"),
            ("Forms in", "Mountain waves downwind of hills and ranges"), ("Weather", "Strong winds aloft; turbulence; sometimes moisture increasing")],
     body="""<h2>What lenticular clouds are</h2>
<p>In the WMO classification, lenticular is a <b>species</b> called lenticularis. It occurs mostly as <b>altocumulus lenticularis</b> (the classic mid-level "flying saucer"), and also as stratocumulus or cirrocumulus lenticularis. Their name comes from the Latin <i>lenticula</i>, lentil, because of their lens shape.</p>
<h2>How to recognize them</h2>
<ul>
<li>Very <b>smooth outlines</b>, often with sharp edges</li>
<li>Lens, almond, cigar or saucer shapes, sometimes <b>stacked</b> like a pile of plates</li>
<li>They <b>stay in place</b> while the wind blows through them</li>
<li>Often in rows downwind of a mountain range, or capping a peak</li>
<li>Iridescent colors at the edges are common</li>
</ul>
<h2>How lenticular clouds form</h2>
<p>When strong, steady wind blows over a mountain or hill, the air is pushed up and then sinks on the other side, setting up a series of waves downwind, like ripples behind a rock in a stream. These are called <b>mountain waves</b> or lee waves. Where moist air rises in a wave crest, it cools and condenses into cloud; where it sinks again, the cloud evaporates. The air keeps moving, but the wave pattern stays fixed to the terrain, so the cloud appears to stand still. Several moist layers at different heights give a stack of lenses.</p>
<p>A cloud sitting directly on a summit is called a <b>cap cloud</b>; the clouds in the wave pattern downwind are wave clouds. Under strong waves, a turbulent <b>rotor</b> cloud may form lower down.</p>
<h2>What do lenticular clouds mean?</h2>
<p>Lenticular clouds tell you that <b>strong winds</b> are blowing across the high ground at their level, and that the air is stable with a moist layer. For people on the ground in the valley they are usually harmless, but they can mean:</p>
<ul>
<li><b>Turbulence</b> for aircraft, especially under the waves in the rotor zone. Glider pilots use the same waves to climb.</li>
<li><b>Windy conditions</b> on summits and ridges, important for hikers and climbers.</li>
<li>In some mountain areas, increasing moisture ahead of a weather system. Lenticular clouds thickening and lowering can mean worsening weather later, but this varies by region.</li>
</ul>
<h2>Where to see them</h2>
<p>Lenticular clouds are common near large mountains and ranges: the Rockies and Sierra Nevada, the Andes, the Alps, the Southern Alps of New Zealand, volcanoes such as Mount Fuji and Mount Rainier, and also downwind of smaller hills when the wind is strong. They can appear at any time of year.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Ordinary altocumulus</b> is made of many small cloudlets and drifts with the wind.</li>
<li><b>Pileus</b> is a smooth cap on top of a growing cumulus, not tied to a mountain.</li>
<li><b>Contrails</b> are long, straight lines.</li>
</ul>
<h2>Photo tips</h2>
<p>Low-angle light at sunrise and sunset brings out the smooth surfaces and color. Include the mountain to show how the cloud is tied to the terrain. A time-lapse shows the cloud standing still while other clouds race past. Cloud Identifier can confirm a lenticular cloud and tell you which genus it belongs to.</p>""",
     faq=[("What do lenticular clouds mean?", "They show strong winds blowing over hills or mountains in a stable, moist layer. They often mean turbulence aloft and windy conditions on high ground."),
          ("Why do lenticular clouds not move?", "The air flows through them, but the mountain wave that creates them is fixed to the terrain, so cloud keeps forming on the upwind side and evaporating on the downwind side."),
          ("Are lenticular clouds dangerous?", "Not on the ground, but they indicate turbulence for aircraft and strong winds for climbers and hikers on ridges and summits.")],
     related=["altocumulus", "pileus", "kelvin-helmholtz"]),

dict(key="shelf-cloud", kind="k2", lang="en", path="/special-clouds/shelf-cloud/",
     title="Shelf Cloud: What It Means and What to Do When You See One",
     desc="A shelf cloud is a low, wedge-shaped cloud on the leading edge of a thunderstorm. What a shelf cloud means, how it differs from a wall cloud, and safety tips.",
     h1="Shelf cloud",
     intro="A shelf cloud is a long, low, wedge-shaped cloud along the front edge of a thunderstorm or squall line. It marks the gust front, and strong winds and heavy rain usually follow within minutes.",
     facts=[("Official name", "Arcus (a supplementary feature)"), ("Found on", "Cumulonimbus, sometimes large cumulus"),
            ("Altitude", "Low, attached to the storm base"), ("Looks like", "Dark, layered, wedge- or shelf-shaped band"),
            ("Weather", "Sudden gusts, temperature drop, heavy rain, lightning")],
     body="""<h2>What a shelf cloud is</h2>
<p>In the WMO classification, a shelf cloud is a type of <b>arcus</b>, a supplementary feature of cumulonimbus (and occasionally cumulus). It forms along the <b>gust front</b>, the boundary where cold air rushing out of a thunderstorm pushes under warm, moist air ahead of it. The warm air is lifted and condenses into a long, low shelf that seems to sweep toward you.</p>
<h2>How to recognize it</h2>
<ol class="checks">
<li><b>Position:</b> on the leading edge of the storm, ahead of the heavy rain.</li>
<li><b>Shape:</b> a wedge or shelf, smooth or layered on top, often ragged and turbulent underneath.</li>
<li><b>Length:</b> it can stretch across the whole horizon along a squall line.</li>
<li><b>Color:</b> dark grey to blue-black, sometimes with a lighter, layered upper surface.</li>
</ol>
<h2>What it means</h2>
<p>A shelf cloud means the cold outflow of a thunderstorm is about to reach you. As it passes overhead, expect <b>a sudden gust of wind</b>, sometimes strong enough to cause damage, a noticeable <b>temperature drop</b>, and then <b>heavy rain</b>, often with lightning and sometimes hail. Severe thunderstorm warnings are often issued for squall lines with dramatic shelf clouds, because their winds can be damaging.</p>
<h2>Safety</h2>
<p>If you see a shelf cloud approaching, <b>go indoors now</b>, or into a hard-topped vehicle. Secure loose objects and get away from trees and water. Do not wait for the rain to start: the strongest gusts often come right at the gust front, and lightning can strike before the rain. Follow your national weather service and official warnings.</p>
<h2>Shelf cloud vs wall cloud</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Shelf cloud</th><th>Wall cloud</th></tr>
<tr><td>Location</td><td>Leading edge of the storm</td><td>Under the main updraft, usually toward the rear of the rain area</td></tr>
<tr><td>Air motion</td><td>Outflow: air flowing out of the storm</td><td>Inflow: air flowing into the storm</td></tr>
<tr><td>Shape</td><td>Long, wedge-shaped, sloping</td><td>Isolated, lowered block below the base</td></tr>
<tr><td>Rotation</td><td>Usually no persistent rotation</td><td>May rotate; can precede tornadoes</td></tr>
</table></div>
<p>A rotating wall cloud is a sign of a possibly tornadic supercell; a shelf cloud generally is not, but both belong to dangerous storms.</p>
<h2>When and where to see it</h2>
<p>Shelf clouds are most common in warm-season thunderstorms and squall lines, often along cold fronts, but they can occur wherever thunderstorms produce strong outflow. Flat landscapes and coasts give the clearest views.</p>
<h2>Other look-alikes</h2>
<ul>
<li><b>Roll cloud</b> (volutus) is a separate tube of cloud detached from the storm base, which appears to roll horizontally.</li>
<li><b>Low stratocumulus</b> can look dark, but it is not attached to a storm and is not accompanied by thunder.</li>
</ul>
<h2>Photo tips</h2>
<p>Shelf clouds are among the most photographed storm features, but they move fast. Photograph from shelter or a safe position with an escape route, use a wide angle and leave before the gust front arrives. Afterward, a photo in Cloud Identifier helps you confirm what you saw and learn more in the chat.</p>""",
     faq=[("What does a shelf cloud mean?", "It means a thunderstorm's gust front is approaching: sudden strong winds, a temperature drop and heavy rain usually follow within minutes."),
          ("Is a shelf cloud a tornado?", "No. Shelf clouds mark outflow, not rotation. They can still come with damaging straight-line winds, so take shelter."),
          ("What is the difference between a shelf cloud and a wall cloud?", "A shelf cloud is a long wedge on the leading edge of a storm; a wall cloud is a lowered, sometimes rotating block under the storm's updraft.")],
     related=["cumulonimbus", "storm-clouds", "mammatus"]),

dict(key="contrails", kind="k2", lang="en", path="/special-clouds/contrails/",
     title="Contrails: Why Planes Leave Trails and What They Mean",
     desc="Contrails are line-shaped clouds formed by aircraft exhaust in cold, humid air. Why some vanish and some spread, and what contrails tell you about the weather.",
     h1="Contrails",
     intro="Contrails, short for condensation trails, are line-shaped clouds that form behind aircraft. Whether they vanish in seconds or spread across the sky tells you how humid the air is high up.",
     facts=[("Official name", "Cirrus homogenitus (aircraft-induced cloud)"), ("Altitude", "Cruising level, typically about 8–12 km (26,000–40,000 ft)"),
            ("Made of", "Ice crystals"), ("Looks like", "Straight white lines, sometimes spreading into sheets"),
            ("Weather", "Persistent, spreading contrails mean humid air aloft")],
     body="""<h2>What contrails are</h2>
<p>Aircraft engines burn fuel and release hot, humid exhaust containing water vapor and tiny particles. At cruising altitude the air is extremely cold, often below about −40 °C, so the water vapor quickly condenses and freezes on the particles, forming a trail of ice crystals. The 2017 edition of the WMO International Cloud Atlas classifies them as <b>homogenitus</b> clouds, clouds created by human activity; a persistent contrail is cirrus homogenitus.</p>
<h2>Why some contrails vanish and others stay</h2>
<ul>
<li><b>Short-lived contrails</b> disappear within seconds or a minute. The air around them is dry, so the ice crystals quickly sublimate.</li>
<li><b>Persistent contrails</b> last for many minutes or hours. The air is near saturation with respect to ice, so the crystals survive.</li>
<li><b>Spreading contrails</b> widen into cirrus-like sheets. The upper air is humid enough for ice to grow, and wind shear stretches them. When they evolve into cirrus that no longer looks like a trail, the Cloud Atlas calls them cirrus homomutatus.</li>
</ul>
<h2>What contrails say about the weather</h2>
<p>Contrails are a useful look at the humidity high up. If planes leave long-lasting, spreading contrails, the upper atmosphere is moist, which can happen when a frontal system is approaching. If contrails vanish quickly, the upper air is dry, which often goes with settled weather. This is only a hint: the timing and whether rain arrives depend on much more than one observation.</p>
<h2>How to recognize contrails</h2>
<ol class="checks">
<li><b>Straight lines,</b> often crossing each other in a grid near busy flight routes.</li>
<li><b>An aircraft</b> at the leading end, or a trail that started from nowhere and stops abruptly.</li>
<li><b>Gaps</b> just behind the engines, where the exhaust has not yet cooled enough to condense.</li>
<li><b>Later stages</b> may show small lumps or "loops" along the trail as it breaks up.</li>
</ol>
<h2>Distrails and other effects</h2>
<p>Sometimes a plane flying through a thin cloud layer leaves a <b>clear channel</b> instead, called a dissipation trail or distrail. Aircraft climbing or descending through supercooled cloud can also punch holes in it, which can create a fallstreak hole or "hole-punch cloud".</p>
<h2>Contrails and climate</h2>
<p>Persistent contrails and contrail cirrus trap some outgoing heat, especially at night, and researchers study them as part of aviation's climate impact. Some airlines and air traffic projects are testing routing that avoids the humid layers where persistent contrails form.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Natural cirrus</b> forms streaks and hooks, not perfectly straight lines, and does not follow flight paths.</li>
<li><b>Cirrostratus</b> is a uniform veil; old spreading contrails can blend into it.</li>
</ul>
<h2>Photo tips</h2>
<p>Contrails lit by the setting sun turn gold and pink while the ground is already dark. A long lens can catch the aircraft itself. Not sure if a streak is a contrail or natural cirrus? Ask Cloud Identifier with a photo.</p>""",
     faq=[("Why do some planes leave trails and others don't?", "It depends on the air the plane is flying through. In very cold, humid air, the exhaust forms lasting ice clouds; in dry air, any trail evaporates within seconds."),
          ("Do contrails mean rain is coming?", "Long-lasting, spreading contrails show that the upper air is humid, which can happen ahead of a front. It is a weak hint, not a forecast."),
          ("Are contrails clouds?", "Yes. They are ice clouds formed by aircraft. The WMO classifies them as homogenitus, clouds caused by human activity.")],
     related=["cirrus", "cirrostratus", "clouds-and-weather-forecast"]),

dict(key="fog", kind="k2", lang="en", path="/special-clouds/fog/",
     title="Fog: Types of Fog, How It Forms and When It Clears",
     desc="Fog is a cloud at ground level. Learn the types of fog: radiation, advection, upslope and steam fog, how each forms, when fog usually clears and driving safety.",
     h1="Fog",
     intro="Fog is a cloud that touches the ground: tiny water droplets suspended in the air that reduce visibility below 1 km. It forms when air near the surface cools to its dew point or gets enough extra moisture.",
     facts=[("Official definition", "Visibility below 1 km due to suspended droplets"), ("Cloud type", "Stratus at ground level"),
            ("Mist", "Same, but visibility 1 km or more"), ("Common times", "Clear, calm nights and early mornings; cold seas"),
            ("Weather", "Calm, humid; often clears by late morning")],
     body="""<h2>What fog is</h2>
<p>Fog is made of the same tiny droplets as a stratus cloud. The difference is simply that its base is at the ground. Meteorologists call it <b>fog</b> when visibility is below 1 km, and <b>mist</b> when the air is hazy with droplets but visibility is 1 km or more. Fog forms when air is cooled to its dew point, or when moisture is added until it saturates.</p>
<h2>Types of fog</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>How it forms</th><th>Typical place and time</th></tr>
<tr><td>Radiation fog</td><td>The ground loses heat on a clear, calm night and cools the air above it</td><td>Valleys and low ground, autumn and winter mornings</td></tr>
<tr><td>Advection fog</td><td>Warm, moist air flows over a cold surface</td><td>Coasts with cold currents, cold seas, snow-covered ground</td></tr>
<tr><td>Upslope fog</td><td>Moist air is pushed up a slope and cools as it rises</td><td>Foothills and mountain slopes</td></tr>
<tr><td>Steam (evaporation) fog</td><td>Cold air passes over much warmer water</td><td>Lakes and rivers on cold mornings, "sea smoke"</td></tr>
<tr><td>Frontal fog</td><td>Rain falls into cold air and saturates it</td><td>Ahead of warm fronts</td></tr>
<tr><td>Freezing fog</td><td>Fog droplets below 0 °C freeze on contact</td><td>Winter; forms rime on trees and surfaces</td></tr>
</table></div>
<h2>When does fog clear?</h2>
<p>Radiation fog usually <b>clears during the morning</b> as the sun warms the ground: the fog thins from the edges, lifts into a low stratus layer and then breaks into stratocumulus or cumulus. In winter, with a weak sun and a strong inversion, fog can persist all day. Advection fog depends on the wind and the sea temperature, so coastal fog can stay for days or roll in and out with the sea breeze.</p>
<h2>What fog says about the weather</h2>
<p>Radiation fog forms under clear skies and light winds, which usually means high pressure; once it clears, the day is often fine. The old saying "a summer fog for fair" reflects this. Fog that comes with rain or drizzle, on the other hand, is more likely tied to a front. These are hints, not forecasts.</p>
<h2>Safety</h2>
<p>Fog is a real hazard on roads, at sea and in the air. When driving in fog, slow down, use low-beam headlights and fog lights where allowed, increase your following distance and avoid sudden braking. Freezing fog can make roads icy. Check official fog warnings and traffic reports.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Haze</b> is caused by dry particles such as dust or pollution; the air is not humid and the sky looks brownish or bluish.</li>
<li><b>Low stratus</b> is the same cloud with its base above the ground.</li>
<li><b>Smoke</b> smells and often has a yellowish or brown tint.</li>
</ul>
<h2>Photo tips</h2>
<p>Fog makes some of the most atmospheric photos. Shoot early, from above a valley to capture a "sea of fog", or inside it to catch sunbeams through trees. Expose a little brighter than the camera suggests to keep fog white. A photo in Cloud Identifier can tell fog from low stratus and explain how it formed.</p>""",
     faq=[("What is the difference between fog and mist?", "Both are suspended water droplets. It is fog when visibility is below 1 km and mist when visibility is 1 km or more."),
          ("Is fog a cloud?", "Yes. Fog is a stratus-type cloud whose base is on the ground."),
          ("Why does fog form at night?", "On clear, calm nights the ground loses heat and cools the air just above it. When the air cools to its dew point, droplets condense and fog forms."),
          ("When does morning fog clear?", "Usually by late morning, as the sun warms the ground. In winter, under a strong inversion, it can last all day.")],
     related=["stratus", "stratocumulus", "clouds-and-weather-forecast"]),
]

PAGES += [
dict(key="noctilucent", kind="k2", lang="en", path="/special-clouds/noctilucent/",
     title="Noctilucent Clouds: When and Where to See Night-Shining Clouds",
     desc="Noctilucent clouds are the highest clouds on Earth, glowing blue on summer nights. What they are, when and where to see them and how to photograph them.",
     h1="Noctilucent clouds",
     intro="Noctilucent, or night-shining, clouds are the highest clouds in Earth's atmosphere, about 80 km up. They glow silvery-blue in the twilight sky on summer nights, long after the sun has set.",
     facts=[("Also called", "Polar mesospheric clouds"), ("Altitude", "About 76–85 km, in the mesosphere"),
            ("Made of", "Tiny ice crystals"), ("Looks like", "Electric blue or silvery wisps, bands and waves in twilight"),
            ("Season", "Roughly late May to early August (north); late Nov to Feb (south)"), ("Latitude", "Mostly about 50–70°")],
     body="""<h2>What noctilucent clouds are</h2>
<p>All the clouds in the ten main types form in the troposphere, the lowest layer of the atmosphere, below about 12 to 18 km. Noctilucent clouds are different: they form in the <b>mesosphere</b>, around 80 km above the ground, near the edge of space. They are made of extremely small ice crystals that form on dust, possibly including debris from meteors, in the coldest part of the atmosphere, where summer temperatures can fall below about −130 °C. Seen from space, they are called polar mesospheric clouds.</p>
<h2>Why they shine at night</h2>
<p>Noctilucent clouds are too thin to see in daylight. After sunset, when the sun is roughly 6 to 16 degrees below the horizon, the lower atmosphere is in shadow but these very high clouds are still lit by the sun. They then glow against the darker twilight sky. That is why you see them in the north (northern hemisphere) or south (southern hemisphere) part of the sky, in the hours after sunset or before sunrise.</p>
<h2>How to recognize them</h2>
<ol class="checks">
<li><b>Time:</b> deep twilight, often 1 to 2 hours after sunset or before sunrise.</li>
<li><b>Direction:</b> low over the poleward horizon, where the sun is below the horizon.</li>
<li><b>Color:</b> electric blue, silver or white, sometimes with golden edges near the horizon.</li>
<li><b>Structure:</b> fine bands, herringbone patterns, ripples and whirls.</li>
<li><b>Lighting:</b> they stay bright while lower clouds look dark in silhouette.</li>
</ol>
<h2>When and where to see them</h2>
<p>In the northern hemisphere, the season runs from about late May to early August, peaking around the summer solstice. In the southern hemisphere, it runs from about late November to February. The best latitudes are roughly 50° to 70°: much of Canada, northern US states, the UK, Scandinavia, northern Europe and Russia, and the far south of South America. Displays have been reported at lower latitudes in some years. Farther toward the poles, the summer sky is too bright for them to stand out.</p>
<h2>Do they affect the weather?</h2>
<p>No. Noctilucent clouds are far above the weather and tell you nothing about rain or storms. Scientists study them because they are sensitive to temperature and water vapor in the upper atmosphere. Observations suggest they have become more frequent and brighter since they were first described in 1885, which may be linked to changes in the upper atmosphere, an area of active research.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Cirrus at sunset</b> is lit only shortly after sunset and turns grey soon after; noctilucent clouds glow much later and are bluish.</li>
<li><b>Aurora</b> glows from the gas itself, usually green or red, and moves in curtains; noctilucent clouds are reflected sunlight with a fine, fixed texture.</li>
<li><b>Rocket exhaust plumes</b> can also glow in twilight, but they are usually short-lived and often spiral-shaped.</li>
</ul>
<h2>Photo tips</h2>
<p>Use a tripod and exposures of a few seconds; a phone night mode often works well. Set focus to infinity, include a silhouetted foreground and shoot toward the poleward horizon. If you photograph a cloud display and are not sure what it is, Cloud Identifier can help you tell high twilight cirrus from other clouds and answer questions in the chat.</p>""",
     faq=[("When can I see noctilucent clouds?", "In the northern hemisphere from about late May to early August, and in the southern hemisphere from about late November to February, in deep twilight after sunset or before sunrise."),
          ("How high are noctilucent clouds?", "About 76 to 85 km, in the mesosphere, far higher than any ordinary cloud."),
          ("Why are noctilucent clouds blue?", "They are lit by sunlight that has passed through the upper atmosphere, where ozone absorbs some of the red light, and the tiny ice crystals scatter the light efficiently.")],
     related=["cirrus", "cloud-photography-tips", "cloud-altitude-levels"]),

dict(key="kelvin-helmholtz", kind="k2", lang="en", path="/special-clouds/kelvin-helmholtz/",
     title="Kelvin-Helmholtz Clouds: Wave Clouds Like Breaking Ocean Waves",
     desc="Kelvin-Helmholtz clouds look like breaking ocean waves in the sky. How wind shear creates them, how rare they are, what they mean and how to spot them.",
     h1="Kelvin-Helmholtz clouds",
     intro="Kelvin-Helmholtz clouds look like a row of breaking ocean waves curling along the top of a cloud layer. They are short-lived and show strong wind shear between two layers of air.",
     facts=[("Official name", "Fluctus (a supplementary feature)"), ("Found on", "Cirrus, altocumulus, stratocumulus, stratus, sometimes cumulus"),
            ("Looks like", "Evenly spaced curling waves or crests along a cloud edge"),
            ("Lasts", "Usually only minutes"), ("Weather", "Strong wind shear; possible turbulence aloft")],
     body="""<h2>What Kelvin-Helmholtz clouds are</h2>
<p>The WMO calls this pattern <b>fluctus</b>, a supplementary feature added in the 2017 International Cloud Atlas. It is named after Lord Kelvin and Hermann von Helmholtz, who studied the physics of the instability behind it. It can appear on several cloud types, most often cirrus, altocumulus and stratocumulus.</p>
<h2>How they form</h2>
<p>When two layers of air move at different speeds, or in different directions, one on top of the other, the boundary between them can become unstable. The faster upper layer drags the top of the lower layer, which rolls up into a series of curling waves. This is the same process that makes wind ripples on water and waves curl. If the lower layer is moist enough to contain cloud, the waves become visible as Kelvin-Helmholtz billows. The instability needs <b>strong vertical wind shear</b> and a layer that is not too strongly stable.</p>
<h2>How to recognize them</h2>
<ul>
<li>A row of <b>evenly spaced crests</b>, curling over in the same direction</li>
<li>They look like breaking waves seen side-on, or like a row of hooks</li>
<li>Usually on the top or edge of a cloud layer</li>
<li>They change and fade within minutes, so you have to be quick</li>
</ul>
<h2>What do they mean?</h2>
<p>Kelvin-Helmholtz clouds tell you that there is <b>strong wind shear</b> at that level. For aircraft, this can mean turbulence, and the same process occurs in clear air, where it causes clear-air turbulence that pilots cannot see. On the ground, the clouds themselves are harmless and are not a reliable forecast sign. They often appear on windy days, sometimes near fronts or in mountainous terrain.</p>
<h2>How rare are they?</h2>
<p>The instability is common in the atmosphere, but it is only visible when the right cloud layer is present at exactly the right level, and the waves last only a few minutes. That is why clear Kelvin-Helmholtz waves are considered uncommon and are prized by sky watchers. Less perfect versions, a few ripples along a cloud edge, are seen more often if you look for them.</p>
<h2>Where to see them</h2>
<p>Look on windy days when there is a layer of cloud near the level where the wind changes, for example near fronts, over mountains or near the top of a hazy layer. They can appear in any season and anywhere in the world.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Undulatus</b> clouds show parallel waves or ripples, but they do not curl over.</li>
<li><b>Lenticular clouds</b> are smooth lenses that stay in one place.</li>
<li><b>Asperitas</b> is a chaotic, wavy underside of a cloud layer.</li>
</ul>
<h2>Photo tips</h2>
<p>Keep your camera ready on windy days with layered cloud, and shoot a burst or a short video as soon as you see crests forming. Side lighting from a low sun gives the waves depth. A photo in Cloud Identifier can tell you which cloud the waves belong to; you can ask in the chat what fluctus means.</p>""",
     faq=[("What causes Kelvin-Helmholtz clouds?", "Strong wind shear: a faster layer of air moving over a slower one rolls the top of the lower, cloudy layer into curling waves."),
          ("Are Kelvin-Helmholtz clouds dangerous?", "Not on the ground. They indicate wind shear and possible turbulence for aircraft."),
          ("How long do Kelvin-Helmholtz waves last?", "Usually only a few minutes before they break up or smooth out.")],
     related=["lenticular", "asperitas", "altocumulus"]),

dict(key="virga", kind="k2", lang="en", path="/special-clouds/virga/",
     title="Virga: Rain That Never Reaches the Ground",
     desc="Virga is rain or snow falling from a cloud that evaporates before reaching the ground. What virga looks like, why it happens, what it means and its risks.",
     h1="Virga",
     intro="Virga are streaks of rain or snow hanging below a cloud that evaporate before they reach the ground. They look like grey or white jellyfish tentacles trailing from the cloud base.",
     facts=[("Official name", "Virga (a supplementary feature)"), ("Found on", "Altocumulus, altostratus, cirrocumulus, stratocumulus, cumulus, cumulonimbus, nimbostratus"),
            ("Looks like", "Streaks or curtains hanging from the base, fading before the ground"),
            ("Common in", "Dry climates, warm afternoons, ahead of fronts"), ("Weather", "Dry air below the cloud; possible gusty winds")],
     body="""<h2>What virga is</h2>
<p>Virga (from the Latin for "rod" or "streak") is a <b>supplementary feature</b> in the WMO classification: precipitation trails hanging from the base of a cloud that do not reach the surface. The precipitation is real, but the air below the cloud is so dry that the drops or snowflakes evaporate or sublimate on the way down. When precipitation does reach the ground, the feature is called praecipitatio instead.</p>
<h2>How to recognize it</h2>
<ol class="checks">
<li><b>Streaks</b> hanging vertically or slanting from a cloud base.</li>
<li><b>Fading ends:</b> the streaks thin out and disappear before reaching the ground.</li>
<li><b>Curved shape:</b> they often bend, because the wind changes with height and the particles fall at different speeds.</li>
<li><b>Texture:</b> rain virga looks grey and smooth; snow virga is often whiter and more fibrous.</li>
</ol>
<p>Fallstreaks hanging from cirrus or cirrocumulus are ice virga, falling from high clouds. A "fallstreak hole" is a gap in a supercooled cloud layer where ice has formed and fallen out, often triggered by an aircraft.</p>
<h2>Why virga happens</h2>
<p>Virga is common where the air between the cloud base and the ground is warm and dry: in deserts and semi-arid regions, on hot summer afternoons with high cloud bases, and ahead of warm fronts, when the first precipitation falls into air that has not yet been moistened. As the falling rain evaporates, it moistens the air below, so virga is often the first stage of rain that eventually reaches the ground.</p>
<h2>What virga means</h2>
<p>Virga means the air under the cloud is dry. It can also mean:</p>
<ul>
<li><b>Gusty winds:</b> evaporation cools the air, which can then sink quickly. Under virga from convective clouds, this can create strong downdrafts and sudden gusts, called dry microbursts, which are a known hazard for aviation.</li>
<li><b>Rain soon:</b> if virga lowers over time, rain may begin to reach the ground as the air below moistens.</li>
<li><b>Fire weather:</b> in dry regions, storms with virga can produce lightning and gusty winds with little rain, which can start and spread wildfires.</li>
</ul>
<p>If you see virga under towering clouds, watch for sudden wind changes and follow any official warnings.</p>
<h2>When and where to see it</h2>
<p>Virga is seen worldwide but is most frequent in deserts, high plateaus and dry interiors, and on hot summer afternoons with high cloud bases. In cooler climates it often appears from altocumulus and altostratus ahead of an approaching front.</p>
<h2>Look-alikes</h2>
<ul>
<li><b>Rain shafts</b> (praecipitatio) reach the ground; you often see them darkening the landscape.</li>
<li><b>Mammatus</b> are rounded pouches, not streaks.</li>
<li><b>Funnel clouds</b> are rotating, tapered cones, not soft curtains. If in doubt, seek shelter.</li>
</ul>
<h2>Photo tips</h2>
<p>Virga is most visible when lit from the side or from behind, especially at sunset, when the streaks glow orange. A telephoto lens isolates the trails against the sky. Cloud Identifier can tell you which cloud the virga is falling from.</p>""",
     faq=[("What is virga?", "Rain or snow that falls from a cloud but evaporates before reaching the ground, visible as streaks hanging below the cloud."),
          ("Does virga mean it will rain?", "Not necessarily. It shows dry air under the cloud. If the streaks get lower over time, rain may begin to reach the ground."),
          ("Is virga dangerous?", "It can be. Evaporating rain cools the air and can create sudden strong downdrafts and gusts, especially under convective clouds.")],
     related=["altocumulus", "rain-clouds", "mammatus"]),

dict(key="pileus", kind="k2", lang="en", path="/special-clouds/pileus/",
     title="Pileus Cloud: The Cap Cloud on Top of a Growing Cumulus",
     desc="A pileus is a smooth cap above a growing cumulus or cumulonimbus. How pileus clouds form, what they mean for storms and how to tell them from lenticular clouds.",
     h1="Pileus cloud",
     intro="A pileus is a small, smooth cap or hood that forms just above the top of a fast-rising cumulus or cumulonimbus. It is a sign of a powerful updraft and often lasts only a few minutes.",
     facts=[("Official name", "Pileus (an accessory cloud)"), ("Found on", "Cumulus (especially congestus) and cumulonimbus"),
            ("Looks like", "Smooth, thin cap or hood above a cloud top"), ("Lasts", "Minutes; the growing cloud often punches through it"),
            ("Weather", "Strong upward growth; showers or thunderstorms possible")],
     body="""<h2>What a pileus is</h2>
<p>Pileus (Latin for "felt cap") is an <b>accessory cloud</b> in the WMO classification: a small cloud that forms in connection with a larger "mother" cloud. It appears as a thin, smooth cap or hood above, or attached to, the top of a cumulus or cumulonimbus, and is sometimes called a scarf or cap cloud.</p>
<h2>How it forms</h2>
<p>A pileus forms when a cumulus tower grows upward very quickly. The rising cloud pushes the air above it upward too. If that overlying layer is moist and close to saturation, the lift cools it enough to condense into a thin, smooth cloud, draped over the dome below. Often the cumulus keeps rising and <b>punches through</b> the pileus, which then looks like a collar or skirt around the tower. Several pileus layers can be stacked above one another.</p>
<h2>How to recognize it</h2>
<ul>
<li>Smooth and silky, unlike the lumpy cauliflower texture of the cumulus below</li>
<li>Thin, often white or iridescent with pastel colors</li>
<li>Sits directly on top of or just above a growing cloud top</li>
<li>Changes quickly: watch it for a few minutes and it may be swallowed</li>
</ul>
<h2>What a pileus means</h2>
<p>A pileus tells you that a cumulus is growing <b>vigorously</b> and that there is moist air above it. That is a sign of an unstable atmosphere. The cloud underneath is often cumulus congestus on its way to becoming cumulonimbus, so showers, thunder and lightning may follow within the next hour or so. If you are outdoors and the clouds keep building, plan where you will shelter and move indoors if you hear thunder.</p>
<h2>Pileus vs lenticular</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Pileus</th><th>Lenticular</th></tr>
<tr><td>Cause</td><td>Updraft of a growing cumulus</td><td>Wind flowing over terrain (mountain waves)</td></tr>
<tr><td>Location</td><td>On top of a convective cloud</td><td>Over or downwind of mountains</td></tr>
<tr><td>Lifetime</td><td>Minutes</td><td>Can persist for hours</td></tr>
</table></div>
<p>A cap cloud sitting on a mountain summit is a different phenomenon, linked to the terrain, not to a growing cumulus. Similar caps also form above volcanic eruption columns and large fire plumes (pyrocumulus).</p>
<h2>When and where to see it</h2>
<p>Pileus is most common on warm, humid days in spring and summer, when cumulus grows quickly. It is also frequent in the tropics.</p>
<h2>Other related features</h2>
<p><b>Velum</b> is a broad, thin veil that a cumulus grows into, lasting longer than a pileus. <b>Pannus</b> are ragged shreds below a cloud base. Together with pileus, these are the accessory clouds of the International Cloud Atlas.</p>
<h2>Photo tips</h2>
<p>Pileus is fleeting, so when you see cumulus towers growing fast on a summer afternoon, keep watching the tops. A zoom lens and a time-lapse or burst capture the cap forming and being punched through. Iridescence is common, so shoot even when the cap is close to the sun, without looking directly at it. Cloud Identifier can confirm the cloud below and you can ask about the cap in the chat.</p>""",
     faq=[("What does a pileus cloud mean?", "It means a cumulus cloud below it is growing rapidly in an unstable atmosphere. Showers or thunderstorms may follow."),
          ("How long does a pileus cloud last?", "Usually only a few minutes, until the growing cloud punches through it or it evaporates."),
          ("Why are pileus clouds often colorful?", "They are thin and made of small, uniform droplets that diffract sunlight, producing iridescent pastel colors.")],
     related=["cumulus", "cumulonimbus", "lenticular"]),

dict(key="asperitas", kind="k2", lang="en", path="/special-clouds/asperitas/",
     title="Asperitas Clouds: The Wavy, Stormy-Looking Cloud Explained",
     desc="Asperitas clouds have a dramatic, wavy underside like a rough sea seen from below. What asperitas is, how it was added to the Cloud Atlas and what it means.",
     h1="Asperitas clouds",
     intro="Asperitas is a dramatic cloud feature with a wavy, chaotic underside that looks like a rough sea seen from below. It was officially recognized in the WMO International Cloud Atlas in 2017.",
     facts=[("Official name", "Asperitas (a supplementary feature)"), ("Found on", "Mostly stratocumulus and altocumulus"),
            ("Looks like", "Chaotic, wavy undulations on the cloud base"), ("Added to atlas", "2017 edition of the International Cloud Atlas"),
            ("Weather", "Often near convective weather; usually no severe weather itself")],
     body="""<h2>What asperitas is</h2>
<p>Asperitas (Latin for "roughness") is a <b>supplementary feature</b> seen on the base of a cloud layer, mostly stratocumulus and altocumulus. The underside has well-defined, <b>wave-like structures</b> that are more chaotic and less regular than the parallel waves of the undulatus variety. Seen from below, it can look like the surface of a choppy sea viewed from underwater.</p>
<h2>How it entered the Cloud Atlas</h2>
<p>Asperitas is a rare case of a cloud feature proposed by amateur sky watchers. Photos shared by members of the Cloud Appreciation Society from many countries led to a proposal, first published under the name "undulatus asperatus". After review, the World Meteorological Organization included it as the supplementary feature asperitas in the 2017 edition of the International Cloud Atlas, the first new cloud classification in decades.</p>
<h2>How to recognize it</h2>
<ul>
<li>A <b>rough, wavy cloud base</b>, with dips and swells in different directions</li>
<li>Strong contrast and dark shading, so it often looks stormy</li>
<li>Usually a continuous layer, not separate rounded pouches</li>
<li>Most visible with side lighting from a low sun</li>
</ul>
<h2>How it forms</h2>
<p>The physics of asperitas is still being studied. The leading ideas involve waves on the base of a cloud layer, perhaps created by wind shear, by gravity waves, or by cooler air sinking from the cloud, similar to mammatus. It is often seen in the vicinity of convective weather, for example after morning thunderstorms have decayed.</p>
<h2>What it means</h2>
<p>Asperitas looks threatening, but it does not usually bring severe weather by itself. Its presence suggests a turbulent, possibly unstable atmosphere, sometimes near convective activity. If other storm signs are present, such as towering clouds, thunder, gusty wind or a shelf cloud, treat it as a thunderstorm and follow official warnings. Otherwise, enjoy the view.</p>
<h2>Look-alikes</h2>
<div class="table-scroll"><table>
<tr><th>Feature</th><th>How it differs</th></tr>
<tr><td>Mammatus</td><td>Separate rounded pouches hanging down, not continuous waves</td></tr>
<tr><td>Undulatus</td><td>Regular, parallel waves or ripples</td></tr>
<tr><td>Kelvin-Helmholtz (fluctus)</td><td>Curling, breaking waves along a cloud edge</td></tr>
</table></div>
<h2>Asperitas and safety</h2>
<p>Because asperitas often appears near decaying or developing storms, keep an eye on the wider sky. If the cloud base is lowering, thunder is audible or the wind suddenly gusts, move indoors. If the air is calm and the rest of the sky is quiet, it is usually just a spectacular cloud layer, but check official forecasts if you are heading outdoors for long.</p>
<h2>Where and when to see it</h2>
<p>Asperitas has been photographed on every continent. It is uncommon, and because it is often seen over flat land with big skies, the plains and open countryside are good places to look, especially on unsettled summer days.</p>
<h2>Photo tips</h2>
<p>A wide-angle lens pointed straight up shows the structure best. Expose for the clouds and consider converting to black and white to emphasize texture. If you capture something you think is asperitas, Cloud Identifier can name the cloud layer it belongs to, and you can ask follow-up questions about the feature in the chat.</p>""",
     faq=[("What does an asperitas cloud mean?", "It shows a turbulent cloud layer, often near convective weather. On its own it does not usually bring severe weather, though it looks stormy."),
          ("When was asperitas recognized?", "It was added to the WMO International Cloud Atlas as a supplementary feature in 2017, after a proposal driven by photos from amateur cloud watchers."),
          ("How is asperitas different from mammatus?", "Mammatus are separate rounded pouches hanging down from a cloud, while asperitas is a continuous, wavy and chaotic cloud base.")],
     related=["mammatus", "kelvin-helmholtz", "stratocumulus"]),
]

# ---------------------------------------------------------------- k3: guides
PAGES += [
dict(key="how-to-identify-clouds", kind="k3", lang="en", path="/guides/how-to-identify-clouds/",
     title="How to Identify Clouds: A Simple Step-by-Step Method",
     desc="How to identify clouds in four steps: height, shape, thickness and precipitation. A simple method to name the 10 cloud types, with size tests and mistakes.",
     h1="How to identify clouds",
     intro="Identifying clouds is easier than it looks once you know which clues matter. This step-by-step method helps you name any of the ten main cloud types in under a minute.",
     facts=[],
     body="""<h2>The four questions</h2>
<p>Every cloud name in the WMO International Cloud Atlas describes two things: <b>how high</b> the cloud is and <b>what shape</b> it has. Add how thick it is and whether anything is falling from it, and you can identify almost any cloud.</p>
<ol class="checks">
<li><b>How high is it?</b> High (cirro-), middle (alto-) or low.</li>
<li><b>What shape is it?</b> Heaps (cumulus), sheets (stratus) or streaks (cirrus).</li>
<li><b>How thick is it?</b> Can the sun shine through it, is it dimmed, or is it hidden?</li>
<li><b>Is anything falling?</b> Nothing, drizzle, steady rain or heavy showers.</li>
</ol>
<h2>Step 1: Judge the height</h2>
<p>Height is the hardest clue to judge by eye. Use these hints:</p>
<ul>
<li><b>High clouds</b> (roughly 5–13 km in mid-latitudes) are thin, white, and made of ice. They look fibrous or silky, never dark grey.</li>
<li><b>Middle clouds</b> (roughly 2–7 km) are grey or white, and look farther away than hilltops.</li>
<li><b>Low clouds</b> (below about 2 km) look close, can hide the tops of hills or tall buildings and often move quickly.</li>
</ul>
<p>The <b>arm's-length test</b> helps with patchy clouds: hold your arm out and compare a single cloudlet with your fingers. Smaller than a little finger is usually cirrocumulus (high), about one to three fingers is altocumulus (middle), and larger is stratocumulus (low).</p>
<h2>Step 2: Look at the shape</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Heaps</th><th>Sheets</th><th>Streaks/patches</th></tr>
<tr><td>High</td><td>Cirrocumulus (tiny grains)</td><td>Cirrostratus</td><td>Cirrus</td></tr>
<tr><td>Middle</td><td>Altocumulus</td><td>Altostratus</td><td></td></tr>
<tr><td>Low</td><td>Stratocumulus</td><td>Stratus, nimbostratus</td><td></td></tr>
<tr><td>Vertical</td><td>Cumulus, cumulonimbus</td><td></td><td></td></tr>
</table></div>
<h2>Step 3: Check the sun</h2>
<ul>
<li>Sun sharp, shadows visible, maybe a halo: <b>cirrostratus</b>.</li>
<li>Sun blurred, as if through frosted glass: <b>altostratus</b>.</li>
<li>Sun completely hidden, dark grey sky: <b>nimbostratus</b> or thick stratus.</li>
</ul>
<h2>Step 4: Note the precipitation</h2>
<ul>
<li>Drizzle: <b>stratus</b>.</li>
<li>Steady rain or snow for hours: <b>nimbostratus</b>.</li>
<li>Heavy, short showers, hail, thunder: <b>cumulonimbus</b>.</li>
<li>Streaks that vanish before the ground: <b>virga</b> from a middle or high cloud.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li><b>Calling every puffy cloud cumulus.</b> If the lumps are joined in a layer, it is probably stratocumulus or altocumulus.</li>
<li><b>Confusing contrails with cirrus.</b> Contrails are straight and follow flight paths.</li>
<li><b>Ignoring change.</b> Clouds evolve. Look again after 15 minutes: a cumulus may have grown into a towering congestus.</li>
<li><b>Using only one clue.</b> Combine height, shape and thickness for a reliable answer.</li>
</ul>
<h2>Learn one level at a time</h2>
<p>A good way to practice is to start with the three high clouds, which are easiest to recognize because they are thin, white and icy. Then add the middle clouds, and finally the low ones. Within a few weeks of regular looking up, most skies become easy to read.</p>
<h2>Use the tools</h2>
<p>Try the cloud type finder for a quick five-question quiz, or take a photo with Cloud Identifier: the app names the cloud type and explains the weather it suggests, its altitude and its characteristics, and you can ask follow-up questions in the chat. Practicing with both is the fastest way to train your eye.</p>""",
     faq=[("What is the easiest way to identify clouds?", "Ask four questions: how high is it, what shape is it (heaps, sheets or streaks), can you see the sun through it, and is anything falling from it."),
          ("How can I tell how high a cloud is?", "Use texture and size. High clouds are thin, white and fibrous. For patchy clouds, compare one element with your fingers at arm's length: smaller elements are usually higher."),
          ("Can an app identify clouds from a photo?", "Yes. Cloud Identifier names the cloud type from a photo and explains its weather, altitude and characteristics. Combine it with your own observation for the best result.")],
     related=["cloud-types-chart", "cumulus", "cloud-altitude-levels"]),

dict(key="cloud-types-chart", kind="k3", lang="en", path="/guides/cloud-types-chart/",
     title="Cloud Types Chart: All 10 Clouds by Height, Shape and Weather",
     desc="A cloud types chart with all 10 genera: altitude, abbreviation, appearance, rain and the weather each one suggests, plus the Latin roots behind the names.",
     h1="Cloud types chart",
     intro="This chart puts the ten main cloud types side by side: how high they form, what they look like and what weather they usually bring. Use it as a quick reference when you look up.",
     facts=[],
     body="""<h2>The ten cloud genera</h2>
<p>The World Meteorological Organization's International Cloud Atlas groups clouds into ten genera. Altitudes below are typical for mid-latitudes; clouds form higher in the tropics and lower near the poles.</p>
<div class="table-scroll"><table>
<tr><th>Cloud</th><th>Abbr.</th><th>Level</th><th>Typical base</th><th>Looks like</th><th>Precipitation</th></tr>
<tr><td>Cirrus</td><td>Ci</td><td>High</td><td>5–13 km</td><td>White fibrous streaks, hooks</td><td>None at ground</td></tr>
<tr><td>Cirrocumulus</td><td>Cc</td><td>High</td><td>5–12 km</td><td>Tiny white grains or ripples</td><td>None</td></tr>
<tr><td>Cirrostratus</td><td>Cs</td><td>High</td><td>5–12 km</td><td>Thin milky veil, halo</td><td>None</td></tr>
<tr><td>Altocumulus</td><td>Ac</td><td>Middle</td><td>2–7 km</td><td>White-grey rounded patches, rolls</td><td>Rare; virga</td></tr>
<tr><td>Altostratus</td><td>As</td><td>Middle</td><td>2–7 km</td><td>Grey sheet, watery sun</td><td>Light rain or snow</td></tr>
<tr><td>Nimbostratus</td><td>Ns</td><td>Middle/low</td><td>Usually below 2 km</td><td>Thick dark grey layer</td><td>Steady rain or snow</td></tr>
<tr><td>Stratocumulus</td><td>Sc</td><td>Low</td><td>0.5–2 km</td><td>Grey-white lumps or rolls in a layer</td><td>Occasional light drizzle or rain</td></tr>
<tr><td>Stratus</td><td>St</td><td>Low</td><td>Surface–0.5 km</td><td>Flat grey layer, hides hilltops</td><td>Drizzle</td></tr>
<tr><td>Cumulus</td><td>Cu</td><td>Low base, grows up</td><td>0.5–2 km</td><td>Puffy heaps with flat bases</td><td>None to showers</td></tr>
<tr><td>Cumulonimbus</td><td>Cb</td><td>Low base, very tall</td><td>0.5–2 km</td><td>Huge tower, anvil top</td><td>Heavy showers, hail, thunder</td></tr>
</table></div>
<h2>What each cloud suggests</h2>
<div class="table-scroll"><table>
<tr><th>Cloud</th><th>Weather hint</th></tr>
<tr><td>Scattered cirrus</td><td>Fair now; watch whether it thickens</td></tr>
<tr><td>Cirrostratus with halo</td><td>Possible warm front within about a day</td></tr>
<tr><td>Altostratus</td><td>Rain or snow often within hours</td></tr>
<tr><td>Nimbostratus</td><td>Steady precipitation for hours</td></tr>
<tr><td>Altocumulus castellanus (morning)</td><td>Possible thunderstorms later</td></tr>
<tr><td>Small cumulus</td><td>Fair weather</td></tr>
<tr><td>Towering cumulus</td><td>Showers possible</td></tr>
<tr><td>Cumulonimbus</td><td>Thunderstorm: seek shelter</td></tr>
<tr><td>Stratus, stratocumulus</td><td>Grey, mostly dry or drizzly</td></tr>
</table></div>
<p>These are general patterns, not forecasts. Local geography and season matter, and your national weather service has the full picture.</p>
<h2>The Latin behind the names</h2>
<ul>
<li><b>Cirrus</b>: curl or lock of hair (high, fibrous ice cloud)</li>
<li><b>Cumulus</b>: heap or pile</li>
<li><b>Stratus</b>: layer or flattened</li>
<li><b>Nimbus</b>: rain cloud</li>
<li><b>Alto</b>: from <i>altum</i>, high; used for the middle level</li>
</ul>
<p>Combine them and the names describe the cloud: nimbostratus is a rain layer, stratocumulus a layer of heaps, cirrostratus a high sheet.</p>
<h2>Beyond the ten types</h2>
<p>Each genus can be refined with <b>species</b> (shape, such as lenticularis or castellanus), <b>varieties</b> (arrangement and transparency, such as undulatus or translucidus), and <b>supplementary features</b> and <b>accessory clouds</b> (such as mamma, virga, arcus and pileus). Special clouds such as mammatus, lenticular clouds and shelf clouds are described this way.</p>
<h2>Clouds that change into others</h2>
<p>Clouds often turn into other types, and the classification has a way to say so: a "mother cloud" suffix. For example, stratocumulus that forms from spreading cumulus is called stratocumulus cumulogenitus, and cirrus that forms from a cumulonimbus anvil is cirrus cumulonimbogenitus.</p>
<h2>Use the chart outdoors</h2>
<p>Start with the level, then the shape, then check the sun. If two rows seem to fit, look at the photos in each cloud guide. Or take a picture with Cloud Identifier, which answers with the cloud type, the weather it suggests, its altitude and a description.</p>""",
     faq=[("How many types of clouds are there?", "There are ten main types (genera) in the WMO classification, further divided into species, varieties and features, which gives many named combinations."),
          ("Which clouds bring rain?", "Mostly nimbostratus (steady rain or snow) and cumulonimbus (heavy showers and thunderstorms). Altostratus, stratocumulus, stratus and cumulus congestus can give lighter precipitation."),
          ("Which clouds are the highest?", "Cirrus, cirrocumulus and cirrostratus are the high clouds. The tops of cumulonimbus can reach even higher, and noctilucent clouds form far above all of them, at about 80 km.")],
     related=["how-to-identify-clouds", "cloud-altitude-levels", "cirrus"]),

dict(key="clouds-and-weather-forecast", kind="k3", lang="en", path="/guides/clouds-and-weather-forecast/",
     title="Reading the Weather from Clouds: What Clouds Tell You",
     desc="How to read the weather from clouds: the warm front sequence, signs of thunderstorms, fair-weather clouds and old sky sayings, plus the limits of sky reading.",
     h1="Reading the weather from clouds",
     intro="Long before weather satellites, people read the sky to guess what the next hours would bring. Clouds still give useful hints today, as long as you treat them as clues and not as a forecast.",
     facts=[],
     body="""<h2>Watch the trend, not a single cloud</h2>
<p>One cloud says little. What helps is <b>how the sky changes</b> over an hour or several hours: is cloud thickening and lowering, or thinning and rising? Are cumulus growing taller or staying flat? Look at the sky in the morning, at midday and in the afternoon, and compare.</p>
<h2>The warm front sequence</h2>
<p>In mid-latitudes, many rainy spells arrive with a warm front, and the cloud sequence ahead of it is one of the most reliable sky signs:</p>
<ol>
<li><b>Cirrus</b> spreads across a blue sky, often 12 to 24 hours ahead.</li>
<li>It thickens into <b>cirrostratus</b>, a milky veil, often with a halo around the sun or moon.</li>
<li>The veil thickens into grey <b>altostratus</b>; the sun looks like it is behind frosted glass.</li>
<li>Low, dark <b>nimbostratus</b> arrives, with steady rain or snow that can last for hours.</li>
</ol>
<p>The wind often backs (turns counterclockwise in the northern hemisphere) and pressure falls during this sequence. Not every halo leads to rain; sometimes the cloud thins again.</p>
<h2>Signs of showers and thunderstorms</h2>
<ul>
<li><b>Altocumulus castellanus or floccus</b> on a warm, humid morning: the air aloft is unstable, and thunderstorms may develop in the afternoon.</li>
<li><b>Cumulus growing taller than wide</b> before midday, with hard cauliflower tops: showers are possible.</li>
<li><b>Tops turning fibrous or spreading into an anvil</b>: the cloud is now cumulonimbus. Thunder, lightning, heavy rain or hail may follow.</li>
<li><b>A shelf cloud</b> approaching: strong gusts and heavy rain within minutes. Go indoors.</li>
</ul>
<h2>Signs of settled weather</h2>
<ul>
<li>Small, flat <b>cumulus humilis</b> that appear in the late morning and dissolve in the evening.</li>
<li>Morning <b>fog</b> or stratus in valleys that clears by midday, typical of high pressure.</li>
<li><b>Contrails</b> that vanish quickly, a hint that the upper air is dry.</li>
</ul>
<h2>Old sayings: true or false?</h2>
<div class="table-scroll"><table>
<tr><th>Saying</th><th>Verdict</th></tr>
<tr><td>Red sky at night, sailor's delight; red sky in the morning, sailor's warning</td><td>Partly true in mid-latitudes, where weather usually moves west to east: a clear western horizon at sunset lets red light through; red skies in the east in the morning can mean cloud arriving from the west.</td></tr>
<tr><td>Mares' tails and mackerel scales make tall ships take in their sails</td><td>Often true: cirrus and cirrocumulus/altocumulus can precede a front.</td></tr>
<tr><td>Ring around the moon, rain soon</td><td>Sometimes true: a halo means cirrostratus, which often comes ahead of a warm front.</td></tr>
<tr><td>The higher the clouds, the finer the weather</td><td>Roughly true: high bases mean drier air near the ground.</td></tr>
</table></div>
<h2>Limits of sky reading</h2>
<p>Clouds show the weather in your view, a few dozen kilometers at most. They cannot tell you about a storm system beyond the horizon, how much rain will fall or exactly when. Mountains, coasts and lakes create local clouds that do not follow the classic rules. And in the tropics, many of the mid-latitude sequences do not apply. For anything that matters, from a hike to severe weather, check your national weather service and follow official warnings.</p>
<h2>Practice</h2>
<p>Keep a small sky diary: note the clouds in the morning and what happened later. Cloud Identifier can help: take a photo, see the cloud type and the weather it suggests, save it to your history, and over time you will learn your local sky.</p>""",
     faq=[("Can you predict the weather by looking at clouds?", "You can get useful hints for the next hours, such as an approaching front or developing thunderstorms, but clouds are not a substitute for an official forecast."),
          ("Which clouds mean rain is coming?", "Thickening cirrostratus followed by altostratus often means rain within hours. Cumulus that grows quickly into tall towers can bring showers and thunderstorms."),
          ("Is 'red sky at night' true?", "Partly, in mid-latitudes where weather usually moves west to east. It works better as a hint than a rule.")],
     related=["cirrostratus", "rain-clouds", "storm-clouds"]),

dict(key="rain-clouds", kind="k3", lang="en", path="/guides/rain-clouds/",
     title="Rain Clouds: Which Clouds Bring Rain and How to Tell",
     desc="Which clouds bring rain? Nimbostratus for steady rain, cumulonimbus for downpours, plus drizzle and virga. How to read rain clouds and tell when rain starts.",
     h1="Rain clouds",
     intro="Not every grey cloud brings rain, and some white ones do. This guide explains which clouds produce rain, what kind of rain to expect from each and how to tell when it is about to start.",
     facts=[],
     body="""<h2>Why only some clouds rain</h2>
<p>Cloud droplets are tiny, roughly a hundredth of a millimeter across, and float in the air. To fall as rain, they must grow about a million times in volume. That happens in two main ways: droplets colliding and merging in thick, wet clouds, or ice crystals growing at the expense of supercooled droplets and falling, melting into rain on the way down. Both need a <b>thick cloud</b> with plenty of moisture and enough time. That is why thin clouds like cirrus or small cumulus do not rain, while deep clouds do.</p>
<h2>The main rain clouds</h2>
<div class="table-scroll"><table>
<tr><th>Cloud</th><th>Type of rain</th><th>Duration</th></tr>
<tr><td>Nimbostratus</td><td>Steady, moderate rain or snow</td><td>Hours</td></tr>
<tr><td>Cumulonimbus</td><td>Heavy showers, hail, thunder</td><td>Minutes to about an hour at one place</td></tr>
<tr><td>Cumulus congestus</td><td>Showers</td><td>Short</td></tr>
<tr><td>Altostratus</td><td>Light rain or snow, often virga</td><td>Variable</td></tr>
<tr><td>Stratocumulus</td><td>Occasional light rain or drizzle</td><td>Short spells</td></tr>
<tr><td>Stratus</td><td>Drizzle</td><td>Can last long</td></tr>
</table></div>
<h2>Steady rain vs showers</h2>
<p><b>Steady rain</b> comes from layer clouds, mainly nimbostratus, formed where air rises slowly over a wide area, as at a warm front. The sky is uniformly grey, and the rain begins gradually and lasts.</p>
<p><b>Showers</b> come from convective clouds, cumulus congestus and cumulonimbus, formed by strong local updrafts. They start suddenly, are often heavy and stop quickly, with sunny spells between them. A day of "sunshine and showers" often follows a cold front.</p>
<h2>Signs that rain is about to start</h2>
<ol class="checks">
<li><b>The cloud base lowers and darkens</b>, and the sun disappears completely.</li>
<li><b>Rain shafts</b> are visible in the distance, moving toward you.</li>
<li><b>The wind changes</b>: a sudden cool gust often comes just before a shower.</li>
<li><b>Virga lowers</b> until the streaks reach the ground.</li>
<li><b>Ragged scud</b> (stratus fractus) appears under the main cloud.</li>
</ol>
<h2>Why rain clouds are dark</h2>
<p>Thick clouds full of large droplets scatter and absorb much of the sunlight before it can pass through, so their bases look dark grey from below. The same cloud seen from above, or from the side in sunlight, is bright white. A dark base is a good hint of a deep, wet cloud.</p>
<h2>Drizzle, rain and virga</h2>
<ul>
<li><b>Drizzle</b>: very fine drops, less than about 0.5 mm, usually from stratus.</li>
<li><b>Rain</b>: larger drops, from nimbostratus or convective clouds.</li>
<li><b>Virga</b>: precipitation that evaporates before reaching the ground.</li>
</ul>
<h2>Heavy rain safety</h2>
<p>Intense showers and slow-moving thunderstorms can cause flash flooding within minutes. Never walk or drive through floodwater, and follow official warnings from your national weather service.</p>
<h2>Check your sky</h2>
<p>If you are wondering whether the clouds overhead will bring rain, take a photo in Cloud Identifier. It names the cloud type and the weather it usually brings, and you can ask in the chat whether it typically produces rain or showers.</p>""",
     faq=[("Which clouds bring rain?", "Mainly nimbostratus (steady rain) and cumulonimbus (heavy showers and thunderstorms). Cumulus congestus, altostratus, stratocumulus and stratus can give lighter rain or drizzle."),
          ("Why are rain clouds grey?", "They are thick and full of large droplets, which scatter and absorb sunlight, so their bases look dark from below."),
          ("How can I tell if a cloud will rain?", "Look for a dark, low and thickening base, rain shafts in the distance, sudden cool gusts and virga that reaches lower and lower.")],
     related=["nimbostratus", "cumulonimbus", "virga"]),

dict(key="storm-clouds", kind="k3", lang="en", path="/guides/storm-clouds/",
     title="Storm Clouds: How to Recognize a Thunderstorm Coming",
     desc="How to recognize storm clouds: towering cumulus, anvils, shelf clouds, wall clouds and green skies. What each sign means and how to stay safe in a thunderstorm.",
     h1="Storm clouds",
     intro="Thunderstorms grow from ordinary cumulus clouds, often within an hour. Knowing the signs of a developing storm gives you time to get to safety.",
     facts=[],
     body="""<h2>How a thunderstorm develops</h2>
<p>Thunderstorms need three ingredients: <b>moisture</b>, an <b>unstable atmosphere</b> (warm, humid air near the ground with colder air above) and something to <b>lift</b> the air, such as daytime heating, a cold front, a sea breeze or hills. A typical storm goes through three stages:</p>
<ol>
<li><b>Cumulus stage</b>: cumulus grows into tall cumulus congestus with crisp cauliflower tops.</li>
<li><b>Mature stage</b>: the top freezes and spreads into an anvil; the cloud is now cumulonimbus. Heavy rain, lightning, gusts and sometimes hail occur.</li>
<li><b>Dissipating stage</b>: downdrafts take over, rain becomes lighter and the anvil drifts away, sometimes with mammatus beneath it.</li>
</ol>
<h2>Warning signs in the sky</h2>
<div class="table-scroll"><table>
<tr><th>What you see</th><th>What it means</th></tr>
<tr><td>Altocumulus castellanus in the morning</td><td>Unstable air aloft; storms possible later</td></tr>
<tr><td>Cumulus towering rapidly, pileus caps</td><td>Strong updrafts; a storm may form soon</td></tr>
<tr><td>Anvil spreading overhead</td><td>A cumulonimbus is nearby, possibly upwind</td></tr>
<tr><td>Shelf cloud on the horizon</td><td>Gust front: strong winds and heavy rain within minutes</td></tr>
<tr><td>Lowered, rotating wall cloud</td><td>Possible supercell; tornado risk in some regions</td></tr>
<tr><td>Dark, greenish tint under the storm</td><td>Often seen with very deep storms, sometimes with hail</td></tr>
<tr><td>Mammatus under an anvil</td><td>A strong storm is or was nearby</td></tr>
</table></div>
<h2>Thunder and lightning</h2>
<p>If you can hear thunder, you are close enough to be struck by lightning, which can strike well over 10 km from the storm. Count the seconds between the flash and the thunder: divide by 3 for kilometers or by 5 for miles. A short and shrinking gap means the storm is close and approaching.</p>
<h2>What to do</h2>
<ol class="checks">
<li><b>Go indoors</b> into a substantial building, or a hard-topped vehicle with the windows closed.</li>
<li><b>Avoid</b> open fields, hilltops, water, isolated trees, metal fences and small shelters.</li>
<li><b>Stay inside</b> until some time after the last thunder; many weather services recommend about 30 minutes.</li>
<li><b>Never drive</b> through flooded roads.</li>
<li><b>Follow official warnings</b> from your national weather service, which uses radar and observations that no photo can replace.</li>
</ol>
<h2>Where and when storms form</h2>
<p>Thunderstorms are most common in warm, humid seasons and in the afternoon and evening over land, when daytime heating peaks. Over the sea, they often peak at night. Mountains and coasts can trigger storms in the same places day after day.</p>
<h2>Severe storms</h2>
<p>Some storms become severe, with large hail, damaging winds, flash flooding or tornadoes. Supercells, long-lived storms with a rotating updraft, are the most dangerous. Severe weather warnings are issued by official services; this guide is for recognizing clouds, not for deciding when it is safe.</p>
<h2>Watching storms safely</h2>
<p>The best storm views are from a distance, 30 km or more, where you can see the whole tower and anvil. Photograph from shelter, keep an exit route, and leave before the storm arrives. After you are safe, Cloud Identifier can help you understand what you photographed, from a shelf cloud to mammatus, and answer follow-up questions in the chat.</p>""",
     faq=[("How do I know if a storm is coming?", "Watch for cumulus growing rapidly into tall towers, an anvil spreading overhead, darkening skies, a shelf cloud, sudden cool gusts and thunder. Check official warnings."),
          ("What clouds are thunderstorm clouds?", "Cumulonimbus. Storms grow from cumulus congestus, and features such as anvils, shelf clouds, wall clouds and mammatus come with them."),
          ("How far away is a thunderstorm?", "Count the seconds between lightning and thunder and divide by 3 for kilometers (or by 5 for miles). If you hear thunder at all, seek shelter.")],
     related=["cumulonimbus", "shelf-cloud", "mammatus"]),

dict(key="cloud-altitude-levels", kind="k3", lang="en", path="/guides/cloud-altitude-levels/",
     title="Cloud Altitude Levels: High, Middle and Low Clouds Explained",
     desc="How high are clouds? The three cloud levels with altitude ranges for polar, temperate and tropical regions, and simple ways to estimate cloud height yourself.",
     h1="Cloud altitude levels",
     intro="Meteorologists divide clouds into three levels by the height of their base: high, middle and low. Some clouds, like cumulonimbus, stretch through all three.",
     facts=[],
     body="""<h2>The three levels (étages)</h2>
<p>The WMO International Cloud Atlas divides the lower atmosphere into three overlapping levels, sometimes called étages. Their heights depend on latitude, because the troposphere is deeper over the warm tropics and shallower over the cold poles.</p>
<div class="table-scroll"><table>
<tr><th>Level</th><th>Polar regions</th><th>Temperate regions</th><th>Tropical regions</th></tr>
<tr><td>High</td><td>3–8 km</td><td>5–13 km</td><td>6–18 km</td></tr>
<tr><td>Middle</td><td>2–4 km</td><td>2–7 km</td><td>2–8 km</td></tr>
<tr><td>Low</td><td>Surface–2 km</td><td>Surface–2 km</td><td>Surface–2 km</td></tr>
</table></div>
<p>The ranges overlap, and real clouds do not always respect them. Treat them as typical values, not strict limits.</p>
<h2>Which clouds are at which level</h2>
<ul>
<li><b>High clouds:</b> cirrus, cirrocumulus, cirrostratus. Made of ice, thin and white.</li>
<li><b>Middle clouds:</b> altocumulus, altostratus, and nimbostratus (whose base usually extends down into the low level).</li>
<li><b>Low clouds:</b> stratocumulus, stratus.</li>
<li><b>Clouds with vertical development:</b> cumulus and cumulonimbus have low bases but can grow up through the middle and high levels. A cumulonimbus top can reach 12 to 18 km.</li>
</ul>
<h2>Above the weather</h2>
<p>A few cloud types form far above the troposphere. <b>Nacreous (polar stratospheric) clouds</b> form roughly 15 to 30 km up in polar winters and shine with mother-of-pearl colors. <b>Noctilucent clouds</b> form around 80 km up in the mesosphere and glow on summer nights.</p>
<h2>How to estimate cloud height</h2>
<ol class="checks">
<li><b>Texture:</b> fibrous, silky or icy-looking clouds are high; clouds with sharp, lumpy edges are lower.</li>
<li><b>Arm's-length test:</b> for patchy clouds, compare one element with your fingers. Smaller than a little finger is usually high; one to three fingers is middle; bigger is low.</li>
<li><b>Landmarks:</b> clouds that hide hilltops, towers or tall buildings are low.</li>
<li><b>Speed:</b> low clouds seem to move faster than high clouds, even at similar wind speeds.</li>
<li><b>Sunset light:</b> high clouds stay lit longer after sunset than low ones.</li>
<li><b>Calculation:</b> for cumulus, the cloud base calculator estimates the base from temperature and dew point, at about 125 m per °C of spread.</li>
</ol>
<h2>Height changes with the season</h2>
<p>Cloud heights also vary through the year. On hot summer days, cumulus bases are often higher than in spring, because the air near the ground is drier relative to its temperature. In winter, the whole troposphere is shallower and high clouds form lower.</p>
<h2>Why height matters</h2>
<p>Height tells you what a cloud is made of and how it formed. High clouds are ice and usually do not produce rain at the ground; low, thick clouds are water and often do. For aviation, the height of the lowest significant cloud layer, called the ceiling, is a key safety value, measured at airports by instruments called ceilometers.</p>
<h2>Height in the app</h2>
<p>When you take a photo of the sky with Cloud Identifier, the answer includes the typical altitude of the cloud type it identifies, along with the weather it suggests and a description. It is a typical range for that type, not a measurement of the cloud in your photo.</p>""",
     faq=[("How high are clouds?", "Low clouds have bases below about 2 km, middle clouds roughly 2 to 7 km, and high clouds roughly 5 to 13 km in temperate regions. Cumulonimbus can extend from near the ground to 12 km or more."),
          ("What are the highest clouds?", "Among ordinary clouds, cirrus, cirrocumulus and cirrostratus, plus the tops of cumulonimbus. Above them are nacreous clouds in the stratosphere and noctilucent clouds at about 80 km."),
          ("How can I estimate the height of a cloud?", "Use texture, size at arm's length, landmarks and lighting. For cumulus, multiply the temperature minus dew point by about 125 m per °C.")],
     related=["cloud-types-chart", "how-to-identify-clouds", "noctilucent"]),

dict(key="cloud-photography-tips", kind="k3", lang="en", path="/guides/cloud-photography-tips/",
     title="Cloud Photography Tips: How to Take Great Sky Photos",
     desc="Cloud photography tips for phone and camera: best light, exposure, polarizers, composition, time-lapse and safety, plus how to take photos easy to identify.",
     h1="Cloud photography tips",
     intro="Clouds are free, always changing and visible from anywhere. These tips help you take better sky photos with a phone or camera, and photos that are easier to identify later.",
     facts=[],
     body="""<h2>Light is everything</h2>
<ul>
<li><b>Golden hour</b>, the hour after sunrise and before sunset, gives warm color and side light that shows the shape and texture of clouds.</li>
<li><b>Blue hour and twilight</b> are best for high clouds glowing after sunset, and for noctilucent clouds in summer.</li>
<li><b>Midday</b> is harsher, but good for crisp white cumulus against deep blue.</li>
<li><b>Side light</b> reveals relief; <b>backlight</b> creates silver linings and sunbeams through gaps.</li>
</ul>
<h2>Exposure</h2>
<p>Bright skies fool cameras. Tap the clouds on your phone screen to set focus and exposure, then slide the exposure down a little to keep detail in the bright parts. On a camera, use exposure compensation or check the histogram. For sunsets, expose for the sky and let the land fall into silhouette. Shoot in RAW if your device supports it, to recover highlights later.</p>
<h2>Polarizers and filters</h2>
<p>A <b>circular polarizing filter</b> deepens blue sky and makes white clouds stand out, with the strongest effect about 90° from the sun. Use it carefully with wide lenses, as it can make the sky look uneven. Some phone clip-on polarizers work well.</p>
<h2>Composition</h2>
<ol class="checks">
<li><b>Include the horizon or a landmark</b> for scale; a tree, a building or a mountain shows how big and how high the cloud is.</li>
<li><b>Use a low horizon</b> so the sky fills most of the frame.</li>
<li><b>Look for leading lines</b>: cloud streets, contrails and rows of altocumulus guide the eye.</li>
<li><b>Go wide</b> for big skies and storm structure; use <b>zoom</b> for details like pileus or Kelvin-Helmholtz waves.</li>
<li><b>Shoot straight up</b> for patterns like asperitas or mackerel skies.</li>
</ol>
<h2>Time-lapse</h2>
<p>Clouds reveal their behavior over time: cumulus growing, lenticular clouds standing still, fog flowing over hills. Most phones have a time-lapse mode. Use a tripod or lean the phone on something stable, and record at least 10 to 20 minutes.</p>
<h2>Photos that are easy to identify</h2>
<p>If you want to identify the cloud later, a few habits help a lot:</p>
<ul>
<li>Capture a <b>large area of sky</b>, not just a tiny crop.</li>
<li>Include some <b>horizon</b> so the size and height can be judged.</li>
<li>Avoid putting the <b>sun directly in the frame</b>, which causes flare and dark clouds.</li>
<li>Take a <b>second shot a few minutes later</b> to show how the cloud is changing.</li>
<li>Note the <b>time and weather</b>: rain, wind, thunder.</li>
</ul>
<p>Then take or upload the photo in Cloud Identifier to see the cloud type, the weather it suggests, its altitude and a description, and save it to your personal gallery to build your own cloud collection.</p>
<h2>Safety</h2>
<p>Never look directly at the sun, especially through a zoom lens or viewfinder. Do not chase storms without training; photograph from shelter or from a distance with an escape route. Lightning can strike well ahead of the rain. If you hear thunder, go inside.</p>""",
     faq=[("What is the best time to photograph clouds?", "The hour after sunrise and before sunset, when low sun lights clouds from the side and adds color. Twilight is best for high, glowing clouds."),
          ("How do I make clouds stand out in photos?", "Lower the exposure slightly, use a polarizing filter about 90° from the sun, and include a dark foreground or horizon for contrast."),
          ("How should I photograph a cloud to identify it?", "Capture a wide area of sky with some horizon, keep the sun out of the frame and take a second photo a few minutes later.")],
     related=["how-to-identify-clouds", "noctilucent", "cumulus"]),

dict(key="cloud-classification-history", kind="k3", lang="en", path="/guides/cloud-classification-history/",
     title="History of Cloud Classification: From Luke Howard to the WMO",
     desc="How clouds got their names: Luke Howard's 1803 Latin classification, the first International Cloud Atlas of 1896 and the WMO's 2017 update with asperitas.",
     h1="The history of cloud classification",
     intro="Clouds were not given scientific names until the early 19th century. The system used today grew from one amateur's Latin names into an international atlas maintained by the World Meteorological Organization.",
     facts=[],
     body="""<h2>Before names</h2>
<p>People have always watched clouds to judge the weather, and many cultures had their own words for them. But for most of history, clouds were seen as too changeable to classify. Around 1802, the French naturalist Jean-Baptiste Lamarck proposed a set of cloud names in French, but they did not catch on.</p>
<h2>Luke Howard, 1803</h2>
<p>In 1802 and 1803, <b>Luke Howard</b>, an English chemist and amateur meteorologist, presented an essay on the modifications of clouds. His key idea was that clouds, although they change constantly, come in a few basic forms that can be named, just like plants and animals in the system of Linnaeus. He chose <b>Latin</b>, the international language of science at the time, so the names could be used everywhere.</p>
<ul>
<li><b>Cirrus</b>: fibers or curls of hair</li>
<li><b>Cumulus</b>: heaps</li>
<li><b>Stratus</b>: layers</li>
<li><b>Nimbus</b>: rain cloud</li>
</ul>
<p>He combined them to describe transitional forms, such as cirrocumulus, cirrostratus and cumulostratus. His names became popular quickly, and the German writer Goethe was among the admirers of his work.</p>
<h2>Toward an international system</h2>
<p>During the 19th century, weather observation networks grew, and meteorologists needed observers in different countries to describe clouds the same way. The Swedish meteorologist <b>Hugo Hildebrandsson</b> and the English meteorologist <b>Ralph Abercromby</b> worked on a classification that added height levels and new genera such as altocumulus and altostratus. Their work led to the first <b>International Cloud Atlas</b>, published in 1896 for the International Meteorological Committee, with color photographs and illustrations.</p>
<h2>The WMO International Cloud Atlas</h2>
<p>New editions followed in the 20th century, notably in 1932, 1956 and 1975 (with a volume II of photographs in 1987). After the World Meteorological Organization was founded in 1950, it became responsible for the atlas. The system it codified is still in use:</p>
<div class="table-scroll"><table>
<tr><th>Level</th><th>Examples</th></tr>
<tr><td>Genera (10)</td><td>Cirrus, altocumulus, cumulonimbus…</td></tr>
<tr><td>Species</td><td>Lenticularis, castellanus, congestus…</td></tr>
<tr><td>Varieties</td><td>Undulatus, radiatus, translucidus…</td></tr>
<tr><td>Supplementary features and accessory clouds</td><td>Mamma, virga, arcus, pileus…</td></tr>
<tr><td>Mother clouds</td><td>Cloud formed from another, e.g. stratocumulus cumulogenitus</td></tr>
</table></div>
<h2>The 2017 online edition</h2>
<p>In 2017, the WMO released a new, fully online International Cloud Atlas. It added several new terms, including:</p>
<ul>
<li><b>Asperitas</b>, a supplementary feature proposed after photos from amateur cloud watchers</li>
<li><b>Fluctus</b>, for Kelvin-Helmholtz waves</li>
<li><b>Murus</b> (wall cloud) and <b>cauda</b> (tail cloud)</li>
<li><b>Cavum</b>, the fallstreak or hole-punch cloud</li>
<li><b>Volutus</b>, a roll cloud species</li>
<li><b>Homogenitus</b> and other "special clouds", such as contrails and clouds from industry, fires (flammagenitus) and waterfalls</li>
</ul>
<p>The update showed how photography, and the many people taking pictures of the sky, have become part of cloud science.</p>
<h2>Naming clouds today</h2>
<p>Thanks to Howard's Latin roots, a cloud name is a short description: altostratus undulatus is a wavy middle-level sheet. Learning a few roots helps you understand any name you hear. Cloud Identifier uses this standard classification, so when you take a photo of the sky, the type it names matches what meteorologists use worldwide.</p>""",
     faq=[("Who named the clouds?", "Luke Howard, an English chemist and amateur meteorologist, gave clouds their Latin names (cirrus, cumulus, stratus, nimbus) in 1802–1803."),
          ("What is the International Cloud Atlas?", "The reference work that defines cloud names and classification. The first edition appeared in 1896; it is now maintained by the World Meteorological Organization, with a fully online edition since 2017."),
          ("When were new cloud types last added?", "In the 2017 edition, which added terms such as asperitas, fluctus, murus, cauda, cavum and volutus, and special clouds such as homogenitus.")],
     related=["cloud-types-chart", "asperitas", "how-to-identify-clouds"]),
]
