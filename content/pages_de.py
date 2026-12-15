# Deutsche Seiteninhalte für cloudidentifier.com. Allgemeine Meteorologie (Niveau Internationaler Wolkenatlas der WMO)
# mit ungefähren Werten; Aussagen zur App nur aus den Store-Einträgen und echten Screenshots.

PAGES = []

# ---------------------------------------------------------------- k1: die 10 Wolkenarten
PAGES += [
dict(key="cirrus", kind="k1", lang="de", path="/de/wolkenarten/cirrus/",
     title="Cirrus Wolken: Federwolken, Bedeutung und Wetter",
     desc="Cirruswolken sind dünne, faserige Eiswolken hoch am Himmel. So erkennst du Cirrus und Federwolken, was sie übers Wetter verraten und womit man sie verwechselt.",
     h1="Cirruswolken",
     intro="Cirrus sind die dünnen, weißen, haarähnlichen Streifen ganz oben am Himmel, oft an einem schönen Tag. Sie bestehen vollständig aus Eiskristallen und können das erste Zeichen sein, dass sich das Wetter bald ändert.",
     facts=[("Abkürzung", "Ci"), ("Höhe", "Hoch: in mittleren Breiten etwa 5–13 km (16.500–43.000 ft)"),
            ("Besteht aus", "Eiskristallen"), ("Aussehen", "Weiße Fasern, Streifen, Haken oder federartige Büschel"),
            ("Niederschlag", "Keiner, der den Boden erreicht"), ("Wetter", "Derzeit schön; sich ausbreitende Cirren können 12–24 Stunden vor einer Front auftauchen")],
     body="""<h2>So erkennst du Cirrus</h2>
<p>Cirrus (lateinisch für „Haarlocke“) ist die höchste der häufigen Wolkenarten. Sie entsteht dort, wo die Luft weit unter dem Gefrierpunkt liegt, und besteht deshalb aus Eiskristallen statt aus Wassertröpfchen. Das gibt Cirrus ihr typisches Aussehen: <b>feine, seidige, faserige Strähnen</b> mit weichen Rändern, meist strahlend weiß und ohne Schattierung an der Unterseite. Am Abend leuchten Cirren oft als erste Wolken gelb und rot auf und verblassen als letzte, weil sie so hoch liegen, dass sie noch Sonne abbekommen, wenn sie für dich schon untergegangen ist.</p>
<ul>
<li>Einzelne weiße Fasern, schmale Bänder oder Flecken</li>
<li>Ein haarartiger oder seidiger Glanz</li>
<li>So dünne Elemente, dass die Sonne ungedämpft hindurchscheint</li>
<li>Streifen, die fast stillstehen, während tiefere Wolken vorbeiziehen</li>
</ul>
<h2>Arten und Unterarten</h2>
<p>Der Internationale Wolkenatlas beschreibt mehrere Arten. <b>Cirrus uncinus</b> hat haken- oder kommaförmige Enden; das sind die klassischen „Federwolken“ oder „Windbäume“, bei denen Eiskristalle aus einem kleinen Kopf fallen und von wechselnden Winden seitlich verweht werden. <b>Cirrus fibratus</b> besteht aus fast geraden oder leicht gebogenen Fasern ohne Haken. <b>Cirrus spissatus</b> ist so dicht, dass er gegen die Sonne grau wirkt, und stammt oft aus dem Amboss eines Gewitters. <b>Cirrus castellanus</b> und <b>floccus</b> zeigen kleine Türmchen oder Flocken. Unterarten wie <b>radiatus</b> beschreiben Bänder, die scheinbar am Horizont zusammenlaufen.</p>
<h2>Cirrus und das Wetter</h2>
<p>Ein paar verstreute Cirren an einem sonst blauen Himmel bedeuten meist schönes Wetter. Entscheidend ist die <b>Veränderung über die Zeit</b>. Nehmen die Cirren zu, werden dichter und folgen ihnen ein milchiger Cirrostratus-Schleier und dann grauer Altostratus, nähert sich wahrscheinlich eine Warmfront, und Regen oder Schnee kann in etwa 12 bis 24 Stunden folgen. Ein Hinweis, keine Garantie: Viele Cirrus-Tage gehen ganz ohne Regen vorüber.</p>
<p>Dichte Cirren, die von entfernten Gewittern herüberziehen, zeigen dir, dass es irgendwo stromaufwärts kräftige Konvektion gibt, auch wenn dein eigener Himmel klar bleibt.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Kondensstreifen</b> sind gerade, beginnen hinter einem Flugzeug und können sich zu cirrusartigen Flächen ausbreiten. Alte, verbreiterte Kondensstreifen sind schwer von natürlichem Cirrus zu unterscheiden.</li>
<li><b>Cirrostratus</b> ist ein geschlossener Schleier statt einzelner Streifen; achte auf einen Halo um die Sonne.</li>
<li><b>Cirrocumulus</b> zeigt winzige Körnchen oder Rippen, keine Fasern.</li>
<li><b>Altostratus</b> ist grauer und tiefer und dämpft die Sonne, statt sie klar durchscheinen zu lassen.</li>
</ul>
<h2>Wann und wo du sie siehst</h2>
<p>Cirrus kommt in jeder Jahreszeit und jedem Klima vor, von den Tropen bis zu den Polarregionen, wo er wegen der kälteren Luft auch tiefer entstehen kann. Häufig ist er vor Wettersystemen und windabwärts von Gewittern.</p>
<h2>Foto-Tipps</h2>
<p>Cirrus ist zart, belichte also auf den Himmel, nicht auf den Boden, und nutze einen Polfilter oder den Rand eines blauen Himmels für mehr Kontrast. Sonnenaufgang und Sonnenuntergang bringen die meisten Farben. Wenn du nicht sicher bist, ob du Cirrus, Cirrostratus oder einen alten Kondensstreifen siehst, mach ein Foto mit Cloud Identifier: Die App nennt dir die Art und erklärt, welches Wetter sie meist bringt.</p>""",
     faq=[("Was bedeuten Cirruswolken für das Wetter?", "Vereinzelte Cirren bedeuten meist vorerst schönes Wetter. Nehmen sie zu und verdichten sich zu einem Schleier, kann das eine nahende Warmfront mit Regen oder Schnee innerhalb etwa eines Tages ankündigen."),
          ("Wie hoch sind Cirruswolken?", "In mittleren Breiten meist etwa 5 bis 13 km (16.500 bis 43.000 ft), in den Tropen höher und nahe den Polen tiefer."),
          ("Warum sind Cirruswolken so faserig?", "Sie bestehen aus Eiskristallen, die langsam fallen und von Winden auseinandergezogen werden, die sich mit der Höhe in Stärke und Richtung ändern. So entstehen Streifen und Haken."),
          ("Sind Federwolken dasselbe wie Cirrus?", "Ja. Federwolken oder Windbäume ist der volkstümliche Name für Cirrus uncinus, die Art mit haken- oder kommaförmigen Enden.")],
     related=["cirrostratus", "contrails", "clouds-and-weather-forecast"]),

dict(key="cirrocumulus", kind="k1", lang="de", path="/de/wolkenarten/cirrocumulus/",
     title="Cirrocumulus: Schäfchenwolken hoch oben erkennen und deuten",
     desc="Cirrocumulus bildet hoch oben feine weiße Rippen und Körnchen. So erkennst du die Wolke, grenzt sie von Altocumulus ab und deutest, was sie fürs Wetter heißt.",
     h1="Cirrocumuluswolken",
     intro="Cirrocumulus ist eine hohe, dünne Schicht aus winzigen weißen Wölkchen, die in Rippen oder Körnchen angeordnet sind, die klassische „Makrelenhimmel“-Wolke. Sie gehört zu den selteneren Wolkenarten und hält selten lange.",
     facts=[("Abkürzung", "Cc"), ("Höhe", "Hoch: etwa 5–12 km (16.500–40.000 ft)"),
            ("Besteht aus", "Meist Eiskristallen, manchmal unterkühlten Tröpfchen"),
            ("Aussehen", "Winzige weiße Körnchen oder Rippen ohne Schattierung"),
            ("Niederschlag", "Keiner"), ("Wetter", "Schön; kann zunehmende Feuchte in der Höhe anzeigen")],
     body="""<h2>So erkennst du Cirrocumulus</h2>
<p>Cirrocumulus verbindet „Cirrus“ (hoch, eisig) und „Cumulus“ (Haufen). Er zeigt sich als dünne Schicht oder als Feld aus <b>sehr kleinen Wölkchen</b>: Körnchen, Rippen oder winzige runde Flocken, oft in regelmäßigen Reihen angeordnet. Entscheidend sind Größe und Schattierung. Jedes Element ist winzig, und Cirrocumulus hat <b>keine graue Schattierung</b> an der Unterseite; er ist gleichmäßig weiß oder blass.</p>
<ol class="checks">
<li><b>Größentest:</b> Streck den Arm aus. Jedes Wölkchen sollte schmaler als dein kleiner Finger sein. Sind die Elemente etwa ein bis drei Finger breit, siehst du wahrscheinlich Altocumulus.</li>
<li><b>Schattierung:</b> Cirrocumulus ist überall weiß. Altocumulus hat meist dunklere, schattierte Partien.</li>
<li><b>Struktur:</b> Er sieht oft aus wie Fischschuppen, Sandrippeln oder eine feine Wabe.</li>
</ol>
<h2>Arten und Unterarten</h2>
<p>Häufige Arten sind <b>stratiformis</b> (eine ausgedehnte Schicht), <b>lenticularis</b> (glatte Linsenformen, meist in Bergnähe), <b>castellanus</b> (kleine Türmchen) und <b>floccus</b> (kleine, zerfranste Flocken). Die Unterart <b>undulatus</b> zeigt parallele Wellen, <b>lacunosus</b> ist ein Netz aus kleinen runden Löchern. Manchmal sind Irisieren, also Pastellfarben nahe der Sonne, zu sehen, weil die Wölkchen kleine, gleich große Tröpfchen enthalten können.</p>
<h2>Warum er so kurzlebig ist</h2>
<p>Cirrocumulus entsteht oft, wenn eine dünne Schicht hoher, feuchter Luft leicht labil wird und sich in winzigen Zellen umwälzt. Unterkühlte Tröpfchen gefrieren meist schnell, und die Wolke geht dann in Cirrus oder Cirrostratus über. Deshalb siehst du einen Makrelenhimmel oft nur kurz, bevor er zu einem Schleier oder zu Streifen verschwimmt.</p>
<h2>Cirrocumulus und das Wetter</h2>
<p>Allein bringt Cirrocumulus keinen Regen. Er zeigt, dass es in der Höhe Feuchte und etwas Labilität gibt. Tritt er zusammen mit sich ausbreitenden Cirren und Cirrostratus auf, kann er zum hohen Wolkenschirm vor einer Warmfront gehören, und das Wetter kann innerhalb eines Tages unbeständig werden. Die alte Regel „Schäfchenwolken am Himmel, bald kommt Regen“ kann Cirrocumulus wie Altocumulus meinen; nimm sie als Hinweis und schau in die Vorhersage.</p>
<h2>Verwechslungsgefahr</h2>
<div class="table-scroll"><table>
<tr><th>Wolke</th><th>Größe der Elemente</th><th>Schattierung</th><th>Höhe</th></tr>
<tr><td>Cirrocumulus</td><td>Kleiner als ein kleiner Finger</td><td>Keine</td><td>Hoch</td></tr>
<tr><td>Altocumulus</td><td>Etwa 1–3 Finger</td><td>Meist etwas Grau</td><td>Mittelhoch</td></tr>
<tr><td>Stratocumulus</td><td>Größer als eine Faust</td><td>Grau, oft dunkel</td><td>Tief</td></tr>
</table></div>
<p>Cirrus besteht aus faserigen Strähnen statt aus Körnchen, und Cirrostratus ist ein glatter Schleier ohne erkennbare Elemente.</p>
<h2>Wann und wo du ihn siehst</h2>
<p>Cirrocumulus kommt weltweit und in jeder Jahreszeit vor, ist aber seltener als Cirrus oder Altocumulus und bedeckt meist nur einen Teil des Himmels. Such ihn an den Rändern hoher Wolkenfelder, oft gemischt mit Cirrus oder Cirrostratus, und schau nach ein paar Minuten noch einmal hin, denn das Muster ändert sich schnell.</p>
<h2>Foto-Tipps</h2>
<p>Nutze Zoom oder einen Ausschnitt, um das feine Muster zu zeigen, und nimm einen sonnenbeschienenen Rand oder eine tiefere Wolke als Größenvergleich mit ins Bild. Tief stehende Sonne in der Morgen- und Abenddämmerung betont die Struktur. Bist du unsicher, ob du Cirrocumulus oder Altocumulus siehst, liefert dir ein Foto in Cloud Identifier die Art, die typische Höhe und was sie andeutet.</p>""",
     faq=[("Was ist ein Makrelenhimmel?", "Ein Himmel voller kleiner, regelmäßig angeordneter Wölkchen, die an Fischschuppen erinnern. Meist handelt es sich um Cirrocumulus oder Altocumulus."),
          ("Bedeutet Cirrocumulus, dass Regen kommt?", "Nicht von allein. Er kann zur Wolkenabfolge vor einer Warmfront gehören, deshalb lohnt es sich zu beobachten, ob die hohe Bewölkung weiter zunimmt."),
          ("Wie unterscheide ich Cirrocumulus von Altocumulus?", "Die Elemente von Cirrocumulus sind winzig (bei ausgestrecktem Arm schmaler als ein Finger) und nicht schattiert. Die von Altocumulus sind größer und meist teilweise grau.")],
     related=["altocumulus", "cirrus", "how-to-identify-clouds"]),

dict(key="cirrostratus", kind="k1", lang="de", path="/de/wolkenarten/cirrostratus/",
     title="Cirrostratus: Halo um die Sonne und was er bedeutet",
     desc="Cirrostratus ist ein dünner, milchiger Eisschleier, der Halos um Sonne und Mond erzeugt. So erkennst du ihn und darum kommt er oft vor Regen oder Schnee.",
     h1="Cirrostratuswolken",
     intro="Cirrostratus ist ein durchscheinender, weißlicher Schleier aus Eiswolken, der den ganzen Himmel bedecken kann. Sein bekanntestes Merkmal ist ein Lichtring um Sonne oder Mond, der 22°-Halo.",
     facts=[("Abkürzung", "Cs"), ("Höhe", "Hoch: etwa 5–12 km (16.500–40.000 ft)"),
            ("Besteht aus", "Eiskristallen"), ("Aussehen", "Dünner, milchig-weißer Schleier, glatt oder leicht faserig"),
            ("Niederschlag", "Keiner"), ("Wetter", "Oft 12–24 Stunden vor einer Warmfront")],
     body="""<h2>So erkennst du Cirrostratus</h2>
<p>Cirrostratus ist so dünn, dass man ihn leicht übersieht. Der Himmel wirkt einfach blasser und milchiger als ein klares Blau, und die Sonne wirft weiterhin Schatten. Achte auf diese Zeichen:</p>
<ul>
<li>Ein <b>weißlicher Schleier</b> über einem Teil oder dem ganzen Himmel, ohne klar erkennbare Einzelelemente</li>
<li>Sonne oder Mond sind deutlich zu sehen, ihr Rand ist scharf</li>
<li>Ein <b>Halo</b>: ein Lichtring etwa 22° um Sonne oder Mond (ungefähr eine ausgestreckte Handspanne)</li>
<li>Manchmal feine Fasern oder Streifen im Schleier</li>
</ul>
<p>Halos entstehen, wenn Sonnenlicht in sechseckigen Eiskristallen gebrochen wird. Siehst du einen, ist das ein starker Hinweis auf Cirrostratus. Oft zeigen sich auch Nebensonnen (helle Flecken links und rechts der Sonne) und Lichtbögen, die von denselben Kristallen stammen.</p>
<h2>Arten</h2>
<p><b>Cirrostratus fibratus</b> zeigt einen faserigen Schleier mit feinen Streifen. <b>Cirrostratus nebulosus</b> ist ein glatter, strukturloser Schleier, manchmal so zart, dass ihn nur ein Halo verrät. Die Unterarten <b>duplicatus</b> und <b>undulatus</b> beschreiben geschichtete oder wellige Schleier.</p>
<h2>Cirrostratus und das Wetter</h2>
<p>Cirrostratus ist die klassische mittlere Stufe der Wolkenabfolge vor einer Warmfront. Zuerst kommen vereinzelte Cirren, dann ein sich ausbreitender Cirrostratus-Schleier, danach grauer Altostratus, der die Sonne dämpft, und schließlich tiefer, dicker Nimbostratus mit anhaltendem Regen oder Schnee. Die Bauernregel „Hat der Mond einen Hof, wird das Wetter grob“ spiegelt das wider: Ein Halo erscheint bei diesem Ablauf oft etwa 12 bis 24 Stunden vor dem Niederschlag. Viele Halos bleiben aber ohne Regen, besonders wenn sich der Schleier nicht verdichtet. Beobachte die Entwicklung und schau in eine offizielle Vorhersage.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Altostratus</b> ist grauer und dicker; die Sonne wirkt wie hinter Milchglas, hat keinen scharfen Rand, und es gibt keinen Halo.</li>
<li><b>Cirrus</b> besteht aus einzelnen Strähnen mit blauem Himmel dazwischen.</li>
<li><b>Dunst oder Rauch</b> kann den Himmel ebenfalls weißlich färben, erzeugt aber keinen Halo und wirkt am Horizont oft bräunlich oder gelblich.</li>
</ul>
<h2>So prüfst du, ob ein Halo da ist</h2>
<p>Stell dich in den Schatten eines Gebäudes, sodass die Sonne verdeckt ist, und schau um sie herum. Ein zarter Ring im Abstand einer ausgestreckten Hand, innen rötlich, bestätigt eine Eiswolke. Nachts funktioniert ein Halo um den hellen Mond genauso.</p>
<h2>Wann und wo du ihn siehst</h2>
<p>Cirrostratus kommt weltweit und zu jeder Jahreszeit vor. In mittleren Breiten zeigt er sich am häufigsten vor Frontensystemen, die von Westen heranziehen. Er kann sich auch aus den Ambossen großer Gewitter ausbreiten.</p>
<h2>Foto-Tipps</h2>
<p>Um einen Halo zu fotografieren, verdeck die Sonne mit einem Gebäude, einem Baum oder deiner Hand und nutze ein Weitwinkelobjektiv; ein 22°-Halo ist größer, als die meisten erwarten. Schau nicht direkt in die Sonne. Ein Foto des Schleiers in Cloud Identifier sagt dir, ob es Cirrostratus oder der dickere Altostratus ist, und im Chat kannst du Rückfragen zum Halo stellen.</p>""",
     faq=[("Was bedeutet ein Ring um die Sonne?", "Er zeigt dünne Eisbewölkung an, meist Cirrostratus. Er erscheint oft vor einer Warmfront, sodass innerhalb eines Tages Regen oder Schnee folgen kann, aber nicht immer."),
          ("Wie unterscheide ich Cirrostratus von Altostratus?", "Durch Cirrostratus ist die Sonne scharf und wirft Schatten, oft mit Halo. Durch Altostratus ist sie gedämpft und verschwommen, ohne Halo."),
          ("Bringt Cirrostratus Regen?", "Nein. Er ist zu dünn und zu hoch. Regen kommt, wenn überhaupt, später aus tieferen, dickeren Wolken, wenn eine Front eintrifft.")],
     related=["cirrus", "altostratus", "clouds-and-weather-forecast"]),

dict(key="altocumulus", kind="k1", lang="de", path="/de/wolkenarten/altocumulus/",
     title="Altocumulus: Schäfchenwolken erkennen und deuten",
     desc="Altocumulus sind mittelhohe Felder aus runden, weiß-grauen Wölkchen, die Schäfchenwolken. So erkennst du sie, ihre Arten und was sie über das Wetter verraten.",
     h1="Altocumuluswolken",
     intro="Altocumulus ist eine mittelhohe Wolke aus runden Ballen, Walzen oder Rippen, weiß mit grauer Schattierung. Sie gehört zu den häufigsten und fotogensten Wolken, besonders bei Sonnenauf- und -untergang.",
     facts=[("Abkürzung", "Ac"), ("Höhe", "Mittelhoch: etwa 2–7 km (6.500–23.000 ft)"),
            ("Besteht aus", "Meist Wassertröpfchen, oft unterkühlt"),
            ("Aussehen", "Runde Wölkchen, Walzen oder Wellen in Feldern oder Schichten"),
            ("Niederschlag", "Selten; manchmal Virga"), ("Wetter", "Meist schön; castellanus kann spätere Gewitter ankündigen")],
     body="""<h2>So erkennst du Altocumulus</h2>
<p>Altocumulus („hoher Haufen“, obwohl er eine mittelhohe Wolke ist) bildet Schichten oder Felder aus vielen einzelnen Elementen: runden Ballen, Walzen, Flocken oder Wellen. Sie sind meist weiß mit etwas <b>grauer Schattierung</b> und oft in Reihen oder Bändern angeordnet. Im Deutschen heißen sie oft einfach Schäfchenwolken.</p>
<ol class="checks">
<li><b>Größe:</b> Bei ausgestrecktem Arm sind die meisten Elemente etwa ein bis drei Finger breit. Kleiner heißt Cirrocumulus, größer heißt Stratocumulus.</li>
<li><b>Schattierung:</b> Ein Teil jedes Wölkchens ist grau, anders als beim rein weißen Cirrocumulus.</li>
<li><b>Lücken:</b> Zwischen den Elementen sind oft blauer Himmel oder höhere Wolken zu sehen.</li>
<li><b>Farbe in der Dämmerung:</b> Altocumulus leuchtet bei Sonnenauf- und -untergang spektakulär orange und rosa.</li>
</ol>
<h2>Arten und Unterarten</h2>
<ul>
<li><b>Altocumulus stratiformis:</b> eine weite Schicht aus Wölkchen, die häufigste Form.</li>
<li><b>Altocumulus lenticularis:</b> glatte Linsen- oder Mandelformen, die durch Wellen in der Luft über Gebirgen entstehen. Siehe Lentikulariswolken.</li>
<li><b>Altocumulus castellanus:</b> kleine Türmchen auf einer gemeinsamen Basis. An einem warmen, schwülen Morgen zeigt er labile Luft in mittlerer Höhe und kann ein frühes Zeichen für Gewitter am Nachmittag sein.</li>
<li><b>Altocumulus floccus:</b> zerfranste Flocken, oft mit Virga darunter.</li>
<li>Zu den Unterarten gehören <b>undulatus</b> (Wellen), <b>radiatus</b> (Reihen), <b>lacunosus</b> (Löcher) sowie <b>translucidus</b>/<b>opacus</b> (dünn oder dick).</li>
</ul>
<p>Eine <b>Korona</b>, also farbige Ringe dicht um Sonne oder Mond, und <b>Irisieren</b> sind bei dünnem Altocumulus häufig, weil seine Tröpfchen klein und ähnlich groß sind.</p>
<h2>Altocumulus und das Wetter</h2>
<p>Die meisten Altocumulus-Tage bringen beständiges oder wechselhaftes, aber trockenes Wetter. Ein paar Muster lohnt es sich zu beachten. Verdichtet sich Altocumulus und verschmilzt zu einer grauen Schicht, kann er zu einer nahenden Front gehören. Castellanus oder floccus an einem warmen Sommermorgen deuten auf eine labile Atmosphäre hin, und später am Tag können sich Gewitter bilden. Lentikularer Altocumulus bedeutet starken Höhenwind über Hügeln oder Bergen. Wie immer sind das Hinweise, keine Vorhersage.</p>
<h2>Verwechslungsgefahr</h2>
<div class="table-scroll"><table>
<tr><th>Wolke</th><th>Höhe</th><th>Elementgröße bei ausgestrecktem Arm</th></tr>
<tr><td>Cirrocumulus</td><td>Hoch</td><td>Kleiner als ein kleiner Finger, keine Schattierung</td></tr>
<tr><td>Altocumulus</td><td>Mittelhoch</td><td>Etwa 1–3 Finger, etwas Schattierung</td></tr>
<tr><td>Stratocumulus</td><td>Tief</td><td>Faustgroß oder größer, grau</td></tr>
</table></div>
<p>Zu den Beispielen auf dieser Seite gehört ein echtes Altocumulus-Ergebnis, aufgenommen bei Sonnenuntergang, mit der Beschreibung der App zu Art, Wetter und Höhe.</p>
<h2>Wann und wo du sie siehst</h2>
<p>Altocumulus ist in allen Jahreszeiten und Klimazonen häufig. In mittleren Breiten zeigt er sich oft im wechselhaften Wetter zwischen Fronten, an Sommermorgen vor Gewittern und windabwärts von Gebirgen als Lentikulariswolke. Er kann zusammen mit fast jeder anderen Wolkenart auftreten; such also die Schicht aus runden Feldern in mittlerer Höhe, über tiefem Cumulus oder Stratocumulus und unter faserigem Cirrus. Weil er aus kleinen Tröpfchen besteht, liefert er bei Sonnenauf- und -untergang oft die leuchtendsten Farben aller Wolken.</p>
<h2>Foto-Tipps</h2>
<p>Die schönsten Altocumulus-Fotos entstehen in den 20 Minuten rund um Sonnenaufgang und Sonnenuntergang, wenn die Unterseite angestrahlt wird. Zeig mit einem Weitwinkel das Muster über den ganzen Himmel und nimm den Horizont als Maßstab mit. Cloud Identifier kann Altocumulus mit einem einzigen Foto von ähnlichen Wolken unterscheiden.</p>""",
     faq=[("Welches Wetter bringen Altocumuluswolken?", "Meist schönes oder wechselhaftes Wetter. Sich verdichtender Altocumulus kann vor einer Front kommen, und türmchenförmiger castellanus an einem warmen Morgen kann später Gewitter bedeuten."),
          ("Wie hoch sind Altocumuluswolken?", "Etwa 2 bis 7 km (6.500 bis 23.000 ft), je nach geografischer Breite und Jahreszeit."),
          ("Was ist der Unterschied zwischen Altocumulus und Cirrocumulus?", "Altocumulus liegt tiefer, seine Wölkchen sind größer (ein bis drei Finger bei ausgestrecktem Arm) und teilweise grau. Cirrocumulus liegt höher und besteht aus winzigen weißen Körnchen.")],
     related=["cirrocumulus", "stratocumulus", "lenticular"]),

dict(key="altostratus", kind="k1", lang="de", path="/de/wolkenarten/altostratus/",
     title="Altostratus: grauer Himmel, blasse Sonne und nahender Regen",
     desc="Altostratus ist eine graue, mittelhohe Schicht, durch die die Sonne wie hinter Milchglas wirkt. So erkennst du sie und darum kommt sie oft vor Landregen.",
     h1="Altostratuswolken",
     intro="Altostratus ist eine graue oder bläuliche Wolkenschicht, die große Teile oder den ganzen Himmel bedeckt und durch die die Sonne wie hinter Milchglas erscheint. Meist ist sie ein Zeichen, dass ein Wettersystem eintrifft.",
     facts=[("Abkürzung", "As"), ("Höhe", "Mittelhoch: Basis etwa 2–7 km (6.500–23.000 ft), oft mehrere km dick"),
            ("Besteht aus", "Wassertröpfchen und Eiskristallen"), ("Aussehen", "Gleichmäßige graue oder bläuliche Schicht; blasse Sonne"),
            ("Niederschlag", "Leichter Regen oder Schnee möglich, oft Virga"), ("Wetter", "Häufig vor anhaltendem Regen oder Schnee")],
     body="""<h2>So erkennst du Altostratus</h2>
<p>Altostratus ist eine der unscheinbarsten Wolken, aber eine der nützlichsten, um das Wetter zu deuten. Sie ist eine <b>strukturlose graue oder blaugraue Schicht</b>, die bis zum Horizont reichen kann. Der wichtigste Test ist die Sonne:</p>
<ul>
<li>Sonne oder Mond sind nur als <b>blasse, verschwommene Scheibe</b> zu sehen, „wie durch Mattglas“.</li>
<li>Gegenstände am Boden werfen <b>keine klaren Schatten</b>.</li>
<li>Es gibt <b>keinen Halo</b>; dafür braucht es den dünneren Eisschleier des Cirrostratus.</li>
<li>Dickere Stellen können die Sonne ganz verdecken.</li>
</ul>
<h2>Unterarten</h2>
<p>Altostratus hat keine Arten, nur Unterarten: <b>translucidus</b> (dünn genug, um die Sonne zu zeigen), <b>opacus</b> (dick genug, um sie zu verdecken), <b>duplicatus</b> (mehr als eine Schicht), <b>undulatus</b> (wellig) und <b>radiatus</b> (Bänder). Oft zeigt sie Sonderformen wie <b>Virga</b> (Niederschlag, der vor dem Boden verdunstet) oder <b>Mamma</b> an der Unterseite.</p>
<h2>Wie sie entsteht</h2>
<p>Altostratus bildet sich, wenn eine große Luftmasse großflächig langsam gehoben wird, typischerweise an einer Warmfront, wo warme, feuchte Luft auf kältere Luft aufgleitet. Weil die Hebung sanft und weiträumig ist, entsteht eine Schicht statt Haufen. Oft geht sie aus sich verdichtendem Cirrostratus hervor und kann sich weiter zu Nimbostratus verdichten und absenken.</p>
<h2>Altostratus und das Wetter</h2>
<p>Von allen mittelhohen Wolken ist Altostratus am engsten mit kommendem Niederschlag verbunden. In der klassischen Abfolge vor einer Warmfront geht der Himmel von Cirrus über Cirrostratus (Halo) zu Altostratus (blasse Sonne) und dann zu Nimbostratus mit anhaltendem Regen oder Schnee über, manchmal innerhalb weniger Stunden. Aus Altostratus selbst kann leichter Regen oder Schnee fallen. Wenn die Sonne hinter einem dichter werdenden grauen Schleier verblasst und die Wolkenbasis sinkt, ist ein guter Zeitpunkt, in die Vorhersage zu schauen. Altostratus kann sich auch aus dem ausgebreiteten Amboss eines Gewitters bilden oder hinter einer Front liegen bleiben, ohne viel zu bringen.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Cirrostratus:</b> dünner und weißer, die Sonne ist scharf, Schatten sind sichtbar, oft mit Halo.</li>
<li><b>Nimbostratus:</b> dunkler, tiefer, mit zerfaserter Basis und anhaltendem Niederschlag; die Sonne ist ganz verdeckt.</li>
<li><b>Stratus:</b> tiefer und verdeckt oft Hügelkuppen; bringt Niesel statt Regen. An einem Tag mit tiefem Stratus wirkt die Wolke nah, Altostratus dagegen fern und gleichmäßig.</li>
</ul>
<h2>Wann und wo du sie siehst</h2>
<p>Altostratus ist in mittleren Breiten im Herbst, Winter und Frühling am häufigsten, wenn Frontensysteme am öftesten durchziehen. Sie kann Tausende Quadratkilometer bedecken; wird also der ganze Himmel im Lauf einiger Stunden gleichmäßig grau, ist Altostratus ein wahrscheinlicher Kandidat.</p>
<h2>Foto-Tipps</h2>
<p>Für sich allein ist Altostratus schwer interessant zu fotografieren. Nimm die blasse Sonne mit ins Bild (vorsichtig, nicht hineinstarren) und etwas am Boden, das das gedämpfte Licht zeigt. Ein Zeitraffer, in dem Cirrostratus zu Altostratus wird, dokumentiert eine nahende Front wunderbar. Ein Foto in Cloud Identifier sagt dir, ob du unter Altostratus oder Nimbostratus stehst und was als Nächstes zu erwarten ist.</p>""",
     faq=[("Bedeutet Altostratus Regen?", "Oft ja. Er kommt häufig einige Stunden vor anhaltendem Regen oder Schnee einer nahenden Front, und leichter Niederschlag kann direkt aus ihm fallen."),
          ("Warum sieht die Sonne durch Altostratus verschwommen aus?", "Die Wolke ist dick genug, um den Großteil des Lichts zu streuen, sodass die Sonne als blasse Scheibe ohne scharfen Rand erscheint, wie durch Milchglas."),
          ("Was ist der Unterschied zwischen Altostratus und Nimbostratus?", "Nimbostratus ist tiefer, dunkler und dicker, verdeckt die Sonne ganz und bringt anhaltenden Niederschlag. Durch Altostratus ist die Sonne noch schwach zu sehen.")],
     related=["cirrostratus", "nimbostratus", "rain-clouds"]),
]

