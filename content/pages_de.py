# Deutsche Seiteninhalte für cloudidentifier.com. Allgemeine Meteorologie (Niveau Internationaler Wolkenatlas der WMO)
# mit ungefähren Werten; Aussagen zur App nur aus den Store-Einträgen und echten Screenshots.

PAGES = []

# ---------------------------------------------------------------- k1: die 10 Wolkenarten
PAGES += [
dict(key="cirrus", kind="k1", lang="de", path="/de/wolkenarten/cirrus/",
     title="Cirrus Wolken: Federwolken, Bedeutung und Wetter",
     desc="Cirruswolken sind dünne, faserige Eiswolken hoch am Himmel. So erkennst du Cirrus und Federwolken, was sie über das Wetter verraten und womit man sie verwechselt.",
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
     desc="Cirrocumulus bildet hoch oben feine weiße Rippen und Körnchen. So erkennst du die Wolke, unterscheidest sie von Altocumulus und deutest, was sie fürs Wetter heißt.",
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
     desc="Nimbostratus ist die dicke, dunkelgraue Wolke hinter langem Landregen oder Schneefall. So erkennst du sie, unterscheidest sie von Cumulonimbus und weißt, wie lange sie bleibt.",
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
     desc="Stratocumulus ist die häufigste Wolke der Erde: tiefe graue oder weiße Ballen und Walzen mit Lücken. So erkennst du sie, unterscheidest sie und deutest ihr Wetter.",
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
     desc="Cumuluswolken sind die weißen Quellwolken mit flacher Unterseite. Wie Cumulus entstehen, ihre Arten von humilis bis congestus und wann aus ihnen Gewitter werden.",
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