PAGES += [
dict(key="nimbostratus", kind="k1", lang="de", path="/de/wolkenarten/nimbostratus/",
     title="Nimbostratus: die graue Regenwolke einfach erklärt",
     desc="Nimbostratus ist die dicke, dunkelgraue Wolke hinter langem Landregen. So erkennst du sie, unterscheidest sie von Cumulonimbus und weißt, wie lange sie bleibt.",
     h1="Nimbostratuswolken",
     intro="Nimbostratus ist die dicke, dunkelgraue Schicht, die stundenlang gleichmäßigen Regen oder Schnee bringt. Ist sie über dir, wirkt der ganze Himmel trüb, und die Sonne ist vollständig verdeckt.",
     facts=[("Abkürzung", "Ns"), ("Höhe", "Basis meist tief (unter etwa 2 km), Obergrenze oft 3–6 km oder mehr"),
            ("Besteht aus", "Wassertröpfchen, Regentropfen, Schneeflocken und Eiskristallen"),
            ("Aussehen", "Dunkelgraue, strukturlose Schicht mit zerfaserter, unscharfer Basis"),
            ("Niederschlag", "Anhaltender Regen oder Schnee"), ("Wetter", "Lange Phasen mit gleichmäßigem Niederschlag")],
     body="""<h2>So erkennst du Nimbostratus</h2>
<p>Nimbostratus („Regenschicht“) ist die Lehrbuchwolke für einen verregneten Tag. Sie überzieht den ganzen Himmel mit einer <b>dunkelgrauen, gleichmäßigen</b> Schicht, die dick genug ist, um die Sonne vollständig zu verdecken. Ihre Basis ist unscharf, oft verwischt durch fallenden Regen oder Schnee, und darunter treiben häufig zerrissene Fetzen tiefer Wolken (Pannus, auch Fractus oder „Scud“ genannt).</p>
<ol class="checks">
<li><b>Keine Sonne:</b> Du kannst nicht erkennen, wo die Sonne steht.</li>
<li><b>Anhaltender Niederschlag:</b> Regen oder Schnee fällt gleichmäßig, nicht in kurzen Schüben.</li>
<li><b>Keine Struktur:</b> keine Türme, Walzen oder Felder, nur gleichmäßiges Grau.</li>
<li><b>Gedämpftes Licht:</b> Der Tag wirkt düster, selbst mittags.</li>
</ol>
<h2>Wie sie entsteht</h2>
<p>Nimbostratus bildet sich, wo eine mächtige Schicht feuchter Luft großflächig langsam gehoben wird, typischerweise an einer Warmfront oder im Kern eines Tiefdruckgebiets der mittleren Breiten. Meist entsteht sie aus Altostratus, der sich verdichtet und absenkt. Je nach Konvention wird sie als tiefe oder mittelhohe Wolke geführt, doch sie ist vertikal mächtig: Sie kann sich mehrere Kilometer nach oben erstrecken, deshalb liefert sie so viel Niederschlag.</p>
<h2>Nimbostratus und das Wetter</h2>
<p>Unter Nimbostratus musst du mit <b>gleichmäßigem, mäßigem Regen oder Schnee</b> rechnen, der mehrere Stunden, manchmal fast den ganzen Tag dauern kann. Blitz, Donner oder Hagel sind normalerweise nicht dabei. Zieht die Front durch, hört der Regen meist auf, der Himmel kann aufreißen, und der Wind dreht oft. Im Winter ist Nimbostratus für viele lange Schneefälle verantwortlich, und liegt eine warme Schicht darüber, kann er auch gefrierenden Regen bringen; halte dich dann an die offiziellen Warnungen.</p>
<h2>Nimbostratus oder Cumulonimbus?</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nimbostratus</th><th>Cumulonimbus</th></tr>
<tr><td>Form</td><td>Flache, strukturlose Schicht</td><td>Riesiger Turm, oft mit Amboss</td></tr>
<tr><td>Niederschlag</td><td>Gleichmäßig, mäßig, lang anhaltend</td><td>Kräftige Schauer, kurze Schübe</td></tr>
<tr><td>Donner und Hagel</td><td>Nicht typisch</td><td>Häufig</td></tr>
<tr><td>Dauer</td><td>Stunden</td><td>An einem Ort meist unter einer Stunde</td></tr>
</table></div>
<p>Gelegentlich können Gewitter in einer Nimbostratus-Schicht eingebettet und unsichtbar sein. Hörst du unter grauem Himmel Donner, behandle es wie ein Gewitter und such Schutz.</p>
<h2>Weitere Verwechslungen</h2>
<ul>
<li><b>Altostratus</b> ist dünner und höher; die Sonne scheint schwach hindurch.</li>
<li><b>Stratus</b> ist ebenfalls grau und tief, aber dünner, oft hellgrau, und bringt Niesel statt Regen.</li>
<li><b>Stratocumulus</b> hat erkennbare Klumpen und Lücken.</li>
</ul>
<h2>Wann und wo du sie siehst</h2>
<p>Nimbostratus ist in mittleren und höheren Breiten am häufigsten, besonders im kühleren Halbjahr, wenn Fronten oft durchziehen. Sie bedeckt riesige Flächen auf einmal, oft Hunderte Kilometer, darum ist ein Regentag überall grau, wohin du auch fährst.</p>
<h2>Foto-Tipps</h2>
<p>Bei Nimbostratus geht es um Stimmung, nicht um Form. Such Regenschleier vor dunklem Hintergrund, tief treibende Wolkenfetzen oder Spiegelungen auf nassen Straßen. Schütze dein Handy vor Regen. Wenn du unsicher bist, ob der graue Himmel Nimbostratus oder Altostratus ist, sagt dir Cloud Identifier es anhand eines Fotos und erklärt, was zu erwarten ist.</p>""",
     faq=[("Welches Wetter bringen Nimbostratuswolken?", "Anhaltenden, gleichmäßigen Regen oder Schnee, oft über mehrere Stunden, meist ohne Donner oder Hagel."),
          ("Ist Nimbostratus eine tiefe oder eine mittelhohe Wolke?", "Ihre Basis liegt meist tief, aber sie ist eine mächtige Wolke, die durch das mittlere Stockwerk reicht. Manche Quellen führen sie als tief, andere als mittelhoch; die WMO ordnet sie als mittelhohe Gattung ein, deren Basis oft bis ins tiefe Stockwerk reicht."),
          ("Kann Nimbostratus Gewitter bringen?", "Nicht von sich aus, aber Gewitter können in einer Nimbostratus-Schicht verborgen sein. Hörst du Donner, such Schutz.")],
     related=["altostratus", "rain-clouds", "stratus"]),

dict(key="stratocumulus", kind="k1", lang="de", path="/de/wolkenarten/stratocumulus/",
     title="Stratocumulus: Haufenschichtwolken erkennen und deuten",
     desc="Stratocumulus ist die häufigste Wolke der Erde: tiefe graue oder weiße Ballen und Walzen mit Lücken. So erkennst du sie und deutest, was sie fürs Wetter heißt.",
     h1="Stratocumuluswolken",
     intro="Stratocumulus ist eine tiefe Schicht aus grauen und weißen Ballen, Walzen oder Feldern, oft mit blauem Himmel dazwischen. Sie ist die am weitesten verbreitete Wolkenart der Erde, vor allem über den Ozeanen.",
     facts=[("Abkürzung", "Sc"), ("Höhe", "Tief: Basis etwa 0,5–2 km (1.500–6.500 ft)"),
            ("Besteht aus", "Wassertröpfchen"), ("Aussehen", "Grauweiße Ballen, Walzen oder Felder in einer Schicht"),
            ("Niederschlag", "Meist keiner; manchmal leichter Niesel, Regen oder Schnee"), ("Wetter", "Meist trocken, oft trüb; häufig bei beständiger Lage")],
     body="""<h2>So erkennst du Stratocumulus</h2>
<p>Stratocumulus („geschichteter Haufen“, auf Deutsch auch Haufenschichtwolke) liegt zwischen dem flachen Stratus und dem quellenden Cumulus. Er bildet eine Schicht oder Felder aus <b>großen, runden Ballen oder Walzen</b>, weiß bis dunkelgrau, die meist zusammenhängen oder durch schmale Lücken getrennt sind.</p>
<ul>
<li><b>Große Elemente:</b> Bei ausgestrecktem Arm ist jeder Ballen breiter als drei Finger, oft faustgroß oder mehr.</li>
<li><b>Graue Schattierung:</b> Teile der Wolke sind dunkler grau, vor allem in der Mitte jedes Ballens.</li>
<li><b>Flache Oberseite:</b> Anders als bei Cumulus türmen sich die Elemente nicht auf; die Wolkenobergrenzen liegen alle etwa gleich hoch.</li>
<li><b>Lücken:</b> Zwischen den Walzen können blauer Himmel oder Sonnenstrahlen durchbrechen.</li>
</ul>
<h2>Arten und Unterarten</h2>
<p><b>Stratocumulus stratiformis</b> ist eine ausgedehnte Schicht. <b>Lenticularis</b> bildet glatte Linsenformen in welliger Luft nahe Hügeln. <b>Castellanus</b> zeigt kleine Türmchen und kann zu Cumulus heranwachsen. <b>Volutus</b> ist eine lange, tiefe, waagerechte Rollwolke. Zu den Unterarten gehören <b>opacus</b> (dick, verdeckt die Sonne), <b>translucidus</b> (dünn), <b>perlucidus</b> (mit Lücken), <b>undulatus</b> und <b>radiatus</b>. Zu den Beispielen auf dieser Seite gehört ein echtes Stratocumulus-Ergebnis aus der App.</p>
<h2>Wie er entsteht</h2>
<p>Stratocumulus bildet sich oft, wenn eine feuchte Luftschicht unter einer Temperaturinversion liegt, einer Schicht, in der die Temperatur mit der Höhe zunimmt und weiteres Aufsteigen verhindert. Sanfte Durchmischung unterhalb der Inversion erzeugt das klumpige Muster. Er entsteht auch, wenn sich Cumuluswolken am Abend ausbreiten oder wenn Stratus tagsüber angehoben wird und aufreißt. Riesige Stratocumulus-Felder bedecken Teile der subtropischen Ozeane, wo sie Sonnenlicht zurückwerfen und so zur Kühlung des Planeten beitragen.</p>
<h2>Stratocumulus und das Wetter</h2>
<p>Stratocumulus bedeutet meist <b>trockenes, aber graues</b> Wetter. Unter Hochdruck kann er im Herbst und Winter tagelang bestehen bleiben, die typische trübe Hochdrucklage („Hochnebelwetter“). Ist er dick, kann er leichten Niesel, leichten Regen oder ein paar Schneeflocken bringen. Bricht Stratocumulus an einem Sommertag in einzelne Cumuluswolken auf, deutet das darauf hin, dass sich die Luft erwärmt und durchmischt. Eine Gewitterwolke ist er für sich allein nicht.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Altocumulus</b> sieht ähnlich aus, liegt aber höher und hat kleinere Elemente (etwa ein bis drei Finger).</li>
<li><b>Cumuluswolken</b> stehen einzeln, mit gewölbten, wachsenden Kuppen und flacher Basis.</li>
<li><b>Stratus</b> ist eine gleichmäßig graue Schicht ohne Ballen.</li>
<li><b>Nimbostratus</b> ist dunkler, strukturlos und bringt anhaltenden Regen.</li>
</ul>
<h2>Wann und wo du ihn siehst</h2>
<p>Stratocumulus ist fast überall und in jeder Jahreszeit zu sehen. Besonders häufig ist er über Meeren und Küsten, im Winter unter Hochdruck und am Abend, wenn sich die Cumuluswolken des Tages ausbreiten und abflachen.</p>
<h2>Foto-Tipps</h2>
<p>Stratocumulus wirkt am schönsten, wenn die Sonne durchbricht und Dämmerungsstrahlen erzeugt, die Lichtbündel, die durch die Lücken fallen. Tief stehende Sonne betont das Relief der Walzen. Nicht sicher, ob es Stratocumulus oder Altocumulus ist? Mach ein Foto in Cloud Identifier und frag im Chat nach dem Unterschied.</p>""",
     faq=[("Bringen Stratocumuluswolken Regen?", "Meist nicht. Dicker Stratocumulus kann leichten Niesel, leichten Regen oder ein paar Schneeflocken bringen, aber keinen starken Niederschlag."),
          ("Warum ist Stratocumulus so häufig?", "Er bildet sich leicht unter Temperaturinversionen, die über den Ozeanen und unter Hochdruck weit verbreitet sind, und bedeckt deshalb große Teile der Erde."),
          ("Wie unterscheide ich Stratocumulus von Altocumulus?", "Stratocumulus liegt tiefer, und seine Ballen wirken größer: bei ausgestrecktem Arm breiter als drei Finger. Die Elemente von Altocumulus sind kleiner.")],
     related=["altocumulus", "stratus", "cumulus"]),

dict(key="stratus", kind="k1", lang="de", path="/de/wolkenarten/stratus/",
     title="Stratus Wolken: tiefe graue Schicht, Niesel und Nebel",
     desc="Stratus ist eine tiefe, gleichmäßig graue Wolkenschicht, die Hügel verdeckt und Niesel bringt. So erkennst du Stratus, den Bezug zu Nebel und was er bedeutet.",
     h1="Stratuswolken",
     intro="Stratus ist eine flache, graue, strukturlose Wolkenschicht dicht über dem Boden, die Wolke, die an einem trüben Morgen Hügelkuppen und hohe Gebäude verschluckt. Nebel ist einfach Stratus, der den Boden berührt.",
     facts=[("Abkürzung", "St"), ("Höhe", "Tief: Basis von Bodennähe bis etwa 0,5 km (1.500 ft)"),
            ("Besteht aus", "Wassertröpfchen"), ("Aussehen", "Gleichmäßig graue Schicht, manchmal zerrissene Fetzen"),
            ("Niederschlag", "Niesel, leichter Schneegriesel"), ("Wetter", "Trüb, feucht; löst sich oft auf, wenn es tagsüber wärmer wird")],
     body="""<h2>So erkennst du Stratus</h2>
<p>Stratus („Schicht“) ist die tiefste der Hauptwolkenarten. Er bildet eine <b>gleichmäßig graue Decke</b> mit ziemlich ebener Basis, sehr dicht über dem Boden. Achte auf:</p>
<ol class="checks">
<li><b>Tiefe Basis:</b> Hohe Gebäude, Türme oder Hügelkuppen verschwinden in der Wolke.</li>
<li><b>Keine Struktur:</b> keine Ballen, Walzen oder Lücken, nur eine flache graue Schicht.</li>
<li><b>Sonnenumriss:</b> Ist Stratus dünn, ist der Umriss der Sonne klar zu sehen, aber ohne Halo.</li>
<li><b>Niesel:</b> feine, winzige Tröpfchen statt Regentropfen.</li>
</ol>
<h2>Arten und Unterarten</h2>
<p><b>Stratus nebulosus</b> ist die glatte, strukturlose Schicht. <b>Stratus fractus</b> besteht aus zerrissenen Fetzen; treiben sie unter Regenwolken, nennt man sie oft „Scud“. Unterarten sind <b>opacus</b>, <b>translucidus</b> und <b>undulatus</b>.</p>
<h2>Wie er entsteht</h2>
<p>Stratus bildet sich, wenn die bodennahe Luft ohne viel Vertikalbewegung bis zu ihrem Taupunkt abkühlt. Häufige Ursachen sind:</p>
<ul>
<li><b>Aufsteigender Nebel:</b> An einem ruhigen Morgen wird Nebel von unten erwärmt und hebt sich zu einer Stratus-Schicht (Hochnebel).</li>
<li><b>Advektion:</b> Feuchte Luft strömt über kaltes Meer oder kaltes Land, wie an vielen Küsten.</li>
<li><b>Hangaufwind:</b> Feuchte Luft wird sanft einen Hang hinaufgeschoben.</li>
<li><b>Abkühlung durch Regen:</b> Stratus fractus bildet sich in feuchter Luft unter Nimbostratus.</li>
</ul>
<h2>Stratus und das Wetter</h2>
<p>Stratus bedeutet <b>graues, feuchtes und oft kühles</b> Wetter, aber keinen kräftigen Regen. Typisch sind Niesel, leichter Schneegriesel oder gar nichts. Morgendlicher Stratus löst sich oft bis zum späten Vormittag oder frühen Nachmittag auf, wenn die Sonne den Boden erwärmt, und bricht dabei zuerst in Stratocumulus oder Cumulus auf. Stratus an Küsten kann den ganzen Tag bleiben, besonders im späten Frühling und Frühsommer. Für die Luftfahrt ist tiefer Stratus wichtig, weil er Sicht und Wolkenuntergrenze sehr stark absenken kann.</p>
<h2>Stratus oder Nebel?</h2>
<p>Nebel und Stratus sind dieselbe Art von Wolke. Der einzige Unterschied ist, wo die Basis liegt: Berührt die Wolke den Boden und sinkt die Sicht unter 1 km, ist es Nebel; liegt die Basis über dem Boden, ist es Stratus. Fährst du einen Hügel hinauf in tiefe Wolken, wechselst du vom Stratus über dir zum Nebel um dich herum.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Nimbostratus</b> ist dunkler, dicker und bringt anhaltenden Regen oder Schnee.</li>
<li><b>Altostratus</b> liegt höher, wirkt ferner und lässt die Sonne verschwommen erscheinen.</li>
<li><b>Stratocumulus</b> hat erkennbare Ballen und Lücken.</li>
</ul>
<h2>Wann und wo du ihn siehst</h2>
<p>Stratus ist häufig an Küsten mit kühlem Meer, in Tälern nach Nebelnächten und in hügeligen Regionen mit feuchter Luft. Oft zeigt er sich an Herbst- und Wintermorgen und in der „Meeresschicht“ (Marine Layer) an Küsten im späten Frühling und Frühsommer.</p>
<h2>Foto-Tipps</h2>
<p>Am eindrucksvollsten ist Stratus, wenn er Hügel, Brücken oder Hochhäuser umhüllt. Von einem Gipfel über der Schicht bekommst du vielleicht ein „Wolkenmeer“. An flachen grauen Tagen konzentriere dich auf Silhouetten und weiches Licht. Ein Foto in Cloud Identifier unterscheidet Stratus von Altostratus und Nimbostratus und sagt dir, was zu erwarten ist.</p>""",
     faq=[("Bedeutet Stratus Regen?", "Stratus bringt höchstens Niesel, keinen richtigen Regen. Anhaltender Regen kommt aus dem dickeren Nimbostratus."),
          ("Ist Nebel eine Stratuswolke?", "Ja. Nebel ist eine stratusartige Wolke, deren Basis am Boden liegt. Hebt sich der Nebel, wird er oft zu einer tiefen Stratus-Schicht."),
          ("Wann löst sich Stratus auf?", "Morgendlicher Stratus im Binnenland löst sich oft bis zum späten Vormittag oder frühen Nachmittag auf, wenn sich der Boden erwärmt. Stratus an Küsten kann den ganzen Tag bleiben.")],
     related=["fog", "nimbostratus", "stratocumulus"]),

dict(key="cumulus", kind="k1", lang="de", path="/de/wolkenarten/cumulus/",
     title="Cumulus Wolken: Schönwetter-Quellwolken einfach erklärt",
     desc="Cumuluswolken sind weiße Quellwolken mit flacher Unterseite. Wie Cumulus entstehen, ihre Arten von humilis bis congestus und wann aus ihnen Gewitter werden.",
     h1="Cumuluswolken",
     intro="Cumulus sind die klassischen weißen Quellwolken mit flacher grauer Unterseite und runden, blumenkohlartigen Kuppen. Kleine bedeuten schönes Wetter; hohe, wachsende können zu Schauern und Gewittern werden.",
     facts=[("Abkürzung", "Cu"), ("Höhe", "Basis tief, etwa 0,5–2 km (1.500–6.500 ft); Obergrenze von 1 bis über 6 km"),
            ("Besteht aus", "Wassertröpfchen (Eis in den Kuppen hoher Exemplare)"),
            ("Aussehen", "Einzelne weiße Haufen mit flacher Basis und gewölbter Kuppe"),
            ("Niederschlag", "Keiner bei kleinem Cumulus; Schauer aus congestus"), ("Wetter", "Schön; starkes Höhenwachstum kann spätere Schauer bedeuten")],
     body="""<h2>So erkennst du Cumulus</h2>
<p>Cumulus („Haufen“) ist die Wolke, die Kinder malen. Sie ist eine <b>einzeln stehende, dichte Wolke mit scharfen Umrissen</b>, die in Hügeln, Kuppeln oder Türmen nach oben wächst. Wo die Sonne sie trifft, leuchtet sie strahlend weiß; ihre <b>Basis ist ziemlich flach und dunkler</b>. An einem typischen Tag liegen alle Unterseiten etwa gleich hoch, als säßen sie auf einem unsichtbaren Regal.</p>
<h2>Wie Cumulus entsteht</h2>
<p>Wenn die Sonne den Boden erwärmt, steigen Blasen warmer Luft auf (Thermik). Beim Aufsteigen kühlen sie ab, und in einer bestimmten Höhe kondensiert der Wasserdampf zu Tröpfchen; das ist die flache Basis. Diese Höhe, das Hebungskondensationsniveau, lässt sich aus Temperatur und Taupunkt schätzen; probier den Wolkenbasis-Rechner aus. Cumulus erscheint meist am späten Vormittag, wächst über den Nachmittag und löst sich am Abend auf, wenn die Erwärmung nachlässt.</p>
<h2>Arten: vom Schönwetter bis zum Schauer</h2>
<div class="table-scroll"><table>
<tr><th>Art</th><th>Aussehen</th><th>Wetter</th></tr>
<tr><td>Cumulus humilis</td><td>Klein, abgeflacht, breiter als hoch</td><td>Schönes Wetter</td></tr>
<tr><td>Cumulus mediocris</td><td>Mittlere Höhe, etwa so hoch wie breit</td><td>Meist schön</td></tr>
<tr><td>Cumulus congestus</td><td>Hohe, blumenkohlartige Türme</td><td>Schauer möglich; kann zu Cumulonimbus werden</td></tr>
<tr><td>Cumulus fractus</td><td>Zerrissene, zerfetzte Stücke</td><td>Entstehende oder sich auflösende Wolke oder Fetzen unter Regen</td></tr>
</table></div>
<p>Zu den Unterarten gehört <b>radiatus</b> (in Reihen angeordnet, sogenannte Wolkenstraßen). Zu den Sonderformen zählen <b>Pileus</b> (eine glatte Kappe über einer schnell wachsenden Kuppe) und <b>Arcus</b> (ein Böenkragen an der Basis, wenn Cumulus zum Gewitter wird).</p>
<h2>Cumulus und das Wetter</h2>
<p>Kleine, verstreute Cumulus humilis an einem sonnigen Tag sind ein Zeichen für schönes Wetter: Die Luft durchmischt sich, aber eine stabile Schicht darüber hält die Wolken klein. Entscheidend ist das <b>vertikale Wachstum</b>. Sind die Wolken bis zum Mittag höher als breit, mit harten, scharf umrissenen Blumenkohlkuppen (congestus), können sich Schauer entwickeln. Wirken die Kuppen faserig und breiten sich zu einem Amboss aus, ist die Wolke zum Cumulonimbus geworden, und Donner, Blitz, Starkregen oder Hagel sind möglich. Wenn du Donner hörst, geh nach drinnen.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Stratocumulus</b> bildet eine Schicht aus zusammenhängenden Ballen mit flacher Oberseite, keine einzelnen Kuppeln.</li>
<li><b>Altocumulus</b> liegt höher und hat viel kleinere Elemente.</li>
<li><b>Cumulonimbus</b> ist ein Cumulus, der zu einem ausgewachsenen Gewitter geworden ist, mit faseriger oder ambossförmiger Oberseite.</li>
</ul>
<h2>Wann und wo du sie siehst</h2>
<p>Cumulus ist über Land an warmen, sonnigen Tagen im Frühling und Sommer am häufigsten und über warmen Meeren zu jeder Zeit. An Küsten bildet er sich tagsüber oft im Landesinneren, während der Strand dank Seewind wolkenlos bleibt.</p>
<h2>Foto-Tipps</h2>
<p>Fotografiere Cumulus mit der Sonne im Rücken, damit die weißen Kuppen vor tiefem Blau leuchten, oder nutze einen Polfilter. Ein Zeitraffer zeigt, wie sie wachsen und sich auflösen. Zu den Beispielen auf dieser Seite gehört ein echtes Cumulus-Ergebnis aus Cloud Identifier; mach dein eigenes Foto und frag im Chat, ob die Wolken voraussichtlich weiter wachsen.</p>""",
     faq=[("Was bedeuten Cumuluswolken?", "Kleine, flache Cumuluswolken bedeuten schönes Wetter. Hohe, wachsende Cumulus (congestus) können Schauer bringen und später am Tag zu Gewittern werden."),
          ("Warum haben Cumuluswolken eine flache Unterseite?", "Aufsteigende Luft erreicht ihr Kondensationsniveau überall in der Gegend in etwa derselben Höhe; ab dort bildet sich die Wolke nach oben, und die Unterseiten liegen auf einer Linie."),
          ("Wie hoch sind Cumuluswolken?", "Ihre Basis liegt meist etwa 0,5 bis 2 km über dem Boden; kleine sind einige Hundert Meter dick, congestus kann 6 km oder mehr erreichen."),
          ("Regnet es aus Cumuluswolken?", "Kleine Schönwetter-Cumulus bringen keinen Regen. Cumulus congestus kann Schauer bringen, und Cumulus, der zum Cumulonimbus heranwächst, bringt Starkregen und Donner.")],
     related=["cumulonimbus", "stratocumulus", "pileus"]),

dict(key="cumulonimbus", kind="k1", lang="de", path="/de/wolkenarten/cumulonimbus/",
     title="Cumulonimbus: Gewitterwolke, Amboss und Sicherheit",
     desc="Cumulonimbus ist die Gewitterwolke: ein riesiger Turm mit Amboss, der Blitze, Starkregen, Hagel und Sturmböen bringt. So erkennst du sie und bleibst sicher.",
     h1="Cumulonimbuswolken",
     intro="Cumulonimbus ist die Königin der Wolken: eine aufgetürmte Masse, die von Bodennähe bis zur Obergrenze der Troposphäre reichen kann. Sie ist die einzige Wolke, die Blitz und Donner erzeugt, und sie kann Starkregen, Hagel und schwere Sturmböen bringen.",
     facts=[("Abkürzung", "Cb"), ("Höhe", "Basis tief (oft 0,5–2 km); Obergrenze meist 10–15 km oder höher"),
            ("Besteht aus", "Unten Wassertröpfchen, im oberen Teil Eiskristallen"),
            ("Aussehen", "Riesiger Turm, oft mit flacher, ausgebreiteter Ambossspitze"),
            ("Niederschlag", "Kräftige Schauer, Hagel, manchmal Schnee oder Graupel"), ("Wetter", "Gewitter; Schutz suchen")],
     body="""<h2>So erkennst du Cumulonimbus</h2>
<p>Cumulonimbus („Haufen-Regenwolke“) ist ein Cumulus, der so hoch gewachsen ist, dass seine Spitze zu Eis gefriert. Aus der Ferne wirkt er wie ein <b>Berg aus Wolken</b>, mit dunkler, oft zerfaserter Basis und einem oberen Teil, der faserig wird und sich ausbreitet. Stößt die Spitze an die stabile Schicht der Tropopause, flacht sie zum bekannten <b>Amboss</b> ab.</p>
<ol class="checks">
<li><b>Größe:</b> weit höher als andere Wolken, füllt oft einen großen Teil des Himmels.</li>
<li><b>Oberseite:</b> glatt, faserig oder ambossförmig, nicht scharf umrissen wie ein wachsender Cumulus.</li>
<li><b>Basis:</b> dunkel, oft mit Regenschleiern, einem Böenkragen oder einem abgesenkten Bereich.</li>
<li><b>Donner oder Blitz:</b> Hörst du Donner, ist ein Cumulonimbus in der Nähe.</li>
</ol>
<h2>Arten und Sonderformen</h2>
<p><b>Cumulonimbus calvus</b> hat eine Kuppe, die gerade ihre scharfe Blumenkohlform verliert. <b>Cumulonimbus capillatus</b> hat eine deutlich faserige, vereiste Oberseite, oft mit Amboss (<b>incus</b>). Viele Sonderformen gehören zum Cumulonimbus: <b>Mamma</b> (Beutel unter dem Amboss), <b>Arcus</b> (Böenkragen), <b>Pileus</b> (Kappe), <b>Praecipitatio</b> (Regenschleier), <b>Virga</b>, <b>Murus</b> (Wallwolke) und <b>Tuba</b> (Trichterwolke).</p>
<h2>Cumulonimbus und das Wetter</h2>
<p>Ein Cumulonimbus kann, oft in kurzer Zeit, Folgendes bringen:</p>
<ul>
<li>Blitz und Donner</li>
<li>Sehr starken Regen und Sturzfluten</li>
<li>Hagel, manchmal großkörnig</li>
<li>Plötzliche starke Böen (Ausfluss und Fallböen), oft noch vor dem Regen</li>
<li>In manchen Regionen und Lagen Tornados</li>
</ul>
<p>Ein Einzelzellengewitter dauert an einem Ort oft weniger als eine Stunde, organisierte Multizellen, Böenlinien und Superzellen können dagegen viel länger dauern und große Gebiete treffen. Mit dem Eintreffen des Gewitters wird es meist kühler und böig.</p>
<h2>Sicherheit</h2>
<p>Siehst du einen Cumulonimbus herankommen oder hörst du Donner, <b>geh in ein Gebäude oder in ein Auto mit festem Dach</b>. Blitze können mehrere Kilometer vor dem Regen einschlagen. Meide offenes Feld, Hügelkuppen, Gewässer und einzeln stehende Bäume, und warte nach dem letzten Donner noch eine Weile, bevor du wieder hinausgehst. Halte dich immer an deinen nationalen Wetterdienst und die offiziellen Warnungen; ein Wolkenfoto ersetzt sie nie.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Cumulus congestus</b> hat harte, scharf umrissene Blumenkohlkuppen. Wird die Spitze glatt oder faserig, ist es Cumulonimbus.</li>
<li><b>Nimbostratus</b> regnet ebenfalls, aber als flache Schicht mit gleichmäßigem Niederschlag und meist ohne Donner.</li>
</ul>
<h2>Wann und wo du sie siehst</h2>
<p>Cumulonimbus ist am häufigsten an heißen, schwülen Sommernachmittagen über Land, in den Tropen das ganze Jahr über und an Kaltfronten zu jeder Jahreszeit. Am besten siehst du ihn aus 30 bis 100 km Entfernung, wo der ganze Turm samt Amboss zu sehen ist.</p>
<h2>Foto-Tipps</h2>
<p>Fotografiere Gewitter aus sicherer Entfernung, am besten, wenn sie sich von dir wegbewegen. Ein Weitwinkel erfasst den Amboss, ein Zeitraffer zeigt das explosive Wachstum. Bring dich nie für ein Foto in Gefahr. Hinterher kann Cloud Identifier bestätigen, ob dein Foto einen Cumulonimbus oder einen hohen Cumulus zeigt, und du kannst nach den Sonderformen fragen, die du eingefangen hast.</p>""",
     faq=[("Welches Wetter bringt eine Cumulonimbuswolke?", "Gewitter: Blitze, Starkregen, böigen Wind und manchmal Hagel. Unwetter können schwere Sturmböen, großen Hagel, Sturzfluten oder Tornados bringen."),
          ("Warum haben Cumulonimbuswolken einen Amboss?", "Die aufsteigende Luft erreicht eine stabile Schicht nahe der Tropopause und kann nicht weiter steigen, also breitet sie sich seitlich aus und bildet einen flachen, vereisten Amboss."),
          ("Wie hoch können Cumulonimbuswolken werden?", "Meist 10 bis 15 km, bei kräftigen tropischen Gewittern bis etwa 18 km oder mehr."),
          ("Wie weit entfernt von einem Gewitter kann der Blitz einschlagen?", "Blitze können deutlich über 10 km vom Gewitter entfernt einschlagen. Hörst du Donner, bist du nah genug, um getroffen zu werden; such Schutz.")],
     related=["storm-clouds", "shelf-cloud", "mammatus"]),
]

# ---------------------------------------------------------------- k2: besondere Wolken
PAGES += [
dict(key="mammatus", kind="k2", lang="de", path="/de/besondere-wolken/mammatus/",
     title="Mammatus Wolken: Bedeutung, Entstehung und Gefahr",
     desc="Mammatus sind beutelartige Wölbungen unter einer Wolke, oft unter einem Gewitteramboss. Was Mammatus bedeuten, wie sie entstehen und ob sie Gefahr anzeigen.",
     h1="Mammatuswolken",
     intro="Mammatus sind runde Beutel, die an der Unterseite einer Wolke hängen, wie ein umgedrehter Eierkarton. Sie wirken bedrohlich und zeigen sich oft in der Nähe von Gewittern, sind selbst aber nicht gefährlich.",
     facts=[("Offizieller Name", "Mamma (eine Sonderform)"), ("Vorkommen", "Meist an Cumulonimbus-Ambossen; auch an Altocumulus, Altostratus, Cirrus, Stratocumulus"),
            ("Aussehen", "Glatte, runde Beutel, die unter einer Wolkenbasis hängen"),
            ("Dauer", "Meist 10–30 Minuten pro Beutelfeld"), ("Wetter", "Oft in der Nähe oder nach Gewittern")],
     body="""<h2>Was Mammatuswolken sind</h2>
<p>Mammatus (offiziell <b>Mamma</b>, lateinisch für „Euter“ oder „Brust“) ist keine eigene Wolkenart. In der WMO-Klassifikation ist es eine <b>Sonderform</b>: ein Muster an der Unterseite einer anderen Wolke. Die Beutel können glatt oder knollig sein, einige Hundert Meter bis über einen Kilometer groß, und einen großen Teil des Himmels bedecken.</p>
<h2>So erkennst du sie</h2>
<ul>
<li>Runde, durchhängende Wölbungen, die <b>nach unten</b> von einer Wolkenbasis hängen</li>
<li>Oft unter dem ausgebreiteten <b>Amboss</b> eines Cumulonimbus, vor oder hinter dem Gewitterkern</li>
<li>Am eindrucksvollsten bei seitlichem Licht einer tief stehenden Sonne, wenn sie orange oder rosa leuchten</li>
</ul>
<h2>Wie Mammatus entstehen</h2>
<p>Die meisten Wolken bilden sich in aufsteigender Luft. Mammatus entstehen dort, wo wolkenhaltige Luft <b>absinkt</b>. Unter einem Gewitteramboss kühlt Luft voller Eiskristalle und Tröpfchen ab, weil die Teilchen in die trockenere Luft darunter verdunsten und sublimieren. Diese abgekühlte, schwere Luft sinkt in Taschen ab, nimmt Wolke mit nach unten und formt die Beutel. Über die genaue Mischung der Vorgänge, darunter Verdunstungskühlung, Absinken schwererer Luft und Wellenbewegungen, wird in der Forschung noch diskutiert, doch absinkende, abkühlende Luft steht im Mittelpunkt.</p>
<h2>Was bedeuten Mammatuswolken?</h2>
<p>Mammatus sind selbst keine Gewitter und erzeugen weder Tornados noch Hagel oder Blitze. Weil sie sich aber meist an den Ambossen kräftiger Gewitter bilden, zeigen sie dir, dass <b>ein großes Gewitter in der Nähe ist oder war</b>. Sie können erscheinen, bevor das Gewitter eintrifft, wenn sich der Amboss vor ihm ausbreitet, oder nachdem es durchgezogen ist. Siehst du Mammatus und dazu einen dunkler werdenden Himmel im Westen, hörst Donner oder spürst böigen Wind, behandle es wie ein Gewitter und such Schutz. Ist das Gewitter eindeutig abgezogen, sind sie einfach ein spektakulärer Anblick.</p>
<p>Mammatus können auch an Altostratus, Altocumulus, Stratocumulus oder Cirrus hängen und gelegentlich an Vulkanaschewolken. Dann sind sie meist flacher und haben nichts mit Gewittern zu tun.</p>
<h2>Sind Mammatuswolken gefährlich?</h2>
<p>Die Beutel selbst sind harmlos. Für Flugzeuge kann der Bereich um sie herum turbulent sein, ein Grund, warum Piloten Gewitterambosse meiden. Für Menschen am Boden geht die Gefahr vom zugehörigen Gewitter aus. Halte dich an die offiziellen Warnungen.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Asperitas</b> zeigt wellige, chaotische Wogen an der Wolkenbasis, keine einzeln hängenden Beutel.</li>
<li><b>Cumulus fractus oder „Scud“</b> sind zerrissene Fetzen, die unter einer Wolke treiben, keine glatten Wölbungen, die an ihr hängen.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Die besten Mammatus-Fotos entstehen kurz vor Sonnenuntergang, wenn tief stehende Sonne unter den Amboss scheint und die Beutel seitlich anstrahlt. Nutze ein Weitwinkelobjektiv und nimm die Landschaft als Maßstab mit. Mach ein Foto in Cloud Identifier, um zu prüfen, an welcher Wolke die Mammatus hängen, und frag im Chat, was sie über das Gewitter verraten.</p>""",
     faq=[("Was bedeuten Mammatuswolken?", "Meist, dass ein kräftiges Gewitter in der Nähe ist oder war, denn sie bilden sich am häufigsten unter Cumulonimbus-Ambossen. Selbst sind sie kein Gewitter."),
          ("Sind Mammatuswolken ein Zeichen für einen Tornado?", "Nein. Sie können in der Nähe schwerer Gewitter auftreten, die Tornados bilden, verursachen oder kündigen aber keine Tornados an."),
          ("Wie lange halten Mammatuswolken?", "Einzelne Beutel verändern sich innerhalb von Minuten; ein Mammatus-Feld hält typischerweise 10 bis 30 Minuten.")],
     related=["cumulonimbus", "storm-clouds", "asperitas"]),

dict(key="lenticular", kind="k2", lang="de", path="/de/besondere-wolken/lenticularis/",
     title="Lentikulariswolken: Bedeutung und Entstehung der Linsenwolke",
     desc="Lentikulariswolken sind glatte, linsen- oder UFO-förmige Wolken nahe Bergen. Was Linsenwolken bedeuten, wie Leewellen sie bilden und warum sie stillstehen.",
     h1="Lentikulariswolken",
     intro="Lentikulariswolken sind glatte, linsen- oder untertassenförmige Wolken, die fast reglos am Himmel stehen, oft in Bergnähe. Manchmal werden sie für UFOs gehalten, und sie machen unsichtbare Wellen im Wind sichtbar.",
     facts=[("Offizieller Name", "Art lenticularis (Altocumulus, Cirrocumulus, Stratocumulus)"), ("Höhe", "Meist mittelhoch; auch tief oder hoch"),
            ("Aussehen", "Glatte Linsen-, Mandel- oder Untertassenformen, manchmal gestapelt"),
            ("Entsteht in", "Leewellen windabwärts von Hügeln und Gebirgen"), ("Wetter", "Starker Höhenwind; Turbulenz; manchmal zunehmende Feuchte")],
     body="""<h2>Was Lentikulariswolken sind</h2>
<p>In der WMO-Klassifikation ist lentikular eine <b>Art</b> namens lenticularis. Sie tritt meist als <b>Altocumulus lenticularis</b> auf (die klassische „fliegende Untertasse“ in mittlerer Höhe), aber auch als Stratocumulus oder Cirrocumulus lenticularis. Der Name kommt vom lateinischen <i>lenticula</i>, Linse, wegen ihrer Form; im Deutschen heißen sie deshalb auch Linsenwolken. Im Alpenraum sind sie als Föhnfische bekannt.</p>
<h2>So erkennst du sie</h2>
<ul>
<li>Sehr <b>glatte Umrisse</b>, oft mit scharfen Kanten</li>
<li>Linsen-, Mandel-, Zigarren- oder Untertassenformen, manchmal <b>gestapelt</b> wie ein Tellerstapel</li>
<li>Sie <b>bleiben an Ort und Stelle</b>, während der Wind durch sie hindurchweht</li>
<li>Oft in Reihen windabwärts eines Gebirges oder als Kappe über einem Gipfel</li>
<li>Irisierende Farben an den Rändern sind häufig</li>
</ul>
<h2>Wie Lentikulariswolken entstehen</h2>
<p>Weht starker, gleichmäßiger Wind über einen Berg oder Hügel, wird die Luft angehoben und sinkt auf der anderen Seite wieder ab. Dadurch entsteht windabwärts eine Folge von Wellen, wie die Kräuselungen hinter einem Stein im Bach. Man nennt sie <b>Leewellen</b> oder Gebirgswellen. Wo feuchte Luft in einem Wellenberg aufsteigt, kühlt sie ab und kondensiert zu Wolke; wo sie wieder absinkt, verdunstet die Wolke. Die Luft bewegt sich weiter, doch das Wellenmuster bleibt an das Gelände gebunden, deshalb scheint die Wolke stillzustehen. Mehrere feuchte Schichten in verschiedenen Höhen ergeben einen Stapel aus Linsen.</p>
<p>Eine Wolke, die direkt auf einem Gipfel sitzt, heißt <b>Kappenwolke</b>; die Wolken im Wellenmuster dahinter sind Wellenwolken. Unter starken Wellen kann sich weiter unten eine turbulente <b>Rotorwolke</b> bilden.</p>
<h2>Was bedeuten Lentikulariswolken?</h2>
<p>Lentikulariswolken zeigen dir, dass in ihrer Höhe <b>starker Wind</b> über das Bergland weht und die Luft stabil ist und eine feuchte Schicht enthält. Für Menschen unten im Tal sind sie meist harmlos, sie können aber bedeuten:</p>
<ul>
<li><b>Turbulenz</b> für Flugzeuge, vor allem unter den Wellen im Rotorbereich. Segelflieger nutzen dieselben Wellen, um Höhe zu gewinnen.</li>
<li><b>Windige Verhältnisse</b> auf Gipfeln und Graten, wichtig für Wanderer und Bergsteiger.</li>
<li>In manchen Gebirgsregionen zunehmende Feuchte vor einem Wettersystem. Werden die Linsen dichter und sinken ab, kann sich das Wetter später verschlechtern, das ist aber regional unterschiedlich.</li>
</ul>
<h2>Wo du sie siehst</h2>
<p>Lentikulariswolken sind häufig in der Nähe großer Berge und Gebirgszüge: Rocky Mountains und Sierra Nevada, Anden, Alpen, die Neuseeländischen Alpen, Vulkane wie der Fuji und der Mount Rainier, und bei starkem Wind auch hinter kleineren Hügeln. Sie können zu jeder Jahreszeit auftreten.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Gewöhnlicher Altocumulus</b> besteht aus vielen kleinen Wölkchen und treibt mit dem Wind.</li>
<li><b>Pileus</b> ist eine glatte Kappe auf einem wachsenden Cumulus, nicht an einen Berg gebunden.</li>
<li><b>Kondensstreifen</b> sind lange, gerade Linien.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Flaches Licht bei Sonnenauf- und -untergang betont die glatten Flächen und die Farben. Nimm den Berg mit ins Bild, um zu zeigen, wie die Wolke an das Gelände gebunden ist. Ein Zeitraffer zeigt, wie die Wolke stillsteht, während andere vorbeijagen. Cloud Identifier kann eine Lentikulariswolke bestätigen und dir sagen, zu welcher Gattung sie gehört.</p>""",
     faq=[("Was bedeuten Lentikulariswolken?", "Sie zeigen starken Wind über Hügeln oder Bergen in einer stabilen, feuchten Schicht. Oft bedeuten sie Turbulenz in der Höhe und windige Verhältnisse im Bergland."),
          ("Warum bewegen sich Lentikulariswolken nicht?", "Die Luft strömt durch sie hindurch, doch die Leewelle, die sie erzeugt, ist an das Gelände gebunden; auf der Luvseite bildet sich ständig neue Wolke, auf der Leeseite verdunstet sie."),
          ("Sind Lentikulariswolken gefährlich?", "Am Boden nicht, aber sie deuten auf Turbulenz für Flugzeuge und starken Wind für Bergsteiger und Wanderer auf Graten und Gipfeln hin.")],
     related=["altocumulus", "pileus", "kelvin-helmholtz"]),

dict(key="shelf-cloud", kind="k2", lang="de", path="/de/besondere-wolken/boeenkragen/",
     title="Böenkragen (Shelf Cloud): Bedeutung und was du tun solltest",
     desc="Ein Böenkragen ist eine tiefe, keilförmige Wolke vor einem Gewitter. Was er bedeutet, wie er sich von einer Wallwolke unterscheidet, und Sicherheitstipps.",
     h1="Böenkragen",
     intro="Ein Böenkragen (englisch Shelf Cloud) ist eine lange, tiefe, keilförmige Wolke an der Vorderkante eines Gewitters oder einer Böenlinie. Er markiert die Böenfront, und starker Wind und Starkregen folgen meist innerhalb weniger Minuten.",
     facts=[("Offizieller Name", "Arcus (eine Sonderform)"), ("Vorkommen", "Cumulonimbus, manchmal große Cumulus"),
            ("Höhe", "Tief, an der Gewitterbasis"), ("Aussehen", "Dunkles, geschichtetes, keil- oder regalförmiges Band"),
            ("Wetter", "Plötzliche Böen, Temperatursturz, Starkregen, Blitze")],
     body="""<h2>Was ein Böenkragen ist</h2>
<p>In der WMO-Klassifikation ist der Böenkragen eine Form des <b>Arcus</b>, einer Sonderform des Cumulonimbus (gelegentlich auch des Cumulus). Er entsteht an der <b>Böenfront</b>, der Grenze, an der kalte Luft, die aus einem Gewitter herausströmt, sich unter die warme, feuchte Luft davor schiebt. Die warme Luft wird angehoben und kondensiert zu einem langen, tiefen Wolkenwulst, der scheinbar auf dich zurollt.</p>
<h2>So erkennst du ihn</h2>
<ol class="checks">
<li><b>Lage:</b> an der Vorderkante des Gewitters, vor dem starken Regen.</li>
<li><b>Form:</b> ein Keil oder Regalbrett, oben glatt oder geschichtet, darunter oft zerfasert und turbulent.</li>
<li><b>Länge:</b> Entlang einer Böenlinie kann er sich über den ganzen Horizont ziehen.</li>
<li><b>Farbe:</b> dunkelgrau bis blauschwarz, manchmal mit hellerer, geschichteter Oberseite.</li>
</ol>
<h2>Was er bedeutet</h2>
<p>Ein Böenkragen bedeutet, dass die kalte Ausflussluft eines Gewitters gleich bei dir ankommt. Zieht er über dich hinweg, rechne mit <b>einer plötzlichen Windböe</b>, manchmal stark genug für Schäden, einem spürbaren <b>Temperatursturz</b> und dann <b>Starkregen</b>, oft mit Blitzen und manchmal Hagel. Für Böenlinien mit eindrucksvollem Böenkragen werden oft Unwetterwarnungen ausgegeben, weil ihre Winde Schäden anrichten können.</p>
<h2>Sicherheit</h2>
<p>Siehst du einen Böenkragen herankommen, <b>geh sofort nach drinnen</b> oder in ein Auto mit festem Dach. Sichere lose Gegenstände und halte Abstand zu Bäumen und Gewässern. Warte nicht, bis der Regen einsetzt: Die stärksten Böen kommen oft genau mit der Böenfront, und Blitze können vor dem Regen einschlagen. Halte dich an deinen nationalen Wetterdienst und die offiziellen Warnungen.</p>
<h2>Böenkragen oder Wallwolke?</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Böenkragen</th><th>Wallwolke</th></tr>
<tr><td>Lage</td><td>Vorderkante des Gewitters</td><td>Unter dem Hauptaufwind, meist am hinteren Rand des Regengebiets</td></tr>
<tr><td>Luftbewegung</td><td>Ausfluss: Luft strömt aus dem Gewitter</td><td>Einströmung: Luft strömt in das Gewitter</td></tr>
<tr><td>Form</td><td>Lang, keilförmig, abfallend</td><td>Einzelner, abgesenkter Block unter der Basis</td></tr>
<tr><td>Rotation</td><td>Meist keine anhaltende Rotation</td><td>Kann rotieren; kann Tornados vorausgehen</td></tr>
</table></div>
<p>Eine rotierende Wallwolke ist ein Zeichen für eine möglicherweise tornadische Superzelle; ein Böenkragen ist das in der Regel nicht, doch beide gehören zu gefährlichen Gewittern.</p>
<h2>Wann und wo du ihn siehst</h2>
<p>Böenkragen sind am häufigsten bei Gewittern und Böenlinien in der warmen Jahreszeit, oft entlang von Kaltfronten, können aber überall auftreten, wo Gewitter starken Ausfluss erzeugen. Flaches Land und Küsten bieten die beste Sicht.</p>
<h2>Weitere Verwechslungen</h2>
<ul>
<li><b>Rollwolke</b> (volutus) ist eine separate Wolkenwalze, die von der Gewitterbasis gelöst ist und waagerecht zu rollen scheint.</li>
<li><b>Tiefer Stratocumulus</b> kann dunkel wirken, hängt aber an keinem Gewitter und kommt ohne Donner.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Böenkragen gehören zu den meistfotografierten Gewittererscheinungen, ziehen aber schnell. Fotografiere aus einem Unterstand oder von einem sicheren Ort mit Fluchtweg, nutze ein Weitwinkel und geh, bevor die Böenfront eintrifft. Hinterher hilft dir ein Foto in Cloud Identifier, zu bestätigen, was du gesehen hast, und im Chat mehr darüber zu erfahren.</p>""",
     faq=[("Was bedeutet ein Böenkragen?", "Er bedeutet, dass die Böenfront eines Gewitters naht: Plötzliche starke Winde, ein Temperatursturz und Starkregen folgen meist innerhalb weniger Minuten."),
          ("Ist ein Böenkragen ein Tornado?", "Nein. Böenkragen zeigen Ausfluss, keine Rotation. Trotzdem können sie mit schweren geradlinigen Sturmböen kommen, such also Schutz."),
          ("Was ist der Unterschied zwischen Böenkragen und Wallwolke?", "Ein Böenkragen ist ein langer Keil an der Vorderkante eines Gewitters; eine Wallwolke ist ein abgesenkter, manchmal rotierender Block unter dem Aufwind des Gewitters.")],
     related=["cumulonimbus", "storm-clouds", "mammatus"]),

dict(key="contrails", kind="k2", lang="de", path="/de/besondere-wolken/kondensstreifen/",
     title="Kondensstreifen: Warum Flugzeuge Streifen ziehen",
     desc="Kondensstreifen sind Wolken aus Flugzeugabgasen in kalter Luft. Warum manche sofort verschwinden andere sich ausbreiten und was sie übers Wetter sagen.",
     h1="Kondensstreifen",
     intro="Kondensstreifen sind linienförmige Wolken, die hinter Flugzeugen entstehen. Ob sie in Sekunden verschwinden oder sich über den Himmel ausbreiten, verrät dir, wie feucht die Luft in großer Höhe ist.",
     facts=[("Offizieller Name", "Cirrus homogenitus (vom Flugzeug erzeugte Wolke)"), ("Höhe", "Reiseflughöhe, typischerweise etwa 8–12 km (26.000–40.000 ft)"),
            ("Besteht aus", "Eiskristallen"), ("Aussehen", "Gerade weiße Linien, die sich manchmal zu Flächen ausbreiten"),
            ("Wetter", "Langlebige, sich ausbreitende Streifen bedeuten feuchte Höhenluft")],
     body="""<h2>Was Kondensstreifen sind</h2>
<p>Flugzeugtriebwerke verbrennen Treibstoff und stoßen heiße, feuchte Abgase mit Wasserdampf und winzigen Partikeln aus. In Reiseflughöhe ist die Luft extrem kalt, oft unter etwa −40 °C, sodass der Wasserdampf rasch an den Partikeln kondensiert und gefriert und eine Spur aus Eiskristallen bildet. Die Ausgabe 2017 des Internationalen Wolkenatlas der WMO führt sie als <b>homogenitus</b>-Wolken, also vom Menschen verursachte Wolken; ein langlebiger Kondensstreifen ist Cirrus homogenitus.</p>
<h2>Warum manche verschwinden und andere bleiben</h2>
<ul>
<li><b>Kurzlebige Kondensstreifen</b> verschwinden innerhalb von Sekunden oder einer Minute. Die Luft um sie herum ist trocken, die Eiskristalle sublimieren schnell.</li>
<li><b>Langlebige Kondensstreifen</b> bleiben viele Minuten oder Stunden. Die Luft ist nahezu eisgesättigt, sodass die Kristalle überdauern.</li>
<li><b>Sich ausbreitende Kondensstreifen</b> verbreitern sich zu cirrusartigen Flächen. Die Höhenluft ist feucht genug, dass Eis wachsen kann, und Windscherung zieht sie auseinander. Werden sie zu Cirrus, der nicht mehr wie eine Spur aussieht, nennt der Wolkenatlas sie Cirrus homomutatus.</li>
</ul>
<h2>Was Kondensstreifen über das Wetter sagen</h2>
<p>Kondensstreifen gewähren einen nützlichen Blick auf die Feuchte in großer Höhe. Hinterlassen Flugzeuge langlebige, sich ausbreitende Streifen, ist die obere Atmosphäre feucht, was vorkommen kann, wenn sich ein Frontensystem nähert. Verschwinden die Streifen schnell, ist die Höhenluft trocken, was oft zu beständigem Wetter passt. Das ist nur ein Hinweis: Ob und wann Regen kommt, hängt von viel mehr ab als von einer einzelnen Beobachtung.</p>
<h2>So erkennst du Kondensstreifen</h2>
<ol class="checks">
<li><b>Gerade Linien,</b> die sich nahe viel beflogener Routen oft wie ein Gitter kreuzen.</li>
<li><b>Ein Flugzeug</b> an der Spitze, oder eine Spur, die aus dem Nichts beginnt und abrupt endet.</li>
<li><b>Lücken</b> direkt hinter den Triebwerken, wo das Abgas noch nicht genug abgekühlt ist, um zu kondensieren.</li>
<li><b>Spätere Stadien</b> zeigen beim Zerfall manchmal kleine Klumpen oder „Schlaufen“ entlang der Spur.</li>
</ol>
<h2>Dissipationsstreifen und andere Effekte</h2>
<p>Manchmal hinterlässt ein Flugzeug, das durch eine dünne Wolkenschicht fliegt, stattdessen eine <b>klare Schneise</b>, einen sogenannten Dissipationsstreifen. Flugzeuge, die durch unterkühlte Wolken steigen oder sinken, können auch Löcher hineinstanzen, sodass ein Fallstreifenloch („Hole-Punch-Wolke“) entsteht.</p>
<h2>Kondensstreifen und Klima</h2>
<p>Langlebige Kondensstreifen und Kondensstreifen-Cirren halten einen Teil der abgehenden Wärme zurück, besonders nachts, und die Forschung untersucht sie als Teil der Klimawirkung des Luftverkehrs. Einige Fluggesellschaften und Flugsicherungsprojekte testen Routen, die die feuchten Schichten meiden, in denen langlebige Kondensstreifen entstehen.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Natürlicher Cirrus</b> bildet Streifen und Haken, keine perfekt geraden Linien, und folgt keinen Flugrouten.</li>
<li><b>Cirrostratus</b> ist ein gleichmäßiger Schleier; alte, ausgebreitete Kondensstreifen können in ihn übergehen.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Kondensstreifen im Licht der untergehenden Sonne leuchten golden und rosa, während der Boden schon dunkel ist. Ein Teleobjektiv kann das Flugzeug selbst einfangen. Nicht sicher, ob ein Streifen ein Kondensstreifen oder natürlicher Cirrus ist? Frag Cloud Identifier mit einem Foto.</p>""",
     faq=[("Warum ziehen manche Flugzeuge Streifen und andere nicht?", "Das hängt von der Luft ab, durch die das Flugzeug fliegt. In sehr kalter, feuchter Luft bilden die Abgase dauerhafte Eiswolken; in trockener Luft verdunstet jede Spur innerhalb von Sekunden."),
          ("Bedeuten Kondensstreifen, dass Regen kommt?", "Langlebige, sich ausbreitende Kondensstreifen zeigen feuchte Höhenluft, was vor einer Front vorkommen kann. Das ist ein schwacher Hinweis, keine Vorhersage."),
          ("Sind Kondensstreifen Wolken?", "Ja. Es sind von Flugzeugen erzeugte Eiswolken. Die WMO führt sie als homogenitus, also vom Menschen verursachte Wolken.")],
     related=["cirrus", "cirrostratus", "clouds-and-weather-forecast"]),

dict(key="fog", kind="k2", lang="de", path="/de/besondere-wolken/nebel/",
     title="Nebel: Nebelarten, Entstehung und wann er sich auflöst",
     desc="Nebel ist eine Wolke am Boden. Strahlungs-, Advektions-, Hang- und Dampfnebel: wie sie entstehen, wann sie sich auflösen und wie du im Nebel sicher fährst.",
     h1="Nebel",
     intro="Nebel ist eine Wolke, die den Boden berührt: winzige Wassertröpfchen in der Luft, die die Sicht unter 1 km senken. Er entsteht, wenn bodennahe Luft bis zum Taupunkt abkühlt oder genug zusätzliche Feuchte aufnimmt.",
     facts=[("Offizielle Definition", "Sichtweite unter 1 km durch schwebende Tröpfchen"), ("Wolkenart", "Stratus am Boden"),
            ("Dunst", "Dasselbe, aber Sichtweite 1 km oder mehr"), ("Typische Zeiten", "Klare, windstille Nächte und frühe Morgen; kalte Meere"),
            ("Wetter", "Ruhig, feucht; löst sich oft bis zum späten Vormittag auf")],
     body="""<h2>Was Nebel ist</h2>
<p>Nebel besteht aus denselben winzigen Tröpfchen wie eine Stratuswolke. Der Unterschied ist nur, dass seine Basis am Boden liegt. Meteorologen sprechen von <b>Nebel</b>, wenn die Sichtweite unter 1 km liegt, und von <b>feuchtem Dunst</b>, wenn die Luft von Tröpfchen trüb ist, die Sicht aber 1 km oder mehr beträgt. Nebel entsteht, wenn Luft bis zu ihrem Taupunkt abgekühlt wird oder so viel Feuchte hinzukommt, dass sie gesättigt ist.</p>
<h2>Nebelarten</h2>
<div class="table-scroll"><table>
<tr><th>Art</th><th>Entstehung</th><th>Typischer Ort und Zeitpunkt</th></tr>
<tr><td>Strahlungsnebel</td><td>Der Boden verliert in einer klaren, windstillen Nacht Wärme und kühlt die Luft darüber ab</td><td>Täler und Niederungen, Herbst- und Wintermorgen</td></tr>
<tr><td>Advektionsnebel</td><td>Warme, feuchte Luft strömt über eine kalte Oberfläche</td><td>Küsten mit kalten Strömungen, kalte Meere, schneebedeckter Boden</td></tr>
<tr><td>Hangnebel</td><td>Feuchte Luft wird einen Hang hinaufgeschoben und kühlt beim Aufsteigen ab</td><td>Vorgebirge und Berghänge</td></tr>
<tr><td>Dampf- (Verdunstungs-)nebel</td><td>Kalte Luft strömt über viel wärmeres Wasser</td><td>Seen und Flüsse an kalten Morgen, „Seerauch“</td></tr>
<tr><td>Frontnebel</td><td>Regen fällt in kalte Luft und sättigt sie</td><td>Vor Warmfronten</td></tr>
<tr><td>Gefrierender Nebel</td><td>Nebeltröpfchen unter 0 °C gefrieren bei Kontakt</td><td>Winter; bildet Raureif an Bäumen und Oberflächen</td></tr>
</table></div>
<h2>Wann löst sich Nebel auf?</h2>
<p>Strahlungsnebel <b>löst sich meist im Lauf des Vormittags auf</b>, wenn die Sonne den Boden erwärmt: Der Nebel dünnt von den Rändern her aus, hebt sich zu einer tiefen Stratusschicht (Hochnebel) und bricht dann in Stratocumulus oder Cumulus auf. Im Winter, bei schwacher Sonne und kräftiger Inversion, kann Nebel den ganzen Tag bleiben. Advektionsnebel hängt von Wind und Meerestemperatur ab, deshalb kann Küstennebel tagelang liegen oder mit dem Seewind herein- und wieder hinausziehen.</p>
<h2>Was Nebel über das Wetter sagt</h2>
<p>Strahlungsnebel bildet sich bei klarem Himmel und schwachem Wind, was meist Hochdruck bedeutet; hat er sich aufgelöst, wird der Tag oft schön. Die alte Regel „Wenn der Nebel fällt, wird das Wetter schön“ spiegelt das wider. Nebel, der mit Regen oder Niesel kommt, hängt dagegen eher mit einer Front zusammen. Das sind Hinweise, keine Vorhersagen.</p>
<h2>Sicherheit</h2>
<p>Nebel ist eine echte Gefahr auf Straßen, auf See und in der Luft. Fahr im Nebel langsamer, nutz Abblendlicht und, wo erlaubt, Nebelscheinwerfer, vergrößere den Abstand und vermeide abruptes Bremsen. Gefrierender Nebel kann Straßen glatt machen. Beachte offizielle Nebelwarnungen und Verkehrsmeldungen.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Trockener Dunst</b> entsteht durch trockene Partikel wie Staub oder Abgase; die Luft ist nicht feucht, und der Himmel wirkt bräunlich oder bläulich.</li>
<li><b>Tiefer Stratus</b> ist dieselbe Wolke, nur mit der Basis über dem Boden.</li>
<li><b>Rauch</b> riecht und hat oft einen gelblichen oder bräunlichen Stich.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Nebel liefert einige der stimmungsvollsten Fotos. Sei früh unterwegs, fotografiere von oberhalb eines Tals ein „Nebelmeer“ oder mitten im Nebel Sonnenstrahlen zwischen Bäumen. Belichte etwas heller, als die Kamera vorschlägt, damit der Nebel weiß bleibt. Ein Foto in Cloud Identifier kann Nebel von tiefem Stratus unterscheiden und erklären, wie er entstanden ist.</p>""",
     faq=[("Was ist der Unterschied zwischen Nebel und Dunst?", "Beides sind schwebende Wassertröpfchen. Es ist Nebel, wenn die Sichtweite unter 1 km liegt, und feuchter Dunst, wenn sie 1 km oder mehr beträgt."),
          ("Ist Nebel eine Wolke?", "Ja. Nebel ist eine stratusartige Wolke, deren Basis auf dem Boden liegt."),
          ("Warum entsteht Nebel nachts?", "In klaren, windstillen Nächten verliert der Boden Wärme und kühlt die Luft direkt darüber ab. Kühlt die Luft bis zum Taupunkt ab, kondensieren Tröpfchen, und es bildet sich Nebel."),
          ("Wann löst sich Morgennebel auf?", "Meist bis zum späten Vormittag, wenn die Sonne den Boden erwärmt. Im Winter kann er unter einer kräftigen Inversion den ganzen Tag bleiben.")],
     related=["stratus", "stratocumulus", "clouds-and-weather-forecast"]),
]

PAGES += [
dict(key="noctilucent", kind="k2", lang="de", path="/de/besondere-wolken/leuchtende-nachtwolken/",
     title="Leuchtende Nachtwolken: wann und wo du sie siehst",
     desc="Leuchtende Nachtwolken sind die höchsten Wolken der Erde und schimmern in Sommernächten blau. Was sie sind, wann und wo du sie siehst, wie du sie fotografierst.",
     h1="Leuchtende Nachtwolken",
     intro="Leuchtende Nachtwolken sind die höchsten Wolken der Erdatmosphäre, rund 80 km hoch. In Sommernächten schimmern sie silbrig-blau am Dämmerungshimmel, lange nachdem die Sonne untergegangen ist.",
     facts=[("Auch genannt", "Polare mesosphärische Wolken"), ("Höhe", "Etwa 76–85 km, in der Mesosphäre"),
            ("Besteht aus", "Winzigen Eiskristallen"), ("Aussehen", "Elektrisch blaue oder silbrige Schleier, Bänder und Wellen in der Dämmerung"),
            ("Saison", "Etwa Ende Mai bis Anfang August (Norden); Ende Nov. bis Feb. (Süden)"), ("Breitengrad", "Meist etwa 50–70°")],
     body="""<h2>Was leuchtende Nachtwolken sind</h2>
<p>Alle Wolken der zehn Hauptarten bilden sich in der Troposphäre, der untersten Schicht der Atmosphäre, unterhalb von etwa 12 bis 18 km. Leuchtende Nachtwolken sind anders: Sie entstehen in der <b>Mesosphäre</b>, rund 80 km über dem Boden, nahe am Rand des Weltraums. Sie bestehen aus extrem kleinen Eiskristallen, die sich an Staub bilden, möglicherweise auch an Meteorstaub, im kältesten Teil der Atmosphäre, wo die Temperatur im Sommer unter etwa −130 °C fallen kann. Aus dem All betrachtet heißen sie polare mesosphärische Wolken.</p>
<h2>Warum sie nachts leuchten</h2>
<p>Leuchtende Nachtwolken sind zu dünn, um sie bei Tag zu sehen. Steht die Sonne nach Sonnenuntergang etwa 6 bis 16 Grad unter dem Horizont, liegt die untere Atmosphäre im Schatten, diese sehr hohen Wolken werden aber noch von der Sonne beleuchtet. Dann leuchten sie vor dem dunkleren Dämmerungshimmel. Deshalb siehst du sie am nördlichen (Nordhalbkugel) bzw. südlichen (Südhalbkugel) Himmel, in den Stunden nach Sonnenuntergang oder vor Sonnenaufgang.</p>
<h2>So erkennst du sie</h2>
<ol class="checks">
<li><b>Zeit:</b> tiefe Dämmerung, oft 1 bis 2 Stunden nach Sonnenuntergang oder vor Sonnenaufgang.</li>
<li><b>Richtung:</b> tief über dem polwärtigen Horizont, wo die Sonne unter dem Horizont steht.</li>
<li><b>Farbe:</b> elektrisch blau, silbrig oder weiß, nahe dem Horizont manchmal mit goldenen Rändern.</li>
<li><b>Struktur:</b> feine Bänder, Fischgrätmuster, Rippen und Wirbel.</li>
<li><b>Beleuchtung:</b> Sie bleiben hell, während tiefere Wolken als dunkle Silhouetten erscheinen.</li>
</ol>
<h2>Wann und wo du sie siehst</h2>
<p>Auf der Nordhalbkugel dauert die Saison etwa von Ende Mai bis Anfang August, mit dem Höhepunkt um die Sommersonnenwende. Auf der Südhalbkugel reicht sie etwa von Ende November bis Februar. Am besten sind Breiten von etwa 50° bis 70°: große Teile Kanadas, der Norden der USA, Großbritannien, Skandinavien, Nordeuropa und Russland sowie der äußerste Süden Südamerikas. In manchen Jahren wurden Erscheinungen auch in niedrigeren Breiten gemeldet. Weiter zu den Polen hin ist der Sommerhimmel zu hell, als dass sie sich abheben.</p>
<h2>Beeinflussen sie das Wetter?</h2>
<p>Nein. Leuchtende Nachtwolken liegen weit über dem Wettergeschehen und verraten nichts über Regen oder Gewitter. Die Forschung untersucht sie, weil sie empfindlich auf Temperatur und Wasserdampf in der oberen Atmosphäre reagieren. Beobachtungen deuten darauf hin, dass sie seit ihrer ersten Beschreibung 1885 häufiger und heller geworden sind, was mit Veränderungen in der oberen Atmosphäre zusammenhängen könnte, ein Gebiet aktiver Forschung.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Cirrus bei Sonnenuntergang</b> ist nur kurz nach Sonnenuntergang beleuchtet und wird bald grau; leuchtende Nachtwolken leuchten viel später und sind bläulich.</li>
<li><b>Polarlichter</b> leuchten durch das Gas selbst, meist grün oder rot, und bewegen sich in Vorhängen; leuchtende Nachtwolken sind reflektiertes Sonnenlicht mit feiner, unbewegter Struktur.</li>
<li><b>Raketenabgasfahnen</b> können in der Dämmerung ebenfalls leuchten, sind aber meist kurzlebig und oft spiralförmig.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Nutze ein Stativ und Belichtungszeiten von einigen Sekunden; der Nachtmodus eines Handys funktioniert oft gut. Stell den Fokus auf unendlich, nimm einen Vordergrund als Silhouette mit und fotografiere in Richtung des polwärtigen Horizonts. Wenn du eine Wolkenerscheinung fotografierst und nicht sicher bist, was es ist, hilft dir Cloud Identifier, hohen Dämmerungs-Cirrus von anderen Wolken zu unterscheiden, und beantwortet Fragen im Chat.</p>""",
     faq=[("Wann kann ich leuchtende Nachtwolken sehen?", "Auf der Nordhalbkugel etwa von Ende Mai bis Anfang August, auf der Südhalbkugel etwa von Ende November bis Februar, jeweils in der tiefen Dämmerung nach Sonnenuntergang oder vor Sonnenaufgang."),
          ("Wie hoch sind leuchtende Nachtwolken?", "Etwa 76 bis 85 km, in der Mesosphäre, weit höher als jede gewöhnliche Wolke."),
          ("Warum sind leuchtende Nachtwolken blau?", "Sie werden von Sonnenlicht beleuchtet, das die obere Atmosphäre durchquert hat, wo Ozon einen Teil des roten Lichts absorbiert, und die winzigen Eiskristalle streuen das Licht sehr effektiv.")],
     related=["cirrus", "cloud-photography-tips", "cloud-altitude-levels"]),

dict(key="kelvin-helmholtz", kind="k2", lang="de", path="/de/besondere-wolken/kelvin-helmholtz/",
     title="Kelvin-Helmholtz-Wolken: Wellen wie brechende Meereswogen",
     desc="Kelvin-Helmholtz-Wolken sehen aus wie brechende Meereswellen am Himmel. Wie Windscherung sie erzeugt, wie selten sie sind und was sie bedeuten.",
     h1="Kelvin-Helmholtz-Wolken",
     intro="Kelvin-Helmholtz-Wolken sehen aus wie eine Reihe brechender Meereswellen, die sich entlang der Oberseite einer Wolkenschicht einrollen. Sie sind kurzlebig und zeigen starke Windscherung zwischen zwei Luftschichten.",
     facts=[("Offizieller Name", "Fluctus (eine Sonderform)"), ("Vorkommen", "Cirrus, Altocumulus, Stratocumulus, Stratus, manchmal Cumulus"),
            ("Aussehen", "Gleichmäßig verteilte, sich einrollende Wellen oder Kämme an einem Wolkenrand"),
            ("Dauer", "Meist nur Minuten"), ("Wetter", "Starke Windscherung; mögliche Turbulenz in der Höhe")],
     body="""<h2>Was Kelvin-Helmholtz-Wolken sind</h2>
<p>Die WMO nennt dieses Muster <b>fluctus</b>, eine Sonderform, die 2017 in den Internationalen Wolkenatlas aufgenommen wurde. Benannt ist sie nach Lord Kelvin und Hermann von Helmholtz, die die Physik der zugrunde liegenden Instabilität untersucht haben. Sie kann an mehreren Wolkenarten auftreten, am häufigsten an Cirrus, Altocumulus und Stratocumulus.</p>
<h2>Wie sie entstehen</h2>
<p>Bewegen sich zwei übereinanderliegende Luftschichten mit unterschiedlicher Geschwindigkeit oder in unterschiedliche Richtungen, kann die Grenze zwischen ihnen instabil werden. Die schnellere obere Schicht zieht die Oberseite der unteren mit, die sich zu einer Reihe einrollender Wellen aufwickelt. Das ist derselbe Vorgang, der auf dem Wasser Windkräuselungen erzeugt und Wellen brechen lässt. Ist die untere Schicht feucht genug, um Wolke zu enthalten, werden die Wellen als Kelvin-Helmholtz-Wogen sichtbar. Die Instabilität braucht <b>starke vertikale Windscherung</b> und eine Schicht, die nicht zu stabil ist.</p>
<h2>So erkennst du sie</h2>
<ul>
<li>Eine Reihe <b>gleichmäßig verteilter Kämme</b>, die sich in dieselbe Richtung einrollen</li>
<li>Sie sehen aus wie brechende Wellen von der Seite oder wie eine Reihe von Haken</li>
<li>Meist an der Oberseite oder am Rand einer Wolkenschicht</li>
<li>Sie verändern sich und verblassen binnen Minuten, du musst also schnell sein</li>
</ul>
<h2>Was bedeuten sie?</h2>
<p>Kelvin-Helmholtz-Wolken zeigen dir, dass in dieser Höhe <b>starke Windscherung</b> herrscht. Für Flugzeuge kann das Turbulenz bedeuten, und derselbe Vorgang läuft auch in wolkenfreier Luft ab, wo er Klarluftturbulenz verursacht, die Piloten nicht sehen können. Am Boden sind die Wolken selbst harmlos und kein verlässliches Vorhersagezeichen. Oft zeigen sie sich an windigen Tagen, manchmal nahe Fronten oder im Gebirge.</p>
<h2>Wie selten sind sie?</h2>
<p>Die Instabilität ist in der Atmosphäre häufig, sichtbar wird sie aber nur, wenn genau in der richtigen Höhe die passende Wolkenschicht liegt, und die Wellen halten nur wenige Minuten. Deshalb gelten klar ausgeprägte Kelvin-Helmholtz-Wellen als selten und sind bei Himmelsbeobachtern begehrt. Weniger perfekte Versionen, ein paar Kräuselungen an einem Wolkenrand, sieht man öfter, wenn man danach Ausschau hält.</p>
<h2>Wo du sie siehst</h2>
<p>Halte an windigen Tagen Ausschau, wenn eine Wolkenschicht nahe der Höhe liegt, in der sich der Wind ändert, etwa nahe Fronten, über Gebirgen oder an der Oberseite einer Dunstschicht. Sie können zu jeder Jahreszeit und überall auf der Welt auftreten.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Undulatus</b>-Wolken zeigen parallele Wellen oder Rippen, rollen sich aber nicht ein.</li>
<li><b>Lentikulariswolken</b> sind glatte Linsen, die an einem Ort bleiben.</li>
<li><b>Asperitas</b> ist eine chaotische, wellige Unterseite einer Wolkenschicht.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Halte an windigen Tagen mit geschichteter Bewölkung die Kamera bereit und nimm eine Serie oder ein kurzes Video auf, sobald sich Kämme bilden. Seitliches Licht einer tief stehenden Sonne gibt den Wellen Tiefe. Ein Foto in Cloud Identifier sagt dir, zu welcher Wolke die Wellen gehören; im Chat kannst du fragen, was fluctus bedeutet.</p>""",
     faq=[("Wodurch entstehen Kelvin-Helmholtz-Wolken?", "Durch starke Windscherung: Eine schnellere Luftschicht über einer langsameren rollt die Oberseite der unteren, wolkenhaltigen Schicht zu sich einrollenden Wellen auf."),
          ("Sind Kelvin-Helmholtz-Wolken gefährlich?", "Am Boden nicht. Sie zeigen Windscherung und mögliche Turbulenz für Flugzeuge an."),
          ("Wie lange halten Kelvin-Helmholtz-Wellen?", "Meist nur wenige Minuten, bevor sie zerfallen oder sich glätten.")],
     related=["lenticular", "asperitas", "altocumulus"]),

dict(key="virga", kind="k2", lang="de", path="/de/besondere-wolken/virga/",
     title="Virga: Fallstreifen, Regen, der den Boden nie erreicht",
     desc="Virga ist Regen oder Schnee, der vor dem Boden verdunstet. Wie Fallstreifen aussehen, warum sie entstehen, was sie bedeuten und welche Risiken sie haben.",
     h1="Virga",
     intro="Virga sind Streifen aus Regen oder Schnee unter einer Wolke, die verdunsten, bevor sie den Boden erreichen. Sie sehen aus wie graue oder weiße Quallententakel, die von der Wolkenbasis herabhängen.",
     facts=[("Offizieller Name", "Virga (eine Sonderform)"), ("Vorkommen", "Altocumulus, Altostratus, Cirrocumulus, Stratocumulus, Cumulus, Cumulonimbus, Nimbostratus"),
            ("Aussehen", "Streifen oder Vorhänge unter der Basis, die vor dem Boden verblassen"),
            ("Häufig bei", "Trockenem Klima, warmen Nachmittagen, vor Fronten"), ("Wetter", "Trockene Luft unter der Wolke; mögliche böige Winde")],
     body="""<h2>Was Virga ist</h2>
<p>Virga (lateinisch für „Rute“ oder „Streifen“), auf Deutsch auch Fallstreifen, ist in der WMO-Klassifikation eine <b>Sonderform</b>: Niederschlagsschleppen unter der Basis einer Wolke, die den Boden nicht erreichen. Der Niederschlag ist echt, doch die Luft unter der Wolke ist so trocken, dass die Tropfen oder Schneeflocken auf dem Weg nach unten verdunsten oder sublimieren. Erreicht der Niederschlag den Boden, heißt die Sonderform stattdessen praecipitatio.</p>
<h2>So erkennst du sie</h2>
<ol class="checks">
<li><b>Streifen,</b> die senkrecht oder schräg von einer Wolkenbasis hängen.</li>
<li><b>Verblassende Enden:</b> Die Streifen dünnen aus und verschwinden vor dem Boden.</li>
<li><b>Gebogene Form:</b> Sie krümmen sich oft, weil sich der Wind mit der Höhe ändert und die Teilchen unterschiedlich schnell fallen.</li>
<li><b>Struktur:</b> Regen-Virga wirkt grau und glatt, Schnee-Virga oft weißer und faseriger.</li>
</ol>
<p>Fallstreifen unter Cirrus oder Cirrocumulus sind Eis-Virga aus hohen Wolken. Ein „Fallstreifenloch“ ist eine Lücke in einer unterkühlten Wolkenschicht, in der sich Eis gebildet hat und herausgefallen ist, oft ausgelöst durch ein Flugzeug.</p>
<h2>Warum Virga entsteht</h2>
<p>Virga ist häufig, wo die Luft zwischen Wolkenbasis und Boden warm und trocken ist: in Wüsten und Halbwüsten, an heißen Sommernachmittagen mit hoher Wolkenbasis und vor Warmfronten, wenn der erste Niederschlag in Luft fällt, die noch nicht angefeuchtet ist. Verdunstet der fallende Regen, feuchtet er die Luft darunter an, deshalb ist Virga oft die erste Stufe von Regen, der irgendwann doch den Boden erreicht.</p>
<h2>Was Virga bedeutet</h2>
<p>Virga bedeutet, dass die Luft unter der Wolke trocken ist. Sie kann außerdem bedeuten:</p>
<ul>
<li><b>Böige Winde:</b> Verdunstung kühlt die Luft, die dann schnell absinken kann. Unter Virga aus Quellwolken kann das kräftige Abwinde und plötzliche Böen erzeugen, sogenannte trockene Microbursts, eine bekannte Gefahr für die Luftfahrt.</li>
<li><b>Bald Regen:</b> Reicht die Virga mit der Zeit tiefer, kann Regen den Boden erreichen, sobald die Luft darunter feuchter wird.</li>
<li><b>Waldbrandwetter:</b> In trockenen Regionen können Gewitter mit Virga Blitze und böige Winde bei wenig Regen bringen, die Waldbrände auslösen und anfachen können.</li>
</ul>
<p>Siehst du Virga unter aufgetürmten Wolken, achte auf plötzliche Windänderungen und halte dich an offizielle Warnungen.</p>
<h2>Wann und wo du sie siehst</h2>
<p>Virga ist weltweit zu sehen, am häufigsten aber in Wüsten, Hochebenen und trockenen Binnenregionen sowie an heißen Sommernachmittagen mit hoher Wolkenbasis. In kühleren Klimazonen zeigt sie sich oft unter Altocumulus und Altostratus vor einer nahenden Front.</p>
<h2>Verwechslungsgefahr</h2>
<ul>
<li><b>Regenschleier</b> (praecipitatio) erreichen den Boden; oft siehst du, wie sie die Landschaft verdunkeln.</li>
<li><b>Mammatus</b> sind runde Beutel, keine Streifen.</li>
<li><b>Trichterwolken</b> sind rotierende, spitz zulaufende Kegel, keine weichen Vorhänge. Im Zweifel such Schutz.</li>
</ul>
<h2>Foto-Tipps</h2>
<p>Virga ist am besten zu sehen, wenn sie seitlich oder von hinten beleuchtet wird, besonders bei Sonnenuntergang, wenn die Streifen orange leuchten. Ein Teleobjektiv hebt die Schleppen vor dem Himmel hervor. Cloud Identifier kann dir sagen, aus welcher Wolke die Virga fällt.</p>""",
     faq=[("Was ist Virga?", "Regen oder Schnee, der aus einer Wolke fällt, aber verdunstet, bevor er den Boden erreicht, sichtbar als Streifen unter der Wolke."),
          ("Bedeutet Virga, dass es regnen wird?", "Nicht unbedingt. Sie zeigt trockene Luft unter der Wolke. Reichen die Streifen mit der Zeit tiefer, kann Regen den Boden erreichen."),
          ("Ist Virga gefährlich?", "Sie kann es sein. Verdunstender Regen kühlt die Luft und kann plötzliche kräftige Abwinde und Böen erzeugen, besonders unter Quellwolken.")],
     related=["altocumulus", "rain-clouds", "mammatus"]),

dict(key="pileus", kind="k2", lang="de", path="/de/besondere-wolken/pileus/",
     title="Pileus: die Kappenwolke auf einem wachsenden Cumulus",
     desc="Ein Pileus ist eine glatte Kappe über einem wachsenden Cumulus. Wie Pileuswolken entstehen, was sie für Gewitter bedeuten und was sie von Linsenwolken trennt.",
     h1="Pileuswolke",
     intro="Ein Pileus ist eine kleine, glatte Kappe oder Haube, die sich direkt über der Spitze eines schnell aufsteigenden Cumulus oder Cumulonimbus bildet. Er ist ein Zeichen für einen kräftigen Aufwind und hält oft nur wenige Minuten.",
     facts=[("Offizieller Name", "Pileus (eine Begleitwolke)"), ("Vorkommen", "Cumulus (vor allem congestus) und Cumulonimbus"),
            ("Aussehen", "Glatte, dünne Kappe oder Haube über einer Wolkenkuppe"), ("Dauer", "Minuten; die wachsende Wolke durchstößt sie oft"),
            ("Wetter", "Kräftiges Wachstum nach oben; Schauer oder Gewitter möglich")],
     body="""<h2>Was ein Pileus ist</h2>
<p>Pileus (lateinisch für „Filzkappe“) ist in der WMO-Klassifikation eine <b>Begleitwolke</b>: eine kleine Wolke, die im Zusammenhang mit einer größeren „Mutterwolke“ entsteht. Er zeigt sich als dünne, glatte Kappe oder Haube über der Spitze eines Cumulus oder Cumulonimbus oder an ihr anliegend und wird manchmal auch Kappen- oder Schalwolke genannt.</p>
<h2>Wie er entsteht</h2>
<p>Ein Pileus bildet sich, wenn ein Cumulusturm sehr schnell nach oben wächst. Die aufsteigende Wolke schiebt auch die Luft darüber nach oben. Ist diese darüberliegende Schicht feucht und nahe der Sättigung, kühlt sie durch die Hebung so weit ab, dass sie zu einer dünnen, glatten Wolke kondensiert, die über der Kuppe darunter liegt. Oft steigt der Cumulus weiter und <b>durchstößt</b> den Pileus, der dann wie ein Kragen oder Rock um den Turm aussieht. Mehrere Pileus-Schichten können übereinander liegen.</p>
<h2>So erkennst du ihn</h2>
<ul>
<li>Glatt und seidig, anders als die klumpige Blumenkohlstruktur des Cumulus darunter</li>
<li>Dünn, oft weiß oder irisierend mit Pastellfarben</li>
<li>Sitzt direkt auf oder knapp über einer wachsenden Wolkenkuppe</li>
<li>Verändert sich schnell: Beobachte ihn ein paar Minuten, und er wird vielleicht verschluckt</li>
</ul>
<h2>Was ein Pileus bedeutet</h2>
<p>Ein Pileus zeigt dir, dass ein Cumulus <b>kräftig</b> wächst und darüber feuchte Luft liegt. Das ist ein Zeichen für eine labile Atmosphäre. Die Wolke darunter ist oft ein Cumulus congestus auf dem Weg zum Cumulonimbus, sodass Schauer, Donner und Blitze innerhalb der nächsten Stunde oder so folgen können. Bist du draußen und die Wolken türmen sich weiter auf, plane, wo du Schutz findest, und geh nach drinnen, wenn du Donner hörst.</p>
<h2>Pileus oder Lentikulariswolke?</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Pileus</th><th>Lentikulariswolke</th></tr>
<tr><td>Ursache</td><td>Aufwind eines wachsenden Cumulus</td><td>Wind, der über Gelände strömt (Leewellen)</td></tr>
<tr><td>Lage</td><td>Auf einer Quellwolke</td><td>Über oder windabwärts von Bergen</td></tr>
<tr><td>Lebensdauer</td><td>Minuten</td><td>Kann stundenlang bestehen</td></tr>
</table></div>
<p>Eine Kappenwolke auf einem Berggipfel ist eine andere Erscheinung, die an das Gelände gebunden ist, nicht an einen wachsenden Cumulus. Ähnliche Kappen bilden sich auch über vulkanischen Eruptionssäulen und großen Rauchsäulen von Bränden (Pyrocumulus).</p>
<h2>Wann und wo du ihn siehst</h2>
<p>Pileus ist am häufigsten an warmen, schwülen Tagen im Frühling und Sommer, wenn Cumulus schnell wächst. Auch in den Tropen ist er häufig.</p>
<h2>Weitere verwandte Formen</h2>
<p><b>Velum</b> ist ein breiter, dünner Schleier, in den ein Cumulus hineinwächst und der länger hält als ein Pileus. <b>Pannus</b> sind zerrissene Fetzen unter einer Wolkenbasis. Zusammen mit dem Pileus sind das die Begleitwolken des Internationalen Wolkenatlas.</p>
<h2>Foto-Tipps</h2>
<p>Pileus ist flüchtig: Siehst du an einem Sommernachmittag Cumulustürme schnell wachsen, behalte die Kuppen im Blick. Ein Zoomobjektiv und ein Zeitraffer oder eine Serienaufnahme halten fest, wie sich die Kappe bildet und durchstoßen wird. Irisieren ist häufig, fotografiere also auch, wenn die Kappe nahe der Sonne steht, ohne direkt hineinzuschauen. Cloud Identifier kann die Wolke darunter bestätigen, und im Chat kannst du nach der Kappe fragen.</p>""",
     faq=[("Was bedeutet eine Pileuswolke?", "Sie bedeutet, dass der Cumulus darunter in einer labilen Atmosphäre schnell wächst. Schauer oder Gewitter können folgen."),
          ("Wie lange hält eine Pileuswolke?", "Meist nur wenige Minuten, bis die wachsende Wolke sie durchstößt oder sie verdunstet."),
          ("Warum sind Pileuswolken oft bunt?", "Sie sind dünn und bestehen aus kleinen, gleich großen Tröpfchen, die das Sonnenlicht beugen und so irisierende Pastellfarben erzeugen.")],
     related=["cumulus", "cumulonimbus", "lenticular"]),

dict(key="asperitas", kind="k2", lang="de", path="/de/besondere-wolken/asperitas/",
     title="Asperitas: die wellige, stürmisch wirkende Wolke erklärt",
     desc="Asperitas-Wolken haben eine dramatische, wellige Unterseite wie raue See von unten. Was Asperitas ist, wie sie in den Wolkenatlas kam und was sie bedeutet.",
     h1="Asperitas-Wolken",
     intro="Asperitas ist eine dramatische Wolkenform mit welliger, chaotischer Unterseite, die aussieht wie raue See von unten betrachtet. Sie wurde 2017 offiziell in den Internationalen Wolkenatlas der WMO aufgenommen.",
     facts=[("Offizieller Name", "Asperitas (eine Sonderform)"), ("Vorkommen", "Meist Stratocumulus und Altocumulus"),
            ("Aussehen", "Chaotische, wellige Wogen an der Wolkenbasis"), ("Im Atlas seit", "Ausgabe 2017 des Internationalen Wolkenatlas"),
            ("Wetter", "Oft in der Nähe konvektiven Wetters; selbst meist kein Unwetter")],
     body="""<h2>Was Asperitas ist</h2>
<p>Asperitas (lateinisch für „Rauheit“) ist eine <b>Sonderform</b> an der Basis einer Wolkenschicht, meist Stratocumulus oder Altocumulus. Die Unterseite zeigt deutlich ausgeprägte, <b>wellenartige Strukturen</b>, die chaotischer und unregelmäßiger sind als die parallelen Wellen der Unterart undulatus. Von unten kann sie wie die Oberfläche einer kabbeligen See aussehen, unter Wasser betrachtet.</p>
<h2>Wie sie in den Wolkenatlas kam</h2>
<p>Asperitas ist einer der seltenen Fälle, in denen eine Wolkenform von Hobby-Himmelsbeobachtern vorgeschlagen wurde. Fotos von Mitgliedern der Cloud Appreciation Society aus vielen Ländern führten zu einem Vorschlag, zunächst unter dem Namen „undulatus asperatus“ veröffentlicht. Nach Prüfung nahm die Weltorganisation für Meteorologie sie als Sonderform asperitas in die Ausgabe 2017 des Internationalen Wolkenatlas auf, die erste neue Wolkenklassifikation seit Jahrzehnten.</p>
<h2>So erkennst du sie</h2>
<ul>
<li>Eine <b>raue, wellige Wolkenbasis</b> mit Senken und Wölbungen in verschiedene Richtungen</li>
<li>Starker Kontrast und dunkle Schattierung, deshalb wirkt sie oft stürmisch</li>
<li>Meist eine zusammenhängende Schicht, keine einzelnen runden Beutel</li>
<li>Am besten zu sehen bei seitlichem Licht einer tief stehenden Sonne</li>
</ul>
<h2>Wie sie entsteht</h2>
<p>Die Physik der Asperitas wird noch erforscht. Die wichtigsten Erklärungsansätze sind Wellen an der Basis einer Wolkenschicht, vielleicht durch Windscherung, durch Schwerewellen oder durch kühlere Luft, die aus der Wolke absinkt, ähnlich wie bei Mammatus. Oft zeigt sie sich in der Nähe von konvektivem Wetter, zum Beispiel nachdem sich morgendliche Gewitter aufgelöst haben.</p>
<h2>Was sie bedeutet</h2>
<p>Asperitas wirkt bedrohlich, bringt aber selbst meist kein Unwetter. Sie deutet auf eine turbulente, möglicherweise labile Atmosphäre hin, manchmal in der Nähe konvektiver Aktivität. Gibt es weitere Gewitterzeichen wie aufgetürmte Wolken, Donner, böigen Wind oder einen Böenkragen, behandle es wie ein Gewitter und halte dich an offizielle Warnungen. Ansonsten genieß den Anblick.</p>
<h2>Verwechslungsgefahr</h2>
<div class="table-scroll"><table>
<tr><th>Form</th><th>Unterschied</th></tr>
<tr><td>Mammatus</td><td>Einzelne runde, herabhängende Beutel, keine zusammenhängenden Wellen</td></tr>
<tr><td>Undulatus</td><td>Regelmäßige, parallele Wellen oder Rippen</td></tr>
<tr><td>Kelvin-Helmholtz (fluctus)</td><td>Sich einrollende, brechende Wellen an einem Wolkenrand</td></tr>
</table></div>
<h2>Asperitas und Sicherheit</h2>
<p>Weil Asperitas oft in der Nähe sich auflösender oder entstehender Gewitter auftritt, behalte den ganzen Himmel im Blick. Sinkt die Wolkenbasis, ist Donner zu hören oder frischt der Wind plötzlich böig auf, geh nach drinnen. Ist die Luft ruhig und der übrige Himmel friedlich, ist es meist einfach eine spektakuläre Wolkenschicht; schau aber in offizielle Vorhersagen, wenn du länger draußen unterwegs sein willst.</p>
<h2>Wo und wann du sie siehst</h2>
<p>Asperitas wurde auf allen Kontinenten fotografiert. Sie ist selten, und weil sie oft über flachem Land mit weitem Himmel zu sehen ist, sind Ebenen und offene Landschaften gute Orte zum Ausschauhalten, besonders an unbeständigen Sommertagen.</p>
<h2>Foto-Tipps</h2>
<p>Ein Weitwinkelobjektiv, das senkrecht nach oben zeigt, bildet die Struktur am besten ab. Belichte auf die Wolken und erwäge eine Schwarzweiß-Umwandlung, um die Textur zu betonen. Wenn du etwas einfängst, das du für Asperitas hältst, kann Cloud Identifier die zugehörige Wolkenschicht benennen, und im Chat kannst du Rückfragen zu dieser Form stellen.</p>""",
     faq=[("Was bedeutet eine Asperitas-Wolke?", "Sie zeigt eine turbulente Wolkenschicht, oft in der Nähe konvektiven Wetters. Für sich allein bringt sie meist kein Unwetter, auch wenn sie stürmisch aussieht."),
          ("Wann wurde Asperitas anerkannt?", "Sie wurde 2017 als Sonderform in den Internationalen Wolkenatlas der WMO aufgenommen, nach einem Vorschlag, der auf Fotos von Hobby-Wolkenbeobachtern beruhte."),
          ("Wie unterscheidet sich Asperitas von Mammatus?", "Mammatus sind einzelne runde Beutel, die von einer Wolke herabhängen, Asperitas ist dagegen eine zusammenhängende, wellige und chaotische Wolkenbasis.")],
     related=["mammatus", "kelvin-helmholtz", "stratocumulus"]),
]

# ---------------------------------------------------------------- k3: Ratgeber
PAGES += [
dict(key="how-to-identify-clouds", kind="k3", lang="de", path="/de/ratgeber/wolken-erkennen/",
     title="Wolken erkennen: eine einfache Schritt-für-Schritt-Methode",
     desc="Wolken bestimmen in vier Schritten: Höhe, Form, Dicke und Niederschlag. Eine einfache Methode für die 10 Wolkenarten, mit Größentest und typischen Fehlern.",
     h1="Wolken erkennen",
     intro="Wolken zu erkennen ist leichter, als es aussieht, sobald du weißt, auf welche Merkmale es ankommt. Mit dieser Schritt-für-Schritt-Methode benennst du jede der zehn Hauptwolkenarten in unter einer Minute.",
     facts=[],
     body="""<h2>Die vier Fragen</h2>
<p>Jeder Wolkenname im Internationalen Wolkenatlas der WMO beschreibt zwei Dinge: <b>wie hoch</b> die Wolke liegt und <b>welche Form</b> sie hat. Nimm hinzu, wie dick sie ist und ob etwas aus ihr fällt, und du kannst fast jede Wolke bestimmen.</p>
<ol class="checks">
<li><b>Wie hoch ist sie?</b> Hoch (Cirro-), mittelhoch (Alto-) oder tief.</li>
<li><b>Welche Form hat sie?</b> Haufen (Cumulus), Schichten (Stratus) oder Streifen (Cirrus).</li>
<li><b>Wie dick ist sie?</b> Scheint die Sonne durch, ist sie gedämpft oder verdeckt?</li>
<li><b>Fällt etwas heraus?</b> Nichts, Niesel, anhaltender Regen oder kräftige Schauer.</li>
</ol>
<h2>Schritt 1: Die Höhe einschätzen</h2>
<p>Die Höhe ist mit bloßem Auge am schwersten zu beurteilen. Diese Hinweise helfen:</p>
<ul>
<li><b>Hohe Wolken</b> (in mittleren Breiten etwa 5–13 km) sind dünn, weiß und bestehen aus Eis. Sie wirken faserig oder seidig, nie dunkelgrau.</li>
<li><b>Mittelhohe Wolken</b> (etwa 2–7 km) sind grau oder weiß und wirken weiter entfernt als Hügelkuppen.</li>
<li><b>Tiefe Wolken</b> (unter etwa 2 km) wirken nah, können Hügelkuppen oder hohe Gebäude verdecken und ziehen oft schnell.</li>
</ul>
<p>Bei aufgelockerten Wolken hilft der <b>Test mit ausgestrecktem Arm</b>: Streck den Arm aus und vergleiche ein einzelnes Wölkchen mit deinen Fingern. Kleiner als ein kleiner Finger ist meist Cirrocumulus (hoch), etwa ein bis drei Finger ist Altocumulus (mittelhoch), und größer ist Stratocumulus (tief).</p>
<h2>Schritt 2: Die Form ansehen</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Haufen</th><th>Schichten</th><th>Streifen/Flecken</th></tr>
<tr><td>Hoch</td><td>Cirrocumulus (winzige Körnchen)</td><td>Cirrostratus</td><td>Cirrus</td></tr>
<tr><td>Mittelhoch</td><td>Altocumulus</td><td>Altostratus</td><td></td></tr>
<tr><td>Tief</td><td>Stratocumulus</td><td>Stratus, Nimbostratus</td><td></td></tr>
<tr><td>Vertikal</td><td>Cumulus, Cumulonimbus</td><td></td><td></td></tr>
</table></div>
<h2>Schritt 3: Die Sonne prüfen</h2>
<ul>
<li>Sonne scharf, Schatten sichtbar, vielleicht ein Halo: <b>Cirrostratus</b>.</li>
<li>Sonne verschwommen, wie durch Milchglas: <b>Altostratus</b>.</li>
<li>Sonne ganz verdeckt, dunkelgrauer Himmel: <b>Nimbostratus</b> oder dicker Stratus.</li>
</ul>
<h2>Schritt 4: Den Niederschlag beachten</h2>
<ul>
<li>Niesel: <b>Stratus</b>.</li>
<li>Stundenlang gleichmäßiger Regen oder Schnee: <b>Nimbostratus</b>.</li>
<li>Kräftige, kurze Schauer, Hagel, Donner: <b>Cumulonimbus</b>.</li>
<li>Streifen, die vor dem Boden verschwinden: <b>Virga</b> aus einer mittelhohen oder hohen Wolke.</li>
</ul>
<h2>Typische Fehler</h2>
<ul>
<li><b>Jede Quellwolke Cumulus nennen.</b> Hängen die Ballen in einer Schicht zusammen, ist es wahrscheinlich Stratocumulus oder Altocumulus.</li>
<li><b>Kondensstreifen mit Cirrus verwechseln.</b> Kondensstreifen sind gerade und folgen Flugrouten.</li>
<li><b>Veränderung ignorieren.</b> Wolken entwickeln sich. Schau nach 15 Minuten noch einmal: Aus einem Cumulus kann ein aufgetürmter congestus geworden sein.</li>
<li><b>Nur ein Merkmal nutzen.</b> Kombiniere Höhe, Form und Dicke für eine verlässliche Antwort.</li>
</ul>
<h2>Ein Stockwerk nach dem anderen lernen</h2>
<p>Zum Üben fängst du am besten mit den drei hohen Wolken an, die am leichtesten zu erkennen sind, weil sie dünn, weiß und eisig sind. Dann nimmst du die mittelhohen dazu und zuletzt die tiefen. Wenn du ein paar Wochen lang regelmäßig nach oben schaust, kannst du die meisten Himmel mühelos lesen.</p>
<h2>Nutze die Tools</h2>
<p>Probier das Wolken-Quiz mit fünf schnellen Fragen oder mach ein Foto mit Cloud Identifier: Die App nennt die Wolkenart und erklärt das Wetter, das sie andeutet, ihre Höhe und ihre Merkmale, und im Chat kannst du Rückfragen stellen. Mit beidem zu üben ist der schnellste Weg, dein Auge zu schulen.</p>""",
     faq=[("Wie bestimmt man Wolken am einfachsten?", "Stell dir vier Fragen: Wie hoch ist sie, welche Form hat sie (Haufen, Schicht oder Streifen), siehst du die Sonne durch sie hindurch, und fällt etwas aus ihr heraus?"),
          ("Wie erkenne ich, wie hoch eine Wolke ist?", "Achte auf Struktur und Größe. Hohe Wolken sind dünn, weiß und faserig. Bei aufgelockerten Wolken vergleichst du ein Element bei ausgestrecktem Arm mit deinen Fingern: Kleinere Elemente liegen meist höher."),
          ("Kann eine App Wolken auf einem Foto erkennen?", "Ja. Cloud Identifier nennt die Wolkenart anhand eines Fotos und erklärt Wetter, Höhe und Merkmale. Kombiniere das mit deiner eigenen Beobachtung, dann wird das Ergebnis am besten.")],
     related=["cloud-types-chart", "cumulus", "cloud-altitude-levels"]),

dict(key="cloud-types-chart", kind="k3", lang="de", path="/de/ratgeber/wolkenarten-tabelle/",
     title="Wolkenarten-Tabelle: alle 10 Wolken nach Höhe, Form und Wetter",
     desc="Eine Tabelle aller 10 Wolkengattungen: Höhe, Abkürzung, Aussehen, Niederschlag und das Wetter, das jede andeutet, dazu die lateinischen Wurzeln der Namen.",
     h1="Wolkenarten-Tabelle",
     intro="Diese Tabelle stellt die zehn Hauptwolkenarten nebeneinander: wie hoch sie entstehen, wie sie aussehen und welches Wetter sie meist bringen. Nutze sie als schnelles Nachschlagewerk, wenn du nach oben schaust.",
     facts=[],
     body="""<h2>Die zehn Wolkengattungen</h2>
<p>Der Internationale Wolkenatlas der Weltorganisation für Meteorologie teilt Wolken in zehn Gattungen ein. Die Höhenangaben unten sind typisch für mittlere Breiten; in den Tropen bilden sich Wolken höher, nahe den Polen tiefer.</p>
<div class="table-scroll"><table>
<tr><th>Wolke</th><th>Abk.</th><th>Stockwerk</th><th>Typische Basis</th><th>Aussehen</th><th>Niederschlag</th></tr>
<tr><td>Cirrus</td><td>Ci</td><td>Hoch</td><td>5–13 km</td><td>Weiße faserige Streifen, Haken</td><td>Keiner am Boden</td></tr>
<tr><td>Cirrocumulus</td><td>Cc</td><td>Hoch</td><td>5–12 km</td><td>Winzige weiße Körnchen oder Rippen</td><td>Keiner</td></tr>
<tr><td>Cirrostratus</td><td>Cs</td><td>Hoch</td><td>5–12 km</td><td>Dünner milchiger Schleier, Halo</td><td>Keiner</td></tr>
<tr><td>Altocumulus</td><td>Ac</td><td>Mittelhoch</td><td>2–7 km</td><td>Weißgraue runde Felder, Walzen</td><td>Selten; Virga</td></tr>
<tr><td>Altostratus</td><td>As</td><td>Mittelhoch</td><td>2–7 km</td><td>Graue Schicht, blasse Sonne</td><td>Leichter Regen oder Schnee</td></tr>
<tr><td>Nimbostratus</td><td>Ns</td><td>Mittelhoch/tief</td><td>Meist unter 2 km</td><td>Dicke dunkelgraue Schicht</td><td>Anhaltender Regen oder Schnee</td></tr>
<tr><td>Stratocumulus</td><td>Sc</td><td>Tief</td><td>0,5–2 km</td><td>Grauweiße Ballen oder Walzen in einer Schicht</td><td>Gelegentlich leichter Niesel oder Regen</td></tr>
<tr><td>Stratus</td><td>St</td><td>Tief</td><td>Boden–0,5 km</td><td>Flache graue Schicht, verdeckt Hügelkuppen</td><td>Niesel</td></tr>
<tr><td>Cumulus</td><td>Cu</td><td>Tiefe Basis, wächst nach oben</td><td>0,5–2 km</td><td>Quellende Haufen mit flacher Basis</td><td>Keiner bis Schauer</td></tr>
<tr><td>Cumulonimbus</td><td>Cb</td><td>Tiefe Basis, sehr hoch</td><td>0,5–2 km</td><td>Riesiger Turm, Ambossspitze</td><td>Kräftige Schauer, Hagel, Donner</td></tr>
</table></div>
<h2>Was jede Wolke andeutet</h2>
<div class="table-scroll"><table>
<tr><th>Wolke</th><th>Wetterhinweis</th></tr>
<tr><td>Vereinzelte Cirren</td><td>Derzeit schön; beobachte, ob sie dichter werden</td></tr>
<tr><td>Cirrostratus mit Halo</td><td>Mögliche Warmfront innerhalb etwa eines Tages</td></tr>
<tr><td>Altostratus</td><td>Regen oder Schnee oft innerhalb von Stunden</td></tr>
<tr><td>Nimbostratus</td><td>Stundenlang anhaltender Niederschlag</td></tr>
<tr><td>Altocumulus castellanus (morgens)</td><td>Später mögliche Gewitter</td></tr>
<tr><td>Kleine Cumuluswolken</td><td>Schönes Wetter</td></tr>
<tr><td>Aufgetürmte Cumuluswolken</td><td>Schauer möglich</td></tr>
<tr><td>Cumulonimbus</td><td>Gewitter: Schutz suchen</td></tr>
<tr><td>Stratus, Stratocumulus</td><td>Grau, meist trocken oder nieselig</td></tr>
</table></div>
<p>Das sind allgemeine Muster, keine Vorhersagen. Lokale Geografie und Jahreszeit spielen eine Rolle, und dein nationaler Wetterdienst hat das vollständige Bild.</p>
<h2>Das Latein hinter den Namen</h2>
<ul>
<li><b>Cirrus</b>: Locke oder Haarsträhne (hohe, faserige Eiswolke)</li>
<li><b>Cumulus</b>: Haufen</li>
<li><b>Stratus</b>: Schicht oder ausgebreitet</li>
<li><b>Nimbus</b>: Regenwolke</li>
<li><b>Alto</b>: von <i>altum</i>, hoch; steht für das mittlere Stockwerk</li>
</ul>
<p>Kombiniert beschreiben die Namen die Wolke: Nimbostratus ist eine Regenschicht, Stratocumulus eine Schicht aus Haufen, Cirrostratus eine hohe Schicht.</p>
<h2>Über die zehn Arten hinaus</h2>
<p>Jede Gattung lässt sich durch <b>Arten</b> (Form, etwa lenticularis oder castellanus), <b>Unterarten</b> (Anordnung und Durchsichtigkeit, etwa undulatus oder translucidus) sowie <b>Sonderformen</b> und <b>Begleitwolken</b> (etwa Mamma, Virga, Arcus und Pileus) genauer beschreiben. Besondere Wolken wie Mammatus, Lentikulariswolken und Böenkragen werden auf diese Weise beschrieben.</p>
<h2>Wolken, die sich in andere verwandeln</h2>
<p>Wolken gehen oft in andere Arten über, und die Klassifikation kann das ausdrücken: mit einem Zusatz für die „Mutterwolke“. Stratocumulus, der aus sich ausbreitendem Cumulus entsteht, heißt zum Beispiel Stratocumulus cumulogenitus, und Cirrus aus einem Cumulonimbus-Amboss heißt Cirrus cumulonimbogenitus.</p>
<h2>Die Tabelle draußen nutzen</h2>
<p>Beginne mit dem Stockwerk, dann die Form, dann prüf die Sonne. Passen zwei Zeilen, schau dir die Fotos in den Ratgebern zu jeder Wolke an. Oder mach ein Foto mit Cloud Identifier, das dir die Wolkenart, das angedeutete Wetter, die Höhe und eine Beschreibung liefert.</p>""",
     faq=[("Wie viele Wolkenarten gibt es?", "In der WMO-Klassifikation gibt es zehn Hauptarten (Gattungen), die weiter in Arten, Unterarten und Sonderformen unterteilt werden, was viele benannte Kombinationen ergibt."),
          ("Welche Wolken bringen Regen?", "Vor allem Nimbostratus (anhaltender Regen oder Schnee) und Cumulonimbus (kräftige Schauer und Gewitter). Altostratus, Stratocumulus, Stratus und Cumulus congestus können leichteren Niederschlag bringen."),
          ("Welche Wolken sind am höchsten?", "Cirrus, Cirrocumulus und Cirrostratus sind die hohen Wolken. Die Spitzen von Cumulonimbus können noch höher reichen, und leuchtende Nachtwolken bilden sich weit über allen, in etwa 80 km Höhe.")],
     related=["how-to-identify-clouds", "cloud-altitude-levels", "cirrus"]),

dict(key="clouds-and-weather-forecast", kind="k3", lang="de", path="/de/ratgeber/wetter-an-wolken-erkennen/",
     title="Wetter an Wolken erkennen: was dir der Himmel verrät",
     desc="So liest du das Wetter an den Wolken: Abfolge vor einer Warmfront, Gewitterzeichen, Schönwetterwolken und alte Bauernregeln, plus Grenzen der Himmelsdeutung.",
     h1="Wetter an Wolken erkennen",
     intro="Lange vor Wettersatelliten lasen Menschen den Himmel, um abzuschätzen, was die nächsten Stunden bringen. Wolken geben auch heute nützliche Hinweise, solange du sie als Indizien und nicht als Vorhersage betrachtest.",
     facts=[],
     body="""<h2>Achte auf die Entwicklung, nicht auf eine einzelne Wolke</h2>
<p>Eine einzelne Wolke sagt wenig. Hilfreich ist, <b>wie sich der Himmel verändert</b>, über eine oder mehrere Stunden: Wird die Bewölkung dichter und sinkt sie, oder lockert sie auf und steigt? Wachsen Cumuluswolken in die Höhe oder bleiben sie flach? Schau morgens, mittags und nachmittags in den Himmel und vergleiche.</p>
<h2>Die Abfolge vor einer Warmfront</h2>
<p>In mittleren Breiten kommen viele Regenphasen mit einer Warmfront, und die Wolkenabfolge davor gehört zu den verlässlichsten Himmelszeichen:</p>
<ol>
<li><b>Cirrus</b> breitet sich über einen blauen Himmel aus, oft 12 bis 24 Stunden vorher.</li>
<li>Er verdichtet sich zu <b>Cirrostratus</b>, einem milchigen Schleier, oft mit Halo um Sonne oder Mond.</li>
<li>Der Schleier wird zu grauem <b>Altostratus</b>; die Sonne wirkt wie hinter Milchglas.</li>
<li>Tiefer, dunkler <b>Nimbostratus</b> zieht auf, mit anhaltendem Regen oder Schnee, der stundenlang dauern kann.</li>
</ol>
<p>Der Wind dreht dabei oft zurück (auf der Nordhalbkugel gegen den Uhrzeigersinn), und der Luftdruck fällt. Nicht jeder Halo führt zu Regen; manchmal lockert die Bewölkung wieder auf.</p>
<h2>Zeichen für Schauer und Gewitter</h2>
<ul>
<li><b>Altocumulus castellanus oder floccus</b> an einem warmen, schwülen Morgen: Die Höhenluft ist labil, und am Nachmittag können sich Gewitter bilden.</li>
<li><b>Cumulus, der vor Mittag höher als breit wird</b>, mit harten Blumenkohlkuppen: Schauer sind möglich.</li>
<li><b>Kuppen, die faserig werden oder sich zu einem Amboss ausbreiten</b>: Die Wolke ist jetzt ein Cumulonimbus. Donner, Blitz, Starkregen oder Hagel können folgen.</li>
<li><b>Ein heranziehender Böenkragen</b>: kräftige Böen und Starkregen innerhalb von Minuten. Geh nach drinnen.</li>
</ul>
<h2>Zeichen für beständiges Wetter</h2>
<ul>
<li>Kleine, flache <b>Cumulus humilis</b>, die am späten Vormittag erscheinen und sich abends auflösen.</li>
<li>Morgendlicher <b>Nebel</b> oder Stratus in Tälern, der sich bis Mittag auflöst, typisch für Hochdruck.</li>
<li><b>Kondensstreifen</b>, die schnell verschwinden, ein Hinweis auf trockene Höhenluft.</li>
</ul>
<h2>Bauernregeln: wahr oder falsch?</h2>
<div class="table-scroll"><table>
<tr><th>Regel</th><th>Urteil</th></tr>
<tr><td>Abendrot – Gutwetterbot'; Morgenrot – Schlechtwetter droht</td><td>In mittleren Breiten, wo das Wetter meist von West nach Ost zieht, teilweise wahr: Ein klarer Westhorizont bei Sonnenuntergang lässt rotes Licht durch; Morgenrot im Osten kann bedeuten, dass Wolken von Westen heranziehen.</td></tr>
<tr><td>Federwolken und Schäfchenwolken bringen bald Regen</td><td>Oft wahr: Cirrus und Cirrocumulus/Altocumulus können einer Front vorausgehen.</td></tr>
<tr><td>Hat der Mond einen Hof, wird das Wetter grob</td><td>Manchmal wahr: Ein Halo bedeutet Cirrostratus, der oft vor einer Warmfront kommt.</td></tr>
<tr><td>Je höher die Wolken, desto schöner das Wetter</td><td>Grob wahr: Eine hohe Wolkenbasis bedeutet trockenere Luft in Bodennähe.</td></tr>
</table></div>
<h2>Grenzen der Himmelsdeutung</h2>
<p>Wolken zeigen das Wetter in deinem Blickfeld, höchstens ein paar Dutzend Kilometer weit. Sie verraten dir nichts über ein Unwettersystem hinter dem Horizont, wie viel Regen fallen wird oder wann genau. Berge, Küsten und Seen erzeugen lokale Wolken, die nicht den klassischen Regeln folgen. Und in den Tropen gelten viele Abfolgen der mittleren Breiten nicht. Für alles, was wichtig ist, von der Wanderung bis zum Unwetter, schau beim nationalen Wetterdienst nach und halte dich an offizielle Warnungen.</p>
<h2>Üben</h2>
<p>Führe ein kleines Himmelstagebuch: Notiere morgens die Wolken und was später passiert ist. Cloud Identifier kann dabei helfen: Mach ein Foto, sieh dir die Wolkenart und das angedeutete Wetter an, speichere es in deinem Verlauf, und mit der Zeit lernst du deinen eigenen Himmel kennen.</p>""",
     faq=[("Kann man das Wetter an den Wolken vorhersagen?", "Du bekommst nützliche Hinweise für die nächsten Stunden, etwa auf eine nahende Front oder entstehende Gewitter, aber Wolken ersetzen keine offizielle Vorhersage."),
          ("Welche Wolken bedeuten, dass Regen kommt?", "Sich verdichtender Cirrostratus, gefolgt von Altostratus, bedeutet oft Regen innerhalb von Stunden. Cumulus, der schnell zu hohen Türmen wächst, kann Schauer und Gewitter bringen."),
          ("Stimmt „Abendrot – Gutwetterbot'“?", "Teilweise, in mittleren Breiten, wo das Wetter meist von West nach Ost zieht. Als Hinweis taugt es besser denn als Regel.")],
     related=["cirrostratus", "rain-clouds", "storm-clouds"]),

dict(key="rain-clouds", kind="k3", lang="de", path="/de/ratgeber/regenwolken/",
     title="Regenwolken: Welche Wolken Regen bringen und woran du es siehst",
     desc="Welche Wolken bringen Regen? Nimbostratus für Landregen, Cumulonimbus für Platzregen, dazu Niesel und Virga. So erkennst du, wann es losgeht.",
     h1="Regenwolken",
     intro="Nicht jede graue Wolke bringt Regen, und manche weiße schon. Dieser Ratgeber erklärt, welche Wolken Regen erzeugen, welche Art Regen du von jeder erwarten kannst und woran du erkennst, dass er gleich einsetzt.",
     facts=[],
     body="""<h2>Warum nur manche Wolken regnen</h2>
<p>Wolkentröpfchen sind winzig, etwa ein Hundertstel Millimeter groß, und schweben in der Luft. Um als Regen zu fallen, müssen sie ihr Volumen etwa um das Millionenfache vergrößern. Das geschieht hauptsächlich auf zwei Wegen: Tröpfchen stoßen in dicken, nassen Wolken zusammen und verschmelzen, oder Eiskristalle wachsen auf Kosten unterkühlter Tröpfchen, fallen und schmelzen unterwegs zu Regen. Beides braucht eine <b>dicke Wolke</b> mit viel Feuchte und genug Zeit. Deshalb regnet es aus dünnen Wolken wie Cirrus oder kleinem Cumulus nicht, aus mächtigen Wolken dagegen schon.</p>
<h2>Die wichtigsten Regenwolken</h2>
<div class="table-scroll"><table>
<tr><th>Wolke</th><th>Art des Regens</th><th>Dauer</th></tr>
<tr><td>Nimbostratus</td><td>Gleichmäßiger, mäßiger Regen oder Schnee</td><td>Stunden</td></tr>
<tr><td>Cumulonimbus</td><td>Kräftige Schauer, Hagel, Donner</td><td>Minuten bis etwa eine Stunde an einem Ort</td></tr>
<tr><td>Cumulus congestus</td><td>Schauer</td><td>Kurz</td></tr>
<tr><td>Altostratus</td><td>Leichter Regen oder Schnee, oft Virga</td><td>Unterschiedlich</td></tr>
<tr><td>Stratocumulus</td><td>Gelegentlich leichter Regen oder Niesel</td><td>Kurze Phasen</td></tr>
<tr><td>Stratus</td><td>Niesel</td><td>Kann lange dauern</td></tr>
</table></div>
<h2>Landregen oder Schauer</h2>
<p><b>Landregen</b> kommt aus Schichtwolken, vor allem Nimbostratus, die dort entstehen, wo Luft großflächig langsam aufsteigt, etwa an einer Warmfront. Der Himmel ist gleichmäßig grau, der Regen setzt allmählich ein und hält an.</p>
<p><b>Schauer</b> kommen aus Quellwolken, Cumulus congestus und Cumulonimbus, die durch kräftige lokale Aufwinde entstehen. Sie setzen plötzlich ein, sind oft heftig und hören schnell wieder auf, mit sonnigen Abschnitten dazwischen. Ein Tag mit „Sonne und Schauern“ folgt oft auf eine Kaltfront.</p>
<h2>Zeichen, dass gleich Regen einsetzt</h2>
<ol class="checks">
<li><b>Die Wolkenbasis sinkt und wird dunkler</b>, und die Sonne verschwindet ganz.</li>
<li><b>Regenschleier</b> sind in der Ferne zu sehen und kommen auf dich zu.</li>
<li><b>Der Wind ändert sich</b>: Kurz vor einem Schauer kommt oft eine plötzliche kühle Böe.</li>
<li><b>Virga reicht tiefer</b>, bis die Streifen den Boden erreichen.</li>
<li><b>Zerrissene Fetzen</b> (Stratus fractus) erscheinen unter der Hauptwolke.</li>
</ol>
<h2>Warum Regenwolken dunkel sind</h2>
<p>Dicke Wolken voller großer Tröpfchen streuen und absorbieren einen Großteil des Sonnenlichts, bevor es hindurchkommt, deshalb wirkt ihre Basis von unten dunkelgrau. Dieselbe Wolke von oben oder seitlich im Sonnenlicht betrachtet ist strahlend weiß. Eine dunkle Basis ist ein guter Hinweis auf eine mächtige, nasse Wolke.</p>
<h2>Niesel, Regen und Virga</h2>
<ul>
<li><b>Niesel</b>: sehr feine Tropfen, kleiner als etwa 0,5 mm, meist aus Stratus.</li>
<li><b>Regen</b>: größere Tropfen, aus Nimbostratus oder Quellwolken.</li>
<li><b>Virga</b>: Niederschlag, der verdunstet, bevor er den Boden erreicht.</li>
</ul>
<h2>Sicherheit bei Starkregen</h2>
<p>Heftige Schauer und langsam ziehende Gewitter können innerhalb von Minuten Sturzfluten auslösen. Geh oder fahr nie durch Hochwasser und halte dich an die offiziellen Warnungen deines nationalen Wetterdienstes.</p>
<h2>Prüf deinen Himmel</h2>
<p>Fragst du dich, ob die Wolken über dir Regen bringen, mach ein Foto in Cloud Identifier. Die App nennt die Wolkenart und das Wetter, das sie meist bringt, und im Chat kannst du fragen, ob sie typischerweise Regen oder Schauer erzeugt.</p>""",
     faq=[("Welche Wolken bringen Regen?", "Hauptsächlich Nimbostratus (Landregen) und Cumulonimbus (kräftige Schauer und Gewitter). Cumulus congestus, Altostratus, Stratocumulus und Stratus können leichteren Regen oder Niesel bringen."),
          ("Warum sind Regenwolken grau?", "Sie sind dick und voller großer Tröpfchen, die Sonnenlicht streuen und absorbieren, deshalb wirkt ihre Basis von unten dunkel."),
          ("Woran erkenne ich, ob eine Wolke regnen wird?", "Achte auf eine dunkle, tiefe und dichter werdende Basis, Regenschleier in der Ferne, plötzliche kühle Böen und Virga, die immer tiefer reicht.")],
     related=["nimbostratus", "cumulonimbus", "virga"]),
]

PAGES += [
dict(key="storm-clouds", kind="k3", lang="de", path="/de/ratgeber/gewitterwolken/",
     title="Gewitterwolken: So erkennst du ein aufziehendes Gewitter",
     desc="So erkennst du Gewitterwolken: Türme aus Cumulus, Amboss, Böenkragen, Wallwolke und grünlicher Himmel. Was jedes Zeichen bedeutet und wie du sicher bleibst.",
     h1="Gewitterwolken",
     intro="Gewitter wachsen aus gewöhnlichen Cumuluswolken, oft innerhalb einer Stunde. Wenn du die Zeichen eines entstehenden Gewitters kennst, bleibt dir Zeit, dich in Sicherheit zu bringen.",
     facts=[],
     body="""<h2>Wie ein Gewitter entsteht</h2>
<p>Gewitter brauchen drei Zutaten: <b>Feuchte</b>, eine <b>labile Atmosphäre</b> (warme, feuchte Luft am Boden mit kälterer Luft darüber) und etwas, das die Luft <b>anhebt</b>, etwa die Erwärmung am Tag, eine Kaltfront, Seewind oder Hügel. Ein typisches Gewitter durchläuft drei Phasen:</p>
<ol>
<li><b>Cumulusphase</b>: Cumulus wächst zu hohem Cumulus congestus mit scharf umrissenen Blumenkohlkuppen.</li>
<li><b>Reifephase</b>: Die Spitze gefriert und breitet sich zu einem Amboss aus; die Wolke ist jetzt ein Cumulonimbus. Starkregen, Blitze, Böen und manchmal Hagel treten auf.</li>
<li><b>Auflösungsphase</b>: Abwinde gewinnen die Oberhand, der Regen lässt nach, und der Amboss treibt davon, manchmal mit Mammatus darunter.</li>
</ol>
<h2>Warnzeichen am Himmel</h2>
<div class="table-scroll"><table>
<tr><th>Was du siehst</th><th>Was es bedeutet</th></tr>
<tr><td>Altocumulus castellanus am Morgen</td><td>Labile Höhenluft; später Gewitter möglich</td></tr>
<tr><td>Schnell aufschießender Cumulus, Pileus-Kappen</td><td>Kräftige Aufwinde; bald kann sich ein Gewitter bilden</td></tr>
<tr><td>Amboss breitet sich über dir aus</td><td>Ein Cumulonimbus ist in der Nähe, möglicherweise stromaufwärts</td></tr>
<tr><td>Böenkragen am Horizont</td><td>Böenfront: starker Wind und Starkregen innerhalb von Minuten</td></tr>
<tr><td>Abgesenkte, rotierende Wallwolke</td><td>Mögliche Superzelle; in manchen Regionen Tornadogefahr</td></tr>
<tr><td>Dunkle, grünliche Färbung unter dem Gewitter</td><td>Oft bei sehr mächtigen Gewittern, manchmal mit Hagel</td></tr>
<tr><td>Mammatus unter einem Amboss</td><td>Ein kräftiges Gewitter ist oder war in der Nähe</td></tr>
</table></div>
<h2>Donner und Blitz</h2>
<p>Wenn du Donner hörst, bist du nah genug, um vom Blitz getroffen zu werden, der deutlich über 10 km vom Gewitter entfernt einschlagen kann. Zähle die Sekunden zwischen Blitz und Donner: Geteilt durch 3 ergibt Kilometer, geteilt durch 5 Meilen. Eine kurze und schrumpfende Pause bedeutet, dass das Gewitter nah ist und näher kommt.</p>
<h2>Was du tun solltest</h2>
<ol class="checks">
<li><b>Geh nach drinnen</b> in ein festes Gebäude oder in ein Auto mit festem Dach und geschlossenen Fenstern.</li>
<li><b>Meide</b> offenes Feld, Hügelkuppen, Gewässer, einzeln stehende Bäume, Metallzäune und kleine Unterstände.</li>
<li><b>Bleib drinnen</b>, bis nach dem letzten Donner etwas Zeit vergangen ist; viele Wetterdienste empfehlen etwa 30 Minuten.</li>
<li><b>Fahr nie</b> durch überflutete Straßen.</li>
<li><b>Halte dich an offizielle Warnungen</b> deines nationalen Wetterdienstes, der Radar und Beobachtungen nutzt, die kein Foto ersetzen kann.</li>
</ol>
<h2>Wo und wann Gewitter entstehen</h2>
<p>Gewitter sind in warmen, feuchten Jahreszeiten und über Land am Nachmittag und Abend am häufigsten, wenn die Erwärmung am Tag ihren Höhepunkt erreicht. Über dem Meer treten sie oft nachts am häufigsten auf. Berge und Küsten können Tag für Tag an denselben Stellen Gewitter auslösen.</p>
<h2>Unwetter</h2>
<p>Manche Gewitter werden zu Unwettern mit großem Hagel, schweren Sturmböen, Sturzfluten oder Tornados. Superzellen, langlebige Gewitter mit rotierendem Aufwind, sind am gefährlichsten. Unwetterwarnungen werden von offiziellen Diensten herausgegeben; dieser Ratgeber hilft beim Erkennen von Wolken, nicht bei der Entscheidung, wann es sicher ist.</p>
<h2>Gewitter sicher beobachten</h2>
<p>Die beste Sicht auf Gewitter hast du aus der Ferne, ab etwa 30 km, wo der ganze Turm samt Amboss zu sehen ist. Fotografiere aus einem Unterstand, halte dir einen Fluchtweg frei und geh, bevor das Gewitter eintrifft. Bist du in Sicherheit, hilft dir Cloud Identifier zu verstehen, was du fotografiert hast, vom Böenkragen bis zu Mammatus, und beantwortet Rückfragen im Chat.</p>""",
     faq=[("Woran erkenne ich, dass ein Gewitter kommt?", "Achte auf Cumulus, der schnell zu hohen Türmen wächst, einen Amboss, der sich über dir ausbreitet, einen dunkler werdenden Himmel, einen Böenkragen, plötzliche kühle Böen und Donner. Prüf die offiziellen Warnungen."),
          ("Welche Wolken sind Gewitterwolken?", "Cumulonimbus. Gewitter wachsen aus Cumulus congestus, und Erscheinungen wie Amboss, Böenkragen, Wallwolke und Mammatus gehören dazu."),
          ("Wie weit ist ein Gewitter entfernt?", "Zähle die Sekunden zwischen Blitz und Donner und teile durch 3 für Kilometer (oder durch 5 für Meilen). Hörst du überhaupt Donner, such Schutz.")],
     related=["cumulonimbus", "shelf-cloud", "mammatus"]),

dict(key="cloud-altitude-levels", kind="k3", lang="de", path="/de/ratgeber/wolkenstockwerke/",
     title="Wolkenstockwerke: hohe, mittelhohe und tiefe Wolken erklärt",
     desc="Wie hoch sind Wolken? Die drei Wolkenstockwerke mit Höhen für polare, gemäßigte und tropische Regionen und einfache Wege, die Wolkenhöhe selbst zu schätzen.",
     h1="Wolkenstockwerke",
     intro="Meteorologen teilen Wolken nach der Höhe ihrer Basis in drei Stockwerke ein: hoch, mittelhoch und tief. Manche Wolken wie der Cumulonimbus reichen durch alle drei.",
     facts=[],
     body="""<h2>Die drei Stockwerke (étages)</h2>
<p>Der Internationale Wolkenatlas der WMO teilt die untere Atmosphäre in drei sich überlappende Stockwerke ein, manchmal étages genannt. Ihre Höhe hängt von der geografischen Breite ab, denn die Troposphäre ist über den warmen Tropen mächtiger und über den kalten Polen flacher.</p>
<div class="table-scroll"><table>
<tr><th>Stockwerk</th><th>Polarregionen</th><th>Gemäßigte Breiten</th><th>Tropen</th></tr>
<tr><td>Hoch</td><td>3–8 km</td><td>5–13 km</td><td>6–18 km</td></tr>
<tr><td>Mittelhoch</td><td>2–4 km</td><td>2–7 km</td><td>2–8 km</td></tr>
<tr><td>Tief</td><td>Boden–2 km</td><td>Boden–2 km</td><td>Boden–2 km</td></tr>
</table></div>
<p>Die Bereiche überlappen sich, und echte Wolken halten sich nicht immer daran. Betrachte sie als typische Werte, nicht als feste Grenzen.</p>
<h2>Welche Wolken in welchem Stockwerk liegen</h2>
<ul>
<li><b>Hohe Wolken:</b> Cirrus, Cirrocumulus, Cirrostratus. Aus Eis, dünn und weiß.</li>
<li><b>Mittelhohe Wolken:</b> Altocumulus, Altostratus und Nimbostratus (dessen Basis meist bis ins tiefe Stockwerk reicht).</li>
<li><b>Tiefe Wolken:</b> Stratocumulus, Stratus.</li>
<li><b>Wolken mit vertikaler Entwicklung:</b> Cumulus und Cumulonimbus haben eine tiefe Basis, können aber durch das mittlere und hohe Stockwerk wachsen. Die Spitze eines Cumulonimbus kann 12 bis 18 km erreichen.</li>
</ul>
<h2>Über dem Wetter</h2>
<p>Einige Wolkenarten bilden sich weit oberhalb der Troposphäre. <b>Perlmuttwolken (polare Stratosphärenwolken)</b> entstehen in Polarwintern in etwa 15 bis 30 km Höhe und schimmern in Perlmuttfarben. <b>Leuchtende Nachtwolken</b> bilden sich in rund 80 km Höhe in der Mesosphäre und leuchten in Sommernächten.</p>
<h2>So schätzt du die Wolkenhöhe</h2>
<ol class="checks">
<li><b>Struktur:</b> Faserige, seidige oder eisig wirkende Wolken sind hoch; Wolken mit scharfen, klumpigen Rändern sind tiefer.</li>
<li><b>Test mit ausgestrecktem Arm:</b> Vergleiche bei aufgelockerten Wolken ein Element mit deinen Fingern. Kleiner als ein kleiner Finger ist meist hoch, ein bis drei Finger mittelhoch, größer tief.</li>
<li><b>Orientierungspunkte:</b> Wolken, die Hügelkuppen, Türme oder hohe Gebäude verdecken, sind tief.</li>
<li><b>Geschwindigkeit:</b> Tiefe Wolken scheinen schneller zu ziehen als hohe, selbst bei ähnlicher Windgeschwindigkeit.</li>
<li><b>Abendlicht:</b> Hohe Wolken bleiben nach Sonnenuntergang länger beleuchtet als tiefe.</li>
<li><b>Berechnung:</b> Für Cumulus schätzt der Wolkenbasis-Rechner die Basis aus Temperatur und Taupunkt, mit etwa 125 m pro °C Differenz.</li>
</ol>
<h2>Die Höhe ändert sich mit der Jahreszeit</h2>
<p>Wolkenhöhen schwanken auch übers Jahr. An heißen Sommertagen liegt die Cumulusbasis oft höher als im Frühling, weil die bodennahe Luft im Verhältnis zu ihrer Temperatur trockener ist. Im Winter ist die ganze Troposphäre flacher, und hohe Wolken bilden sich tiefer.</p>
<h2>Warum die Höhe wichtig ist</h2>
<p>Die Höhe verrät, woraus eine Wolke besteht und wie sie entstanden ist. Hohe Wolken bestehen aus Eis und bringen meist keinen Niederschlag bis zum Boden; tiefe, dicke Wolken bestehen aus Wasser und tun das oft. In der Luftfahrt ist die Höhe der tiefsten nennenswerten Wolkenschicht, die Hauptwolkenuntergrenze (englisch ceiling), ein zentraler Sicherheitswert, der an Flughäfen mit Geräten namens Ceilometer gemessen wird.</p>
<h2>Die Höhe in der App</h2>
<p>Wenn du mit Cloud Identifier ein Foto vom Himmel machst, enthält die Antwort die typische Höhe der erkannten Wolkenart, zusammen mit dem angedeuteten Wetter und einer Beschreibung. Das ist ein typischer Bereich für diese Art, keine Messung der Wolke auf deinem Foto.</p>""",
     faq=[("Wie hoch sind Wolken?", "In gemäßigten Breiten haben tiefe Wolken ihre Basis unter etwa 2 km, mittelhohe Wolken etwa 2 bis 7 km und hohe Wolken etwa 5 bis 13 km. Cumulonimbus kann von Bodennähe bis 12 km oder höher reichen."),
          ("Welche Wolken sind am höchsten?", "Unter den gewöhnlichen Wolken Cirrus, Cirrocumulus und Cirrostratus sowie die Spitzen von Cumulonimbus. Darüber liegen Perlmuttwolken in der Stratosphäre und leuchtende Nachtwolken in etwa 80 km Höhe."),
          ("Wie kann ich die Höhe einer Wolke schätzen?", "Nutze Struktur, Größe bei ausgestrecktem Arm, Orientierungspunkte und Licht. Für Cumulus multiplizierst du die Differenz aus Temperatur und Taupunkt mit etwa 125 m pro °C.")],
     related=["cloud-types-chart", "how-to-identify-clouds", "noctilucent"]),

dict(key="cloud-photography-tips", kind="k3", lang="de", path="/de/ratgeber/wolken-fotografieren/",
     title="Wolken fotografieren: Tipps für tolle Himmelsfotos",
     desc="Wolken fotografieren mit Handy und Kamera: Licht, Belichtung, Polfilter, Bildaufbau, Zeitraffer und Sicherheit, plus Fotos, die sich leicht bestimmen lassen.",
     h1="Wolken fotografieren",
     intro="Wolken kosten nichts, verändern sich ständig und sind überall zu sehen. Diese Tipps helfen dir, mit Handy oder Kamera bessere Himmelsfotos zu machen, die sich später auch leichter bestimmen lassen.",
     facts=[],
     body="""<h2>Licht ist alles</h2>
<ul>
<li><b>Goldene Stunde</b>, die Stunde nach Sonnenaufgang und vor Sonnenuntergang, bringt warme Farben und Seitenlicht, das Form und Struktur der Wolken zeigt.</li>
<li><b>Blaue Stunde und Dämmerung</b> sind ideal für hohe Wolken, die nach Sonnenuntergang leuchten, und im Sommer für leuchtende Nachtwolken.</li>
<li><b>Mittagslicht</b> ist härter, aber gut für knackig weiße Cumuluswolken vor tiefem Blau.</li>
<li><b>Seitenlicht</b> zeigt Relief; <b>Gegenlicht</b> erzeugt Silberränder und Sonnenstrahlen durch Lücken.</li>
</ul>
<h2>Belichtung</h2>
<p>Heller Himmel täuscht Kameras. Tippe auf dem Handydisplay auf die Wolken, um Fokus und Belichtung zu setzen, und zieh die Belichtung dann etwas herunter, damit die hellen Bereiche Zeichnung behalten. An einer Kamera nutzt du die Belichtungskorrektur oder prüfst das Histogramm. Bei Sonnenuntergängen belichtest du auf den Himmel und lässt das Land in die Silhouette fallen. Fotografiere in RAW, wenn dein Gerät das kann, um Lichter später zurückzuholen.</p>
<h2>Polfilter und andere Filter</h2>
<p>Ein <b>Zirkular-Polfilter</b> vertieft das Himmelsblau und lässt weiße Wolken hervortreten, am stärksten etwa 90° von der Sonne entfernt. Setz ihn bei Weitwinkelobjektiven vorsichtig ein, denn der Himmel kann sonst ungleichmäßig wirken. Manche Clip-Polfilter fürs Handy funktionieren gut.</p>
<h2>Bildaufbau</h2>
<ol class="checks">
<li><b>Nimm Horizont oder einen Orientierungspunkt mit</b> als Maßstab; ein Baum, ein Gebäude oder ein Berg zeigt, wie groß und hoch die Wolke ist.</li>
<li><b>Leg den Horizont tief</b>, damit der Himmel den Großteil des Bildes füllt.</li>
<li><b>Such führende Linien</b>: Wolkenstraßen, Kondensstreifen und Altocumulus-Reihen lenken den Blick.</li>
<li><b>Geh weitwinklig</b> für große Himmel und Gewitterstrukturen; nutze den <b>Zoom</b> für Details wie Pileus oder Kelvin-Helmholtz-Wellen.</li>
<li><b>Fotografiere senkrecht nach oben</b> für Muster wie Asperitas oder Schäfchenwolkenfelder.</li>
</ol>
<h2>Zeitraffer</h2>
<p>Wolken zeigen ihr Verhalten mit der Zeit: Cumulus wächst, Lentikulariswolken stehen still, Nebel fließt über Hügel. Die meisten Handys haben einen Zeitraffermodus. Nutze ein Stativ oder lehne das Handy an etwas Stabiles und nimm mindestens 10 bis 20 Minuten auf.</p>
<h2>Fotos, die sich leicht bestimmen lassen</h2>
<p>Willst du die Wolke später bestimmen, helfen ein paar Gewohnheiten sehr:</p>
<ul>
<li>Nimm einen <b>großen Himmelsausschnitt</b> auf, nicht nur einen winzigen Ausschnitt.</li>
<li>Nimm etwas <b>Horizont</b> mit, damit sich Größe und Höhe einschätzen lassen.</li>
<li>Vermeide die <b>Sonne direkt im Bild</b>, sie verursacht Blendflecken und dunkle Wolken.</li>
<li>Mach <b>ein paar Minuten später ein zweites Foto</b>, um zu zeigen, wie sich die Wolke verändert.</li>
<li>Notiere <b>Uhrzeit und Wetter</b>: Regen, Wind, Donner.</li>
</ul>
<p>Dann nimm das Foto in Cloud Identifier auf oder lade es hoch, um Wolkenart, angedeutetes Wetter, Höhe und eine Beschreibung zu sehen, und speichere es in deiner persönlichen Galerie, um deine eigene Wolkensammlung aufzubauen.</p>
<h2>Sicherheit</h2>
<p>Schau nie direkt in die Sonne, schon gar nicht durch ein Teleobjektiv oder einen Sucher. Jag keinen Gewittern ohne Erfahrung hinterher; fotografiere aus einem Unterstand oder aus der Ferne mit Fluchtweg. Blitze können weit vor dem Regen einschlagen. Hörst du Donner, geh nach drinnen.</p>""",
     faq=[("Wann ist die beste Zeit, um Wolken zu fotografieren?", "Die Stunde nach Sonnenaufgang und vor Sonnenuntergang, wenn tief stehende Sonne die Wolken seitlich anstrahlt und Farbe ins Bild bringt. Die Dämmerung eignet sich am besten für hohe, leuchtende Wolken."),
          ("Wie lasse ich Wolken auf Fotos hervortreten?", "Belichte etwas knapper, nutze einen Polfilter etwa 90° von der Sonne entfernt und nimm einen dunklen Vordergrund oder Horizont als Kontrast mit."),
          ("Wie fotografiere ich eine Wolke, um sie zu bestimmen?", "Nimm einen großen Himmelsausschnitt mit etwas Horizont auf, halte die Sonne aus dem Bild und mach ein paar Minuten später ein zweites Foto.")],
     related=["how-to-identify-clouds", "noctilucent", "cumulus"]),

dict(key="cloud-classification-history", kind="k3", lang="de", path="/de/ratgeber/geschichte-wolkenklassifikation/",
     title="Geschichte der Wolkenklassifikation: von Luke Howard zur WMO",
     desc="Wie die Wolken zu ihren Namen kamen: Luke Howards lateinische Einteilung von 1803, der erste Wolkenatlas von 1896 und das WMO-Update 2017 mit Asperitas.",
     h1="Die Geschichte der Wolkenklassifikation",
     intro="Wissenschaftliche Namen bekamen Wolken erst Anfang des 19. Jahrhunderts. Das heutige System wuchs aus den lateinischen Namen eines Amateurs zu einem internationalen Atlas, den die Weltorganisation für Meteorologie pflegt.",
     facts=[],
     body="""<h2>Vor den Namen</h2>
<p>Menschen haben schon immer Wolken beobachtet, um das Wetter einzuschätzen, und viele Kulturen hatten eigene Wörter für sie. Doch die meiste Zeit der Geschichte galten Wolken als zu wandelbar, um sie zu klassifizieren. Um 1802 schlug der französische Naturforscher Jean-Baptiste Lamarck eine Reihe französischer Wolkennamen vor, die sich aber nicht durchsetzten.</p>
<h2>Luke Howard, 1803</h2>
<p>In den Jahren 1802 und 1803 stellte <b>Luke Howard</b>, ein englischer Chemiker und Hobbymeteorologe, einen Aufsatz über die Modifikationen der Wolken vor. Seine zentrale Idee: Wolken verändern sich zwar ständig, treten aber in wenigen Grundformen auf, die sich benennen lassen, genau wie Pflanzen und Tiere im System von Linné. Er wählte <b>Latein</b>, die damalige internationale Sprache der Wissenschaft, damit die Namen überall verwendet werden konnten.</p>
<ul>
<li><b>Cirrus</b>: Fasern oder Haarlocken</li>
<li><b>Cumulus</b>: Haufen</li>
<li><b>Stratus</b>: Schichten</li>
<li><b>Nimbus</b>: Regenwolke</li>
</ul>
<p>Er kombinierte sie, um Übergangsformen zu beschreiben, etwa Cirrocumulus, Cirrostratus und Cumulostratus. Seine Namen wurden schnell populär, und der deutsche Dichter Goethe gehörte zu den Bewunderern seiner Arbeit.</p>
<h2>Auf dem Weg zu einem internationalen System</h2>
<p>Im 19. Jahrhundert wuchsen die Wetterbeobachtungsnetze, und Meteorologen brauchten Beobachter in verschiedenen Ländern, die Wolken gleich beschrieben. Der schwedische Meteorologe <b>Hugo Hildebrandsson</b> und der englische Meteorologe <b>Ralph Abercromby</b> arbeiteten an einer Klassifikation, die Höhenstockwerke und neue Gattungen wie Altocumulus und Altostratus ergänzte. Ihre Arbeit führte zum ersten <b>Internationalen Wolkenatlas</b>, der 1896 für das Internationale Meteorologische Komitee erschien, mit Farbfotografien und Illustrationen.</p>
<h2>Der Internationale Wolkenatlas der WMO</h2>
<p>Im 20. Jahrhundert folgten neue Ausgaben, vor allem 1932, 1956 und 1975 (mit einem Bildband II im Jahr 1987). Nach der Gründung der Weltorganisation für Meteorologie 1950 übernahm diese die Verantwortung für den Atlas. Das System, das sie festschrieb, ist bis heute in Gebrauch:</p>
<div class="table-scroll"><table>
<tr><th>Ebene</th><th>Beispiele</th></tr>
<tr><td>Gattungen (10)</td><td>Cirrus, Altocumulus, Cumulonimbus…</td></tr>
<tr><td>Arten</td><td>Lenticularis, castellanus, congestus…</td></tr>
<tr><td>Unterarten</td><td>Undulatus, radiatus, translucidus…</td></tr>
<tr><td>Sonderformen und Begleitwolken</td><td>Mamma, Virga, Arcus, Pileus…</td></tr>
<tr><td>Mutterwolken</td><td>Wolke, die aus einer anderen entstanden ist, z. B. Stratocumulus cumulogenitus</td></tr>
</table></div>
<h2>Die Online-Ausgabe von 2017</h2>
<p>2017 veröffentlichte die WMO einen neuen, vollständig online verfügbaren Internationalen Wolkenatlas. Er führte mehrere neue Begriffe ein, darunter:</p>
<ul>
<li><b>Asperitas</b>, eine Sonderform, vorgeschlagen nach Fotos von Hobby-Wolkenbeobachtern</li>
<li><b>Fluctus</b>, für Kelvin-Helmholtz-Wellen</li>
<li><b>Murus</b> (Wallwolke) und <b>cauda</b> (Schwanzwolke)</li>
<li><b>Cavum</b>, das Fallstreifenloch oder die „Hole-Punch“-Wolke</li>
<li><b>Volutus</b>, eine Art für Rollwolken</li>
<li><b>Homogenitus</b> und andere „besondere Wolken“, etwa Kondensstreifen und Wolken aus Industrie, Bränden (flammagenitus) und Wasserfällen</li>
</ul>
<p>Das Update zeigte, wie sehr die Fotografie und die vielen Menschen, die den Himmel fotografieren, Teil der Wolkenforschung geworden sind.</p>
<h2>Wolken benennen heute</h2>
<p>Dank Howards lateinischer Wortstämme ist ein Wolkenname eine kurze Beschreibung: Altostratus undulatus ist eine wellige Schicht im mittleren Stockwerk. Mit ein paar Wortstämmen verstehst du jeden Namen, den du hörst. Cloud Identifier nutzt diese Standardklassifikation; wenn du also den Himmel fotografierst, entspricht die genannte Art dem, was Meteorologen weltweit verwenden.</p>""",
     faq=[("Wer hat den Wolken ihre Namen gegeben?", "Luke Howard, ein englischer Chemiker und Hobbymeteorologe, gab den Wolken 1802–1803 ihre lateinischen Namen (Cirrus, Cumulus, Stratus, Nimbus)."),
          ("Was ist der Internationale Wolkenatlas?", "Das Referenzwerk, das Wolkennamen und Klassifikation festlegt. Die erste Ausgabe erschien 1896; heute pflegt ihn die Weltorganisation für Meteorologie, seit 2017 als vollständige Online-Ausgabe."),
          ("Wann wurden zuletzt neue Wolkenarten aufgenommen?", "In der Ausgabe 2017, die Begriffe wie Asperitas, fluctus, murus, cauda, cavum und volutus sowie besondere Wolken wie homogenitus ergänzte.")],
     related=["cloud-types-chart", "asperitas", "how-to-identify-clouds"]),
]
