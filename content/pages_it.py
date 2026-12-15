# Italian page content for cloudidentifier.com, translated from pages_en.py. General meteorology (WMO International
# Cloud Atlas level) with approximate ranges; app claims limited to the store listings and real screenshots.

PAGES = []

# ---------------------------------------------------------------- k1: the 10 cloud types
PAGES += [
dict(key="cirrus", kind="k1", lang="it", path="/it/tipi-di-nuvole/cirrus/",
     title="Cirrus (cirri): nuvole a filamenti, significato e tempo",
     desc="I cirri (Cirrus) sono nuvole di ghiaccio sottili e sfilacciate, altissime nel cielo. Come riconoscerli, cosa dicono sul tempo e con cosa si confondono.",
     h1="Cirrus (cirri)",
     intro="I cirri sono le striature bianche, sottili e simili a capelli che vedi altissime nel cielo, spesso in una bella giornata. Sono fatti solo di cristalli di ghiaccio e possono essere il primo segnale che il tempo sta per cambiare.",
     facts=[("Sigla", "Ci"), ("Altitudine", "Alta: circa 5–13 km (16.500–43.000 ft) alle medie latitudini"),
            ("Composizione", "Cristalli di ghiaccio"), ("Aspetto", "Filamenti bianchi, striature, uncini o ciuffi piumosi"),
            ("Precipitazioni", "Nessuna che arrivi al suolo"), ("Tempo", "Bello per ora; cirri in aumento possono precedere un fronte di 12–24 ore")],
     body="""<h2>Come riconoscere i cirri</h2>
<p>Il cirro (dal latino cirrus, «ricciolo di capelli») è il più alto tra i tipi di nuvole comuni. Si forma dove l’aria è molto sotto lo zero, quindi è fatto di cristalli di ghiaccio e non di goccioline d’acqua. Da qui il suo aspetto tipico: <b>filamenti fini, setosi e fibrosi</b> con bordi sfumati, di solito bianco brillante, senza ombreggiature sotto. La sera il cirro è spesso la prima nuvola a tingersi di giallo e rosso e l’ultima a spegnersi, perché è abbastanza alto da ricevere il sole anche quando per te è già tramontato.</p>
<ul>
<li>Filamenti bianchi separati, bande strette o chiazze</li>
<li>Una lucentezza setosa, simile a capelli</li>
<li>Elementi così sottili che il sole li attraversa senza attenuarsi</li>
<li>Striature quasi immobili mentre le nubi più basse scorrono via</li>
</ul>
<h2>Specie e varietà</h2>
<p>L’Atlante internazionale delle nubi descrive diverse specie. <b>Cirrus uncinus</b> ha estremità a uncino o a virgola: sono i classici cirri «a coda di cavallo» (in inglese mares’ tails), in cui i cristalli di ghiaccio cadono da una piccola testa e vengono spinti di lato da venti che cambiano con la quota. <b>Cirrus fibratus</b> è formato da filamenti quasi dritti o leggermente curvi, senza uncini. <b>Cirrus spissatus</b> è abbastanza denso da sembrare grigio controsole e spesso deriva dall’incudine di un temporale. <b>Cirrus castellanus</b> e <b>floccus</b> mostrano piccole torrette o ciuffi. Varietà come <b>radiatus</b> descrivono bande che sembrano convergere verso l’orizzonte.</p>
<h2>Cirri e tempo</h2>
<p>Pochi cirri sparsi in un cielo per il resto azzurro indicano di solito bel tempo. Lo schema da osservare è il <b>cambiamento nel tempo</b>. Se i cirri aumentano, si infittiscono e vengono seguiti da un velo lattiginoso di cirrostrato e poi da un altostrato grigio, probabilmente si avvicina un fronte caldo e pioggia o neve possono arrivare entro 12–24 ore circa. Il vecchio detto dei marinai inglesi «code di cavallo e squame di sgombro fanno ammainare le vele alle grandi navi» si riferisce proprio a questa sequenza. È un indizio, non una garanzia: molti cieli a cirri passano senza una goccia di pioggia.</p>
<p>Cirri densi che si allontanano da temporali lontani ti dicono che da qualche parte, sopravvento, c’è convezione profonda, anche se il tuo cielo resta sereno.</p>
<h2>Nuvole simili</h2>
<ul>
<li>Le <b>scie di condensazione</b> sono dritte, partono dietro un aereo e possono allargarsi in veli simili ai cirri. Le scie vecchie e allargate possono essere difficili da distinguere dai cirri naturali.</li>
<li>Il <b>cirrostrato</b> è un velo continuo e non un insieme di striature separate; cerca l’alone intorno al sole.</li>
<li>Il <b>cirrocumulo</b> mostra minuscoli granelli o increspature, non fibre.</li>
<li>L’<b>altostrato</b> è più grigio e più basso e attenua il sole invece di lasciarlo splendere nitido.</li>
</ul>
<h2>Quando e dove vederli</h2>
<p>I cirri compaiono in ogni stagione e clima, dai tropici alle regioni polari, dove possono formarsi più in basso perché l’aria è più fredda. Sono frequenti davanti ai sistemi perturbati e sottovento ai temporali.</p>
<h2>Consigli per le foto</h2>
<p>I cirri sono tenui, quindi esponi per il cielo e non per il suolo, e usa un filtro polarizzatore o il bordo di un cielo azzurro per aumentare il contrasto. Alba e tramonto regalano i colori migliori. Se non sei sicuro di avere davanti cirri, un cirrostrato o una vecchia scia di condensazione, scatta una foto con Cloud Identifier: ti dirà il tipo e il tempo che di solito porta.</p>""",
     faq=[("Cosa significano i cirri per il tempo?", "Cirri sparsi indicano di solito bel tempo per il momento. Cirri che aumentano e si infittiscono in un velo possono segnalare l’arrivo di un fronte caldo, con pioggia o neve entro circa un giorno."),
          ("A che altezza si trovano i cirri?", "In genere tra 5 e 13 km circa (16.500–43.000 ft) alle medie latitudini, più in alto ai tropici e più in basso vicino ai poli."),
          ("Perché i cirri sono sfilacciati?", "Sono fatti di cristalli di ghiaccio che cadono lentamente e vengono stirati da venti che cambiano velocità e direzione con la quota, creando striature e uncini."),
          ("Le «code di cavallo» sono cirri?", "Sì. È il nome popolare del Cirrus uncinus, la specie con le estremità a uncino o a virgola.")],
     related=["cirrostratus", "contrails", "clouds-and-weather-forecast"]),

dict(key="cirrocumulus", kind="k1", lang="it", path="/it/tipi-di-nuvole/cirrocumulus/",
     title="Cirrocumulus: il cielo a pecorelle, significato e riconoscimento",
     desc="Il cirrocumulo forma in alto il «cielo a pecorelle» di minuscole increspature bianche. Come riconoscerlo, distinguerlo dall’altocumulo e cosa dice sul tempo.",
     h1="Cirrocumulus (cirrocumuli)",
     intro="Il cirrocumulo è uno strato alto e sottile di minuscole nuvolette bianche disposte a increspature o granelli: il classico cielo a pecorelle. È uno dei tipi di nuvole meno comuni e raramente dura a lungo.",
     facts=[("Sigla", "Cc"), ("Altitudine", "Alta: circa 5–12 km (16.500–40.000 ft)"),
            ("Composizione", "Soprattutto cristalli di ghiaccio, a volte goccioline sopraffuse"),
            ("Aspetto", "Minuscoli granelli o increspature bianche senza ombreggiature"),
            ("Precipitazioni", "Nessuna"), ("Tempo", "Bello; può segnalare umidità in aumento in quota")],
     body="""<h2>Come riconoscere il cirrocumulo</h2>
<p>Cirrocumulus unisce «cirrus» (alto, di ghiaccio) e «cumulus» (mucchio). Si presenta come un velo sottile o una chiazza fatta di <b>nuvolette piccolissime</b>: granelli, increspature o minuscoli ciuffi tondeggianti, spesso disposti in file regolari. Le caratteristiche chiave sono dimensione e ombreggiatura. Ogni elemento è minuscolo e il cirrocumulo <b>non ha ombre grigie</b> sulla parte inferiore: è bianco o chiaro in modo uniforme.</p>
<ol class="checks">
<li><b>Prova delle dimensioni:</b> tendi il braccio. Ogni nuvoletta deve essere più stretta del mignolo. Se gli elementi sono larghi da uno a tre dita, probabilmente stai guardando un altocumulo.</li>
<li><b>Ombreggiatura:</b> il cirrocumulo è tutto bianco. L’altocumulo di solito ha parti più scure in ombra.</li>
<li><b>Trama:</b> spesso ricorda squame di pesce, increspature della sabbia o un fine nido d’ape.</li>
</ol>
<h2>Specie e varietà</h2>
<p>Le specie più comuni sono <b>stratiformis</b> (un velo esteso), <b>lenticularis</b> (lenti lisce, di solito vicino alle montagne), <b>castellanus</b> (piccole torrette) e <b>floccus</b> (piccoli ciuffi sfrangiati). La varietà <b>undulatus</b> mostra onde parallele e <b>lacunosus</b> una rete di piccoli fori rotondi. A volte si vede l’iridescenza, colori pastello vicino al sole, perché le nuvolette possono contenere goccioline piccole e uniformi.</p>
<h2>Perché dura poco</h2>
<p>Il cirrocumulo si forma spesso quando un sottile strato di aria alta e umida diventa leggermente instabile e si rimescola in cellette minuscole. Le eventuali goccioline sopraffuse tendono a congelare in fretta e la nuvola si trasforma allora in cirro o cirrostrato. Per questo il cielo a pecorelle si vede a volte solo per poco, prima che sfumi in un velo o in striature.</p>
<h2>Cirrocumulo e tempo</h2>
<p>Da solo, il cirrocumulo non porta pioggia. Indica che in quota c’è umidità e un po’ di instabilità. Quando compare insieme a cirri e cirrostrati in espansione, può far parte dello scudo di nubi alte davanti a un fronte caldo, e il tempo può guastarsi entro un giorno. Nel proverbio «cielo a pecorelle, acqua a catinelle» le «pecorelle» possono essere cirrocumuli o altocumuli; prendilo come un indizio e controlla le previsioni.</p>
<h2>Nuvole simili</h2>
<div class="table-scroll"><table>
<tr><th>Nuvola</th><th>Dimensione degli elementi</th><th>Ombreggiatura</th><th>Quota</th></tr>
<tr><td>Cirrocumulus</td><td>Più piccoli di un mignolo</td><td>Nessuna</td><td>Alta</td></tr>
<tr><td>Altocumulus</td><td>Circa 1–3 dita</td><td>Di solito un po’ di grigio</td><td>Media</td></tr>
<tr><td>Stratocumulus</td><td>Più grandi di un pugno</td><td>Grigia, spesso scura</td><td>Bassa</td></tr>
</table></div>
<p>Il cirro ha filamenti fibrosi invece di granelli e il cirrostrato è un velo liscio senza elementi visibili.</p>
<h2>Quando e dove vederlo</h2>
<p>Il cirrocumulo si osserva in tutto il mondo e in ogni stagione, ma è meno comune del cirro o dell’altocumulo e di solito copre solo una parte del cielo. Cercalo ai margini dei veli di nubi alte, spesso mescolato a cirri o cirrostrati, e ricontrolla dopo qualche minuto, perché il disegno cambia rapidamente.</p>
<h2>Consigli per le foto</h2>
<p>Usa lo zoom o ritaglia l’immagine per mostrare il disegno fine, e includi un bordo illuminato dal sole o una nuvola più bassa come riferimento. Il sole basso all’alba e al tramonto fa risaltare la trama. Se non sai se il tuo è un cielo a cirrocumuli o ad altocumuli, una foto in Cloud Identifier ti dà il tipo, la quota tipica e cosa suggerisce.</p>""",
     faq=[("Cos’è il cielo a pecorelle?", "Un cielo pieno di piccole nuvolette disposte con regolarità, simili a squame di pesce o a un gregge di pecore. Di solito si tratta di cirrocumuli o altocumuli."),
          ("Il cirrocumulo significa che arriva la pioggia?", "Non da solo. Può far parte della sequenza di nubi davanti a un fronte caldo, quindi conviene osservare se le nubi alte continuano a infittirsi."),
          ("Come distinguo il cirrocumulo dall’altocumulo?", "Gli elementi del cirrocumulo sono minuscoli (più stretti di un dito a braccio teso) e senza ombre. Quelli dell’altocumulo sono più grandi e di solito in parte grigi.")],
     related=["altocumulus", "cirrus", "how-to-identify-clouds"]),

dict(key="cirrostratus", kind="k1", lang="it", path="/it/tipi-di-nuvole/cirrostratus/",
     title="Cirrostratus: l’alone intorno al sole e cosa significa",
     desc="Il cirrostrato è un velo sottile e lattiginoso di nubi di ghiaccio che crea aloni intorno a sole e luna. Come riconoscerlo e perché precede pioggia o neve.",
     h1="Cirrostratus (cirrostrati)",
     intro="Il cirrostrato è un velo trasparente e biancastro di nubi di ghiaccio che può coprire tutto il cielo. Il suo segno più noto è un anello di luce intorno al sole o alla luna: l’alone di 22°.",
     facts=[("Sigla", "Cs"), ("Altitudine", "Alta: circa 5–12 km (16.500–40.000 ft)"),
            ("Composizione", "Cristalli di ghiaccio"), ("Aspetto", "Velo bianco lattiginoso e sottile, liscio o leggermente fibroso"),
            ("Precipitazioni", "Nessuna"), ("Tempo", "Spesso 12–24 ore prima di un fronte caldo")],
     body="""<h2>Come riconoscere il cirrostrato</h2>
<p>Il cirrostrato è così sottile che è facile non notarlo. Il cielo sembra semplicemente più pallido e lattiginoso di un cielo azzurro limpido, e il sole proietta ancora ombre. Cerca questi segni:</p>
<ul>
<li>Un <b>velo biancastro</b> su una parte o su tutto il cielo, senza elementi distinti</li>
<li>Il sole o la luna sono ben visibili, con il contorno netto</li>
<li>Un <b>alone</b>: un anello di luce a circa 22° dal sole o dalla luna (più o meno la larghezza di una mano aperta a braccio teso)</li>
<li>A volte fibre sottili o striature dentro il velo</li>
</ul>
<p>Gli aloni si formano quando la luce del sole viene rifratta da cristalli di ghiaccio esagonali. Vederne uno è un forte indizio che la nuvola è un cirrostrato. Puoi notare anche i pareli (punti luminosi ai due lati del sole) e degli archi, prodotti dagli stessi cristalli.</p>
<h2>Specie</h2>
<p><b>Cirrostratus fibratus</b> è un velo fibroso con sottili striature. <b>Cirrostratus nebulosus</b> è un velo liscio e uniforme, a volte così tenue che solo l’alone lo rivela. Le varietà <b>duplicatus</b> e <b>undulatus</b> descrivono veli a più strati o ondulati.</p>
<h2>Cirrostrato e tempo</h2>
<p>Il cirrostrato è la classica fase intermedia della sequenza di nubi davanti a un fronte caldo. Prima arrivano cirri sparsi, poi un velo di cirrostrato che si allarga, poi l’altostrato grigio che attenua il sole e infine il nembostrato basso e spesso, con pioggia o neve continua. Il detto popolare «cerchio lontano, pioggia vicina» riflette proprio questo: in questo schema l’alone compare spesso 12–24 ore prima delle precipitazioni. Molti aloni però non sono seguiti da pioggia, soprattutto se il velo non si infittisce. Osserva la tendenza e consulta una previsione ufficiale.</p>
<h2>Nuvole simili</h2>
<ul>
<li>L’<b>altostrato</b> è più grigio e spesso; il sole sembra dietro un vetro smerigliato, non ha contorno netto e non c’è alone.</li>
<li>Il <b>cirro</b> è fatto di filamenti separati con cielo azzurro in mezzo.</li>
<li><b>Foschia o fumo</b> possono anch’essi sbiancare il cielo, ma non producono aloni e vicino all’orizzonte appaiono spesso brunastri o giallastri.</li>
</ul>
<h2>Come cercare l’alone</h2>
<p>Mettiti all’ombra di un edificio in modo che il sole resti nascosto, poi guarda intorno. Un anello tenue alla distanza di una mano aperta a braccio teso, rossastro sul lato interno, conferma una nube di ghiaccio. Di notte, l’alone intorno a una luna luminosa funziona allo stesso modo.</p>
<h2>Quando e dove vederlo</h2>
<p>Il cirrostrato si osserva in tutto il mondo e in ogni stagione. Alle medie latitudini si vede soprattutto davanti ai sistemi frontali che arrivano da ovest. Può anche allargarsi dalle incudini dei grandi temporali.</p>
<h2>Consigli per le foto</h2>
<p>Per fotografare un alone, copri il sole con un edificio, un albero o la mano e usa un grandangolo: un alone di 22° è più grande di quanto la maggior parte delle persone si aspetti. Non guardare direttamente il sole. Una foto del velo in Cloud Identifier ti dirà se è un cirrostrato o il più spesso altostrato, e nella chat puoi fare altre domande sull’alone.</p>""",
     faq=[("Cosa significa l’alone intorno al sole?", "Significa che c’è una nube sottile di ghiaccio, di solito un cirrostrato. Compare spesso davanti a un fronte caldo, quindi pioggia o neve possono seguire entro un giorno, ma non sempre."),
          ("Come distinguo il cirrostrato dall’altostrato?", "Attraverso il cirrostrato il sole è nitido e proietta ombre, spesso con un alone. Attraverso l’altostrato il sole è attenuato e sfocato, senza alone."),
          ("Il cirrostrato porta pioggia?", "No. È troppo sottile e alto. L’eventuale pioggia arriva dopo, da nubi più basse e spesse, se giunge un fronte.")],
     related=["cirrus", "altostratus", "clouds-and-weather-forecast"]),

dict(key="altocumulus", kind="k1", lang="it", path="/it/tipi-di-nuvole/altocumulus/",
     title="Altocumulus: come riconoscere gli altocumuli e cosa significano",
     desc="Gli altocumuli sono banchi di nuvolette tondeggianti bianche e grigie a quota media. Impara a riconoscere l’Altocumulus, le sue specie e cosa dice sul tempo.",
     h1="Altocumulus (altocumuli)",
     intro="L’altocumulo è una nube di quota media fatta di banchi tondeggianti, rotoli o increspature, bianchi con ombre grigie. È una delle nuvole più comuni e più fotogeniche, soprattutto all’alba e al tramonto.",
     facts=[("Sigla", "Ac"), ("Altitudine", "Media: circa 2–7 km (6.500–23.000 ft)"),
            ("Composizione", "Soprattutto goccioline d’acqua, spesso sopraffuse"),
            ("Aspetto", "Nuvolette tondeggianti, rotoli o onde in banchi o strati"),
            ("Precipitazioni", "Raramente; a volte virga"), ("Tempo", "Di solito bello; il castellanus può annunciare temporali più tardi")],
     body="""<h2>Come riconoscere l’altocumulo</h2>
<p>L’altocumulo («mucchio alto», anche se è una nube media) forma strati o banchi composti da molti elementi distinti: masse tondeggianti, rotoli, fiocchi o onde. Di solito sono bianchi con un po’ di <b>ombreggiatura grigia</b> e spesso allineati in file o bande.</p>
<ol class="checks">
<li><b>Dimensioni:</b> a braccio teso, la maggior parte degli elementi è larga da uno a tre dita. Più piccoli significa cirrocumulo, più grandi stratocumulo.</li>
<li><b>Ombreggiatura:</b> una parte di ogni nuvoletta è grigia, a differenza del cirrocumulo tutto bianco.</li>
<li><b>Varchi:</b> tra gli elementi si vede spesso cielo azzurro o nubi più alte.</li>
<li><b>Colore al crepuscolo:</b> all’alba e al tramonto l’altocumulo si accende di arancio e rosa in modo spettacolare.</li>
</ol>
<h2>Specie e varietà</h2>
<ul>
<li><b>Altocumulus stratiformis:</b> un ampio strato di nuvolette, la forma più comune.</li>
<li><b>Altocumulus lenticularis:</b> forme lisce a lente o a mandorla, create dalle onde dell’aria sopra le montagne. Vedi nubi lenticolari.</li>
<li><b>Altocumulus castellanus:</b> piccole torrette che salgono da una base comune. In una mattina calda e umida indica aria instabile alle quote medie e può essere un primo segnale di temporali pomeridiani.</li>
<li><b>Altocumulus floccus:</b> ciuffi sfrangiati, spesso con virga che pende sotto.</li>
<li>Tra le varietà ci sono <b>undulatus</b> (onde), <b>radiatus</b> (file), <b>lacunosus</b> (fori) e <b>translucidus</b>/<b>opacus</b> (sottile o spesso).</li>
</ul>
<p>La <b>corona</b>, anelli colorati stretti intorno al sole o alla luna, e l’<b>iridescenza</b> sono frequenti negli altocumuli sottili, perché le loro goccioline sono piccole e di dimensioni simili.</p>
<h2>Altocumulo e tempo</h2>
<p>La maggior parte dei cieli ad altocumuli accompagna un tempo stabile, oppure variabile ma asciutto. Alcuni schemi meritano attenzione. Altocumuli che si infittiscono e si fondono in uno strato grigio possono far parte di un fronte in arrivo. Castellanus o floccus in una calda mattina d’estate suggeriscono che l’atmosfera è instabile e che più tardi possono svilupparsi temporali. Gli altocumuli lenticolari indicano venti forti in quota sopra colline o montagne. Come sempre, sono indizi, non una previsione.</p>
<h2>Nuvole simili</h2>
<div class="table-scroll"><table>
<tr><th>Nuvola</th><th>Quota</th><th>Dimensione degli elementi a braccio teso</th></tr>
<tr><td>Cirrocumulus</td><td>Alta</td><td>Più piccoli di un mignolo, senza ombre</td></tr>
<tr><td>Altocumulus</td><td>Media</td><td>Circa 1–3 dita, un po’ d’ombra</td></tr>
<tr><td>Stratocumulus</td><td>Bassa</td><td>Grandi come un pugno o più, grigi</td></tr>
</table></div>
<p>Tra gli esempi di questo sito c’è un vero risultato Altocumulus fotografato al tramonto, con la descrizione dell’app su tipo, tempo e altitudine.</p>
<h2>Quando e dove vederlo</h2>
<p>L’altocumulo è comune in tutte le stagioni e in tutti i climi. Alle medie latitudini compare spesso nel tempo variabile tra un fronte e l’altro, nelle mattine d’estate prima dei temporali e sottovento alle montagne sotto forma di nubi lenticolari. Può presentarsi insieme a quasi ogni altro tipo di nuvola, quindi cerca lo strato di banchi tondeggianti a quota media, sopra eventuali cumuli o stratocumuli bassi e sotto i cirri sfilacciati. Essendo fatto di goccioline piccole, all’alba e al tramonto regala spesso i colori più vivi di tutte le nuvole.</p>
<h2>Consigli per le foto</h2>
<p>Le foto migliori di altocumuli si scattano nei 20 minuti intorno all’alba e al tramonto, quando la parte inferiore è illuminata. Usa un grandangolo per mostrare il disegno nel cielo e includi l’orizzonte come riferimento. Cloud Identifier sa distinguere l’altocumulo dalle nuvole simili con una sola foto.</p>""",
     faq=[("Che tempo portano gli altocumuli?", "Di solito tempo bello o variabile. Altocumuli che si infittiscono possono precedere un fronte, e i castellanus a torrette in una mattina calda possono significare temporali più tardi."),
          ("A che altezza si trovano gli altocumuli?", "Circa tra 2 e 7 km (6.500–23.000 ft), a seconda della latitudine e della stagione."),
          ("Che differenza c’è tra altocumulo e cirrocumulo?", "L’altocumulo è più basso e le sue nuvolette sono più grandi (da uno a tre dita a braccio teso) e in parte grigie. Il cirrocumulo è più alto, con minuscoli granelli bianchi.")],
     related=["cirrocumulus", "stratocumulus", "lenticular"]),

dict(key="altostratus", kind="k1", lang="it", path="/it/tipi-di-nuvole/altostratus/",
     title="Altostratus: cielo grigio, sole velato e pioggia in arrivo",
     desc="L’altostrato è uno strato grigio di quota media che fa sembrare il sole dietro un vetro smerigliato. Come riconoscerlo e perché precede spesso la pioggia.",
     h1="Altostratus (altostrati)",
     intro="L’altostrato è uno strato di nubi grigio o bluastro che copre gran parte o tutto il cielo, attraverso il quale il sole appare come dietro un vetro smerigliato. Di solito è il segnale che sta arrivando una perturbazione.",
     facts=[("Sigla", "As"), ("Altitudine", "Media: base circa 2–7 km (6.500–23.000 ft), spesso spessa diversi km"),
            ("Composizione", "Goccioline d’acqua e cristalli di ghiaccio"), ("Aspetto", "Strato grigio o bluastro uniforme; sole slavato"),
            ("Precipitazioni", "Possibile pioggia o neve leggera, spesso virga"), ("Tempo", "Precede spesso pioggia o neve continua")],
     body="""<h2>Come riconoscere l’altostrato</h2>
<p>L’altostrato è una delle nuvole meno spettacolari, ma una delle più utili per leggere il tempo. È uno <b>strato grigio o grigio-bluastro senza dettagli</b> che può estendersi fino all’orizzonte. La prova decisiva è il sole:</p>
<ul>
<li>Il sole o la luna si vedono solo come un <b>disco tenue e sfocato</b>, «come attraverso un vetro smerigliato».</li>
<li>Gli oggetti al suolo <b>non proiettano ombre nette</b>.</li>
<li><b>Non c’è alone</b>: gli aloni richiedono il velo di ghiaccio più sottile del cirrostrato.</li>
<li>Le parti più spesse possono nascondere del tutto il sole.</li>
</ul>
<h2>Varietà</h2>
<p>L’altostrato non ha specie, solo varietà: <b>translucidus</b> (abbastanza sottile da mostrare il sole), <b>opacus</b> (abbastanza spesso da nasconderlo), <b>duplicatus</b> (più di uno strato), <b>undulatus</b> (ondulato) e <b>radiatus</b> (a bande). Presenta spesso particolarità come la <b>virga</b> (precipitazione che evapora prima di toccare il suolo) o le <b>mamma</b> sulla parte inferiore.</p>
<h2>Come si forma</h2>
<p>L’altostrato si forma quando una grande massa d’aria viene sollevata lentamente su un’area vasta, tipicamente lungo un fronte caldo, dove l’aria calda e umida scivola sopra quella più fredda. Poiché il sollevamento è dolce ed esteso, la nube forma uno strato e non dei cumuli. Spesso nasce da un cirrostrato che si infittisce e può ispessirsi e abbassarsi ancora fino a diventare nembostrato.</p>
<h2>Altostrato e tempo</h2>
<p>Tra tutte le nubi medie, l’altostrato è quella più legata alle precipitazioni in arrivo. Nella classica sequenza del fronte caldo, il cielo passa dai cirri al cirrostrato (alone), poi all’altostrato (sole slavato) e quindi al nembostrato con pioggia o neve continua, a volte nel giro di poche ore. Pioggia o neve leggera possono cadere anche dall’altostrato stesso. Se noti il sole che svanisce dietro un velo grigio sempre più spesso e la base delle nubi che si abbassa, è il momento giusto per controllare le previsioni. L’altostrato può anche formarsi dall’incudine di un temporale che si allarga, o restare dietro un fronte senza produrre granché.</p>
<h2>Nuvole simili</h2>
<ul>
<li><b>Cirrostrato:</b> più sottile e bianco, il sole è nitido, le ombre sono visibili, spesso c’è un alone.</li>
<li><b>Nembostrato:</b> più scuro e basso, con base sfrangiata e precipitazioni continue; il sole è completamente nascosto.</li>
<li><b>Strato:</b> più basso, nasconde spesso le cime delle colline e porta pioviggine più che pioggia. In una giornata di strato basso la nube sembra vicina; l’altostrato appare lontano e uniforme.</li>
</ul>
<h2>Quando e dove vederlo</h2>
<p>Alle medie latitudini l’altostrato è più comune in autunno, inverno e primavera, quando i sistemi frontali passano più spesso. Può coprire migliaia di chilometri quadrati, quindi se nel giro di qualche ora tutto il cielo diventa grigio in modo uniforme, l’altostrato è un candidato probabile.</p>
<h2>Consigli per le foto</h2>
<p>Da solo, l’altostrato è difficile da rendere interessante. Includi il sole slavato (con prudenza: non fissarlo) e qualcosa al suolo che mostri la luce smorzata. Un time-lapse di un cielo che passa da cirrostrato ad altostrato è un ottimo modo per documentare l’arrivo di un fronte. Una foto in Cloud Identifier ti dice se sei sotto un altostrato o un nembostrato e cosa aspettarti dopo.</p>""",
     faq=[("L’altostrato significa pioggia?", "Spesso sì. Arriva frequentemente qualche ora prima della pioggia o della neve continua di un fronte in avvicinamento, e da esso possono cadere precipitazioni leggere."),
          ("Perché il sole sembra sfocato attraverso l’altostrato?", "La nube è abbastanza spessa da diffondere gran parte della luce, quindi il sole appare come un disco tenue senza bordo netto, come dietro un vetro smerigliato."),
          ("Che differenza c’è tra altostrato e nembostrato?", "Il nembostrato è più basso, più scuro e più spesso, nasconde del tutto il sole e porta precipitazioni continue. L’altostrato lascia ancora intravedere il sole.")],
     related=["cirrostratus", "nimbostratus", "rain-clouds"]),
]

PAGES += [
dict(key="nimbostratus", kind="k1", lang="it", path="/it/tipi-di-nuvole/nimbostratus/",
     title="Nimbostratus: la nuvola grigia della pioggia continua",
     desc="Il nembostrato è la nube spessa e grigio scuro dietro lunghe giornate di pioggia o neve. Come riconoscerlo, come si distingue dal cumulonembo e quanto dura.",
     h1="Nimbostratus (nembostrati)",
     intro="Il nembostrato è lo strato spesso e grigio scuro che porta ore di pioggia o neve continua. Quando è sopra di te, tutto il cielo appare spento e il sole è completamente nascosto.",
     facts=[("Sigla", "Ns"), ("Altitudine", "Base di solito bassa (sotto i 2 km circa), sommità spesso a 3–6 km o più"),
            ("Composizione", "Goccioline d’acqua, gocce di pioggia, fiocchi di neve e cristalli di ghiaccio"),
            ("Aspetto", "Strato grigio scuro senza dettagli, con base sfrangiata e diffusa"),
            ("Precipitazioni", "Pioggia o neve continua"), ("Tempo", "Lunghi periodi di precipitazioni regolari")],
     body="""<h2>Come riconoscere il nembostrato</h2>
<p>Il nembostrato («strato di pioggia») è la nube da manuale delle giornate piovose. Copre tutto il cielo con uno strato <b>grigio scuro e uniforme</b>, abbastanza spesso da nascondere del tutto il sole. La base è diffusa, spesso sfocata dalla pioggia o dalla neve che cade, e sotto di essa vagano di frequente brandelli di nubi basse (detti pannus o, in gergo, «scud»).</p>
<ol class="checks">
<li><b>Niente sole:</b> non riesci a capire dove sia il sole.</li>
<li><b>Precipitazioni continue:</b> pioggia o neve che cade regolare, non a raffiche brevi.</li>
<li><b>Nessuna struttura:</b> niente torri, rotoli o banchi, solo un grigio uniforme.</li>
<li><b>Luce fioca:</b> la giornata sembra cupa anche a mezzogiorno.</li>
</ol>
<h2>Come si forma</h2>
<p>Il nembostrato si forma dove uno spesso strato di aria umida viene sollevato lentamente su un’area vasta, tipicamente lungo un fronte caldo o nel cuore di una depressione delle medie latitudini. Di solito nasce da un altostrato che si ispessisce e si abbassa. Anche se, a seconda della convenzione, è classificato come nube bassa o media, ha un grande spessore verticale: può estendersi per diversi chilometri in altezza, ed è per questo che produce così tante precipitazioni.</p>
<h2>Nembostrato e tempo</h2>
<p>Sotto un nembostrato puoi aspettarti <b>pioggia o neve regolare e moderata</b> che può durare diverse ore, a volte quasi tutto il giorno. Di solito non è accompagnata da fulmini, tuoni o grandine. Quando il fronte passa, la pioggia tende a smettere, il cielo può aprirsi e il vento spesso cambia direzione. In inverno il nembostrato è responsabile di molte nevicate prolungate, e quando in quota c’è uno strato caldo può portare anche pioggia congelantesi, quindi segui le allerte ufficiali.</p>
<h2>Nembostrato o cumulonembo?</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nimbostratus</th><th>Cumulonimbus</th></tr>
<tr><td>Forma</td><td>Strato piatto e uniforme</td><td>Torre enorme, spesso con incudine</td></tr>
<tr><td>Precipitazioni</td><td>Regolari, moderate, prolungate</td><td>Rovesci forti, brevi e intensi</td></tr>
<tr><td>Tuoni e grandine</td><td>Non tipici</td><td>Frequenti</td></tr>
<tr><td>Durata</td><td>Ore</td><td>Di solito meno di un’ora nello stesso punto</td></tr>
</table></div>
<p>A volte dei temporali possono essere inglobati in uno strato di nembostrato, nascosti alla vista. Se senti tuonare sotto un cielo grigio, consideralo un temporale e mettiti al riparo.</p>
<h2>Altre nuvole simili</h2>
<ul>
<li>L’<b>altostrato</b> è più sottile e più alto; il sole si intravede attraverso.</li>
<li>Anche lo <b>strato</b> è grigio e basso, ma più sottile, spesso di un grigio più chiaro, e porta pioviggine più che pioggia.</li>
<li>Lo <b>stratocumulo</b> ha grumi e varchi visibili.</li>
</ul>
<h2>Quando e dove vederlo</h2>
<p>Il nembostrato è più comune alle medie e alte latitudini, soprattutto nella metà fredda dell’anno, quando i sistemi frontali sono frequenti. Copre aree enormi in una volta, spesso centinaia di chilometri, ed è per questo che in una giornata di pioggia il cielo è grigio ovunque tu vada.</p>
<h2>Consigli per le foto</h2>
<p>Con il nembostrato conta l’atmosfera, non la forma. Cerca le scie di pioggia contro uno sfondo più scuro, le nubi basse sfrangiate che scorrono, o i riflessi sulle strade bagnate. Proteggi il telefono dalla pioggia. Se non sei sicuro che il cielo grigio sia un nembostrato o un altostrato, Cloud Identifier te lo dice da una foto e ti spiega cosa aspettarti.</p>""",
     faq=[("Che tempo portano i nembostrati?", "Pioggia o neve continua e regolare, che spesso dura diverse ore, di solito senza tuoni né grandine."),
          ("Il nembostrato è una nube bassa o media?", "La base è di solito bassa, ma è una nube spessa che attraversa i livelli medi. Fonti diverse lo indicano come basso o medio; l’OMM lo considera un genere di quota media con una base che spesso scende ai livelli bassi."),
          ("Il nembostrato può dare temporali?", "Non da solo, ma dei temporali possono essere nascosti dentro uno strato di nembostrato. Se senti tuonare, mettiti al riparo.")],
     related=["altostratus", "rain-clouds", "stratus"]),

dict(key="stratocumulus", kind="k1", lang="it", path="/it/tipi-di-nuvole/stratocumulus/",
     title="Stratocumulus: come riconoscere gli stratocumuli e il significato",
     desc="Lo stratocumulo è la nube più comune sulla Terra: grumi e rotoli bassi, grigi o bianchi, con varchi. Come riconoscerlo e distinguerlo dall’altocumulo.",
     h1="Stratocumulus (stratocumuli)",
     intro="Lo stratocumulo è uno strato basso di grumi, rotoli o banchi grigi e bianchi, spesso con cielo azzurro in mezzo. È il tipo di nuvola più diffuso sulla Terra, soprattutto sopra gli oceani.",
     facts=[("Sigla", "Sc"), ("Altitudine", "Bassa: base circa 0,5–2 km (1.500–6.500 ft)"),
            ("Composizione", "Goccioline d’acqua"), ("Aspetto", "Grumi, rotoli o banchi bianco-grigi in uno strato"),
            ("Precipitazioni", "Di solito nessuna; a volte pioviggine, pioggia o neve leggera"), ("Tempo", "Per lo più asciutto, spesso grigio; comune con tempo stabile")],
     body="""<h2>Come riconoscere lo stratocumulo</h2>
<p>Lo stratocumulo («mucchio a strati») sta a metà tra lo strato piatto e il cumulo gonfio. Forma uno strato o dei banchi composti da <b>grandi masse tondeggianti o rotoli</b>, dal bianco al grigio scuro, di solito uniti tra loro o separati da varchi stretti.</p>
<ul>
<li><b>Elementi grandi:</b> a braccio teso, ogni grumo è più largo di tre dita, spesso grande come un pugno o di più.</li>
<li><b>Ombre grigie:</b> parti della nube sono di un grigio più scuro, soprattutto al centro di ogni grumo.</li>
<li><b>Strato a sommità piatta:</b> a differenza del cumulo, gli elementi non si innalzano; le sommità sono tutte più o meno alla stessa quota.</li>
<li><b>Varchi:</b> tra i rotoli possono filtrare cielo azzurro o raggi di sole.</li>
</ul>
<h2>Specie e varietà</h2>
<p><b>Stratocumulus stratiformis</b> è uno strato esteso. <b>Lenticularis</b> forma lenti lisce nell’aria ondulata vicino alle colline. <b>Castellanus</b> mostra piccole torrette e può svilupparsi in cumuli. <b>Volutus</b> è una nube a rotolo lunga, bassa e orizzontale. Tra le varietà ci sono <b>opacus</b> (spesso, nasconde il sole), <b>translucidus</b> (sottile), <b>perlucidus</b> (con varchi), <b>undulatus</b> e <b>radiatus</b>. Tra gli esempi di questo sito c’è un vero risultato Stratocumulus dell’app.</p>
<h2>Come si forma</h2>
<p>Lo stratocumulo si forma spesso quando uno strato di aria umida si trova sotto un’inversione termica, uno strato in cui la temperatura aumenta con la quota e impedisce all’aria di salire oltre. Un leggero rimescolamento sotto l’inversione crea il disegno a grumi. Si forma anche quando i cumuli si allargano la sera, o quando uno strato si solleva e si rompe durante il giorno. Enormi distese di stratocumuli coprono parte degli oceani subtropicali, dove riflettono la luce del sole e aiutano a raffreddare il pianeta.</p>
<h2>Stratocumulo e tempo</h2>
<p>Lo stratocumulo significa di solito tempo <b>asciutto ma grigio</b>. Con l’alta pressione, in autunno e inverno, può persistere per giorni, una situazione che gli inglesi chiamano «anticyclonic gloom», il grigiore anticiclonico. Se è spesso può dare pioviggine, pioggia leggera o qualche fiocco di neve. In una giornata d’estate, uno stratocumulo che si rompe in cumuli separati indica che l’aria si sta scaldando e rimescolando. Da solo non è una nube temporalesca.</p>
<h2>Nuvole simili</h2>
<ul>
<li>L’<b>altocumulo</b> sembra simile ma è più alto e con elementi più piccoli (da uno a tre dita circa).</li>
<li>I <b>cumuli</b> sono separati, con sommità a cupola in crescita e base piatta.</li>
<li>Lo <b>strato</b> è uno strato grigio uniforme senza grumi.</li>
<li>Il <b>nembostrato</b> è più scuro, senza dettagli e porta pioggia continua.</li>
</ul>
<h2>Quando e dove vederlo</h2>
<p>Lo stratocumulo si vede quasi ovunque e in ogni stagione. È particolarmente comune sopra oceani e coste, in inverno con l’alta pressione, e la sera, quando i cumuli diurni si allargano e si appiattiscono.</p>
<h2>Consigli per le foto</h2>
<p>Lo stratocumulo dà il meglio quando il sole filtra e crea raggi crepuscolari, i fasci di luce che si aprono a ventaglio dai varchi della nube. Il sole basso fa risaltare il rilievo dei rotoli. Non sai se è uno stratocumulo o un altocumulo? Scatta una foto in Cloud Identifier e chiedi nella chat qual è la differenza.</p>""",
     faq=[("Gli stratocumuli portano pioggia?", "Di solito no. Uno stratocumulo spesso può dare pioviggine, pioggia leggera o qualche fiocco di neve, ma non precipitazioni intense."),
          ("Perché lo stratocumulo è così comune?", "Si forma facilmente sotto le inversioni termiche, molto diffuse sopra gli oceani e con l’alta pressione, quindi copre grandi aree del globo."),
          ("Come distinguo lo stratocumulo dall’altocumulo?", "Lo stratocumulo è più basso e i suoi grumi sembrano più grandi: più di tre dita a braccio teso. Gli elementi dell’altocumulo sono più piccoli.")],
     related=["altocumulus", "stratus", "cumulus"]),

dict(key="stratus", kind="k1", lang="it", path="/it/tipi-di-nuvole/stratus/",
     title="Stratus: strato grigio basso, pioviggine e nebbia",
     desc="Lo strato (Stratus) è una nube bassa, grigia e uniforme che nasconde le colline e porta pioviggine. Come riconoscerlo e il suo legame con la nebbia.",
     h1="Stratus (strati)",
     intro="Lo strato è una nube piatta, grigia e senza dettagli vicina al suolo: quella che in una mattina uggiosa nasconde le colline e gli edifici alti. La nebbia è semplicemente uno strato che tocca terra.",
     facts=[("Sigla", "St"), ("Altitudine", "Bassa: base da vicino al suolo a circa 0,5 km (1.500 ft)"),
            ("Composizione", "Goccioline d’acqua"), ("Aspetto", "Strato grigio uniforme, a volte brandelli sfrangiati"),
            ("Precipitazioni", "Pioviggine, neve granulosa leggera"), ("Tempo", "Grigio e umido; spesso si dissolve quando la giornata si scalda")],
     body="""<h2>Come riconoscere lo strato</h2>
<p>Lo strato (<b>stratus</b>, «strato») è il più basso dei tipi principali di nuvole. Forma un <b>velo grigio uniforme</b> con una base abbastanza regolare, molto vicina al suolo. Cerca:</p>
<ol class="checks">
<li><b>Base bassa:</b> edifici alti, torri o cime delle colline spariscono nella nube.</li>
<li><b>Nessuna struttura:</b> niente grumi, rotoli o varchi, solo uno strato grigio piatto.</li>
<li><b>Contorno del sole:</b> quando lo strato è sottile, il contorno del sole si vede nitido attraverso, ma senza alone.</li>
<li><b>Pioviggine:</b> goccioline fini e minuscole invece di gocce di pioggia.</li>
</ol>
<h2>Specie e varietà</h2>
<p><b>Stratus nebulosus</b> è lo strato liscio e uniforme. <b>Stratus fractus</b> è fatto di brandelli sfrangiati; quando scorrono sotto le nubi di pioggia vengono spesso chiamati «scud». Le varietà sono <b>opacus</b>, <b>translucidus</b> e <b>undulatus</b>.</p>
<h2>Come si forma</h2>
<p>Lo strato si forma quando l’aria vicino alla superficie si raffredda fino al punto di rugiada senza grandi movimenti verticali. Le cause più comuni sono:</p>
<ul>
<li><b>Nebbia che si solleva:</b> in una mattina calma la nebbia si scalda dal basso e sale formando uno strato.</li>
<li><b>Avvezione:</b> aria umida che scorre su un mare freddo o su un terreno freddo, come lungo molte coste.</li>
<li><b>Sollevamento orografico:</b> aria umida spinta dolcemente su per un pendio.</li>
<li><b>Raffreddamento da pioggia:</b> stratus fractus che si forma nell’aria umida sotto un nembostrato.</li>
</ul>
<h2>Strato e tempo</h2>
<p>Lo strato significa tempo <b>grigio, umido e spesso fresco</b>, ma non pioggia forte. Pioviggine, neve granulosa leggera o nulla del tutto sono la norma. Lo strato del mattino spesso si dissolve verso tarda mattinata o primo pomeriggio, quando il sole scalda il suolo, rompendosi prima in stratocumuli o cumuli. Lo strato costiero può resistere tutto il giorno, soprattutto a fine primavera e inizio estate. Lo strato basso è importante per l’aviazione, perché può ridurre visibilità e plafond delle nubi a livelli molto bassi.</p>
<h2>Strato e nebbia</h2>
<p>Nebbia e strato sono lo stesso tipo di nube. L’unica differenza è dove si trova la base: se la nube tocca il suolo e la visibilità scende sotto 1 km, è nebbia; se la base è sopra il suolo, è uno strato. Salendo in auto su una collina dentro le nubi basse, passi dallo strato sopra la testa alla nebbia tutt’intorno.</p>
<h2>Nuvole simili</h2>
<ul>
<li>Il <b>nembostrato</b> è più scuro e spesso e porta pioggia o neve continua.</li>
<li>L’<b>altostrato</b> è più alto, sembra più lontano e fa apparire il sole sfocato.</li>
<li>Lo <b>stratocumulo</b> ha grumi e varchi visibili.</li>
</ul>
<h2>Quando e dove vederlo</h2>
<p>Lo strato è comune lungo le coste con mari freddi, nelle valli dopo notti nebbiose e nelle zone collinari con aria umida. Si vede spesso nelle mattine d’autunno e d’inverno e, nelle aree costiere, nello «strato marino» di fine primavera e inizio estate.</p>
<h2>Consigli per le foto</h2>
<p>Lo strato è più suggestivo quando avvolge colline, ponti o grattacieli. Da una cima sopra lo strato puoi ottenere un «mare di nuvole». Nelle giornate grigie e piatte, punta su sagome e luce morbida. Una foto in Cloud Identifier distingue lo strato da altostrato e nembostrato e ti dice cosa aspettarti.</p>""",
     faq=[("Lo strato significa pioggia?", "Lo strato dà al massimo pioviggine, non vera pioggia. La pioggia continua arriva dal nembostrato, più spesso."),
          ("La nebbia è uno strato?", "Sì. La nebbia è una nube di tipo strato con la base al suolo. Quando la nebbia si solleva, diventa spesso uno strato basso."),
          ("Quando si dissolve lo strato?", "Nell’entroterra lo strato del mattino si dissolve spesso verso tarda mattinata o primo pomeriggio, quando il suolo si scalda. Lo strato costiero può durare tutto il giorno.")],
     related=["fog", "nimbostratus", "stratocumulus"]),

dict(key="cumulus", kind="k1", lang="it", path="/it/tipi-di-nuvole/cumulus/",
     title="Cumulus: le nuvole cumulo di bel tempo spiegate",
     desc="I cumuli (Cumulus) sono le nuvole bianche e gonfie con la base piatta. Come si formano, le specie da humilis a congestus e quando si trasformano in temporali.",
     h1="Cumulus (cumuli)",
     intro="I cumuli sono le classiche nuvole bianche e gonfie, con base grigia piatta e sommità tondeggianti simili a cavolfiori. Quelli piccoli indicano bel tempo; quelli alti e in crescita possono trasformarsi in rovesci e temporali.",
     facts=[("Sigla", "Cu"), ("Altitudine", "Base bassa, circa 0,5–2 km (1.500–6.500 ft); sommità da 1 a oltre 6 km"),
            ("Composizione", "Goccioline d’acqua (ghiaccio nella sommità di quelli alti)"),
            ("Aspetto", "Ammassi bianchi separati con base piatta e sommità a cupola"),
            ("Precipitazioni", "Nessuna dai cumuli piccoli; rovesci dal congestus"), ("Tempo", "Bello; una forte crescita può significare rovesci più tardi")],
     body="""<h2>Come riconoscere i cumuli</h2>
<p>Il cumulo («mucchio») è la nuvola che disegnano i bambini. È una <b>nube isolata e densa, dai contorni netti</b>, che cresce verso l’alto in cumuli, cupole o torri. Dove la colpisce il sole è di un bianco brillante; la <b>base è abbastanza piatta e più scura</b>. In una giornata tipica tutte le basi sono più o meno alla stessa quota, come se poggiassero su un ripiano invisibile.</p>
<h2>Come si formano i cumuli</h2>
<p>Quando il sole scalda il suolo, bolle di aria calda (termiche) salgono. Salendo si raffreddano e, a una certa quota, il vapore acqueo condensa in goccioline: lì si forma la base piatta. Questa quota, il livello di condensazione per sollevamento, si può stimare da temperatura e punto di rugiada; prova il calcolo della base delle nubi. I cumuli compaiono di solito in tarda mattinata, crescono nel pomeriggio e si dissolvono la sera, quando il riscaldamento si ferma.</p>
<h2>Specie: dal bel tempo ai rovesci</h2>
<div class="table-scroll"><table>
<tr><th>Specie</th><th>Aspetto</th><th>Tempo</th></tr>
<tr><td>Cumulus humilis</td><td>Piccolo, schiacciato, più largo che alto</td><td>Bel tempo</td></tr>
<tr><td>Cumulus mediocris</td><td>Altezza moderata, alto più o meno quanto largo</td><td>Di solito bello</td></tr>
<tr><td>Cumulus congestus</td><td>Torri alte a forma di cavolfiore</td><td>Possibili rovesci; può diventare cumulonembo</td></tr>
<tr><td>Cumulus fractus</td><td>Brandelli sfrangiati e strappati</td><td>Nube in formazione o in dissolvimento, o «scud» sotto la pioggia</td></tr>
</table></div>
<p>Tra le varietà c’è <b>radiatus</b> (cumuli allineati in file chiamate «strade di nubi»). Tra le particolarità ci sono il <b>pileus</b> (una cuffia liscia sopra una sommità in rapida crescita) e l’<b>arcus</b> (una mensola alla base quando il cumulo diventa temporale).</p>
<h2>Cumuli e tempo</h2>
<p>Piccoli cumuli humilis sparsi in una giornata di sole sono segno di bel tempo: l’aria si rimescola, ma uno strato stabile più in alto impedisce alle nubi di crescere. La chiave è osservare la <b>crescita verticale</b>. Se entro mezzogiorno le nubi sono più alte che larghe, con sommità dure e nette a cavolfiore (congestus), possono svilupparsi rovesci. Se le sommità cominciano a sembrare fibrose e si allargano in un’incudine, la nube è diventata un cumulonembo e sono possibili tuoni, fulmini, pioggia forte o grandine. Quando senti tuonare, entra al chiuso.</p>
<h2>Nuvole simili</h2>
<ul>
<li>Lo <b>stratocumulo</b> forma uno strato di grumi uniti con sommità piatte, non cupole separate.</li>
<li>L’<b>altocumulo</b> è più alto, con elementi molto più piccoli.</li>
<li>Il <b>cumulonembo</b> è un cumulo cresciuto fino a diventare un vero temporale, con sommità fibrosa o a incudine.</li>
</ul>
<h2>Quando e dove vederli</h2>
<p>I cumuli sono più comuni sulla terraferma nelle giornate calde e soleggiate di primavera ed estate, e sopra i mari caldi in ogni momento. Lungo le coste, grazie alla brezza di mare, durante il giorno i cumuli si formano spesso nell’entroterra mentre sulla spiaggia il cielo resta sereno.</p>
<h2>Consigli per le foto</h2>
<p>Fotografa i cumuli con il sole alle spalle per avere sommità bianche brillanti contro un blu intenso, oppure usa un polarizzatore. Un time-lapse mostra come crescono e si dissolvono. Tra gli esempi di questo sito c’è un vero risultato Cumulus di Cloud Identifier; scatta la tua foto e chiedi alla chat se le nubi sembrano destinate a crescere.</p>""",
     faq=[("Cosa significano i cumuli?", "Cumuli piccoli e piatti indicano bel tempo. Cumuli alti e in crescita (congestus) possono portare rovesci e trasformarsi in temporali più tardi nel corso della giornata."),
          ("Perché i cumuli hanno la base piatta?", "L’aria che sale raggiunge il suo livello di condensazione più o meno alla stessa quota in tutta la zona, quindi la nube si forma da lì in su e le basi risultano allineate."),
          ("A che altezza si trovano i cumuli?", "La base è di solito a circa 0,5–2 km dal suolo; quelli piccoli sono spessi qualche centinaio di metri, mentre il congestus può arrivare a 6 km o più."),
          ("I cumuli portano pioggia?", "I piccoli cumuli di bel tempo no. Il cumulus congestus può dare rovesci, e un cumulo che cresce fino a diventare cumulonembo porta pioggia forte e tuoni.")],
     related=["cumulonimbus", "stratocumulus", "pileus"]),

dict(key="cumulonimbus", kind="k1", lang="it", path="/it/tipi-di-nuvole/cumulonimbus/",
     title="Cumulonimbus: la nube temporalesca, l’incudine e la sicurezza",
     desc="Il cumulonembo è la nube del temporale: una torre con sommità a incudine che porta fulmini, pioggia forte, grandine e raffiche. Come riconoscerlo e proteggerti.",
     h1="Cumulonimbus (cumulonembi)",
     intro="Il cumulonembo è il re delle nuvole: una massa torreggiante che può estendersi da vicino al suolo fino alla sommità della troposfera. È l’unica nube che produce fulmini e tuoni e può portare pioggia forte, grandine e venti dannosi.",
     facts=[("Sigla", "Cb"), ("Altitudine", "Base bassa (spesso 0,5–2 km); sommità di solito a 10–15 km o più"),
            ("Composizione", "Goccioline d’acqua in basso, cristalli di ghiaccio nella parte alta"),
            ("Aspetto", "Torre enorme, spesso con sommità piatta a incudine che si allarga"),
            ("Precipitazioni", "Rovesci forti, grandine, a volte neve o graupel"), ("Tempo", "Temporali; mettiti al riparo")],
     body="""<h2>Come riconoscere il cumulonembo</h2>
<p>Il cumulonembo («nube di pioggia a mucchio») è un cumulo cresciuto così tanto che la sua sommità si trasforma in ghiaccio. Da lontano sembra una <b>montagna di nubi</b>, con una base scura, spesso sfrangiata, e una parte superiore che diventa fibrosa e si allarga. Quando la sommità raggiunge lo strato stabile della tropopausa, si appiattisce nella famosa <b>incudine</b>.</p>
<ol class="checks">
<li><b>Dimensioni:</b> molto più alto delle altre nubi, spesso occupa gran parte del cielo.</li>
<li><b>Sommità:</b> liscia, fibrosa o a incudine, non netta come un cumulo in crescita.</li>
<li><b>Base:</b> scura, spesso con colonne di pioggia, una nube a mensola o una zona abbassata.</li>
<li><b>Tuoni o fulmini:</b> se senti tuonare, c’è un cumulonembo nelle vicinanze.</li>
</ol>
<h2>Specie e particolarità</h2>
<p><b>Cumulonimbus calvus</b> ha una sommità che sta appena cominciando a perdere la forma netta a cavolfiore. <b>Cumulonimbus capillatus</b> ha una sommità chiaramente fibrosa e ghiacciata, spesso con incudine (<b>incus</b>). Molte particolarità sono legate al cumulonembo: <b>mamma</b> (sacche sotto l’incudine), <b>arcus</b> (nube a mensola), <b>pileus</b> (cuffia), <b>praecipitatio</b> (colonne di pioggia), <b>virga</b>, <b>murus</b> (nube a muro) e <b>tuba</b> (nube a imbuto).</p>
<h2>Cumulonembo e tempo</h2>
<p>Un cumulonembo può produrre, spesso in poco tempo:</p>
<ul>
<li>Fulmini e tuoni</li>
<li>Pioggia molto forte e alluvioni lampo</li>
<li>Grandine, a volte di grosse dimensioni</li>
<li>Raffiche forti e improvvise (outflow e downburst), che spesso arrivano prima della pioggia</li>
<li>In alcune regioni e condizioni, tornado</li>
</ul>
<p>Un temporale a cella singola può durare meno di un’ora nello stesso punto, mentre i temporali multicella organizzati, le linee di groppo e le supercelle possono durare molto di più e coprire aree vaste. All’arrivo del temporale il tempo diventa di solito più fresco e ventoso.</p>
<h2>Sicurezza</h2>
<p>Se vedi avvicinarsi un cumulonembo o senti tuonare, <b>entra in un edificio o in un veicolo con tetto rigido</b>. I fulmini possono cadere diversi chilometri davanti alla pioggia. Stai lontano da campi aperti, cime, acqua e alberi isolati, e aspetta un po’ dopo l’ultimo tuono prima di uscire di nuovo. Segui sempre il servizio meteorologico nazionale e le allerte ufficiali; la foto di una nuvola non li sostituisce mai.</p>
<h2>Nuvole simili</h2>
<ul>
<li>Il <b>cumulus congestus</b> ha sommità dure, nette, a cavolfiore. Quando la sommità diventa liscia o fibrosa, è un cumulonembo.</li>
<li>Anche il <b>nembostrato</b> porta pioggia, ma è uno strato piatto con precipitazioni regolari e di solito senza tuoni.</li>
</ul>
<h2>Quando e dove vederlo</h2>
<p>Il cumulonembo è più comune nei pomeriggi caldi e umidi d’estate sulla terraferma, ai tropici tutto l’anno e lungo i fronti freddi in ogni stagione. La vista migliore è da 30–100 km di distanza, da dove si vedono la torre intera e l’incudine.</p>
<h2>Consigli per le foto</h2>
<p>Fotografa i temporali da una distanza di sicurezza, meglio se il temporale si sta allontanando da te. Un grandangolo cattura l’incudine; un time-lapse mostra la crescita esplosiva. Non metterti mai in pericolo per una foto. Dopo, Cloud Identifier può confermare se la tua foto mostra un cumulonembo o un cumulo alto, e puoi fare domande sulle particolarità che hai catturato.</p>""",
     faq=[("Che tempo porta un cumulonembo?", "Temporali: fulmini, pioggia forte, raffiche di vento e a volte grandine. I temporali intensi possono causare venti dannosi, grandine grossa, alluvioni lampo o tornado."),
          ("Perché i cumulonembi hanno l’incudine?", "L’aria in salita raggiunge uno strato stabile vicino alla tropopausa e non può più salire, quindi si allarga lateralmente formando un’incudine piatta e ghiacciata."),
          ("Quanto può essere alto un cumulonembo?", "Di solito 10–15 km, e fino a circa 18 km o più nei forti temporali tropicali."),
          ("A che distanza da un temporale può cadere un fulmine?", "Un fulmine può cadere ben oltre 10 km dal temporale che lo genera. Se senti il tuono, sei abbastanza vicino da essere colpito: mettiti al riparo.")],
     related=["storm-clouds", "shelf-cloud", "mammatus"]),
]

# ---------------------------------------------------------------- k2: special clouds
PAGES += [
dict(key="mammatus", kind="k2", lang="it", path="/it/nuvole-speciali/mammatus/",
     title="Nuvole mammatus: significato, formazione e pericolosità",
     desc="Le nubi mammatus sono sacche tondeggianti che pendono sotto una nuvola, spesso l’incudine di un temporale. Cosa significano, come nascono e se sono pericolose.",
     h1="Nuvole mammatus",
     intro="I mammatus sono sacche tondeggianti che pendono dalla parte inferiore di una nuvola, come un portauova capovolto. Hanno un aspetto minaccioso e compaiono spesso vicino ai temporali, ma di per sé non sono pericolosi.",
     facts=[("Nome ufficiale", "Mamma (una particolarità supplementare)"), ("Dove si trovano", "Soprattutto sulle incudini dei cumulonembi; anche su altocumuli, altostrati, cirri e stratocumuli"),
            ("Aspetto", "Sacche lisce e tondeggianti che pendono sotto la base di una nube"),
            ("Durata", "Di solito 10–30 minuti per ogni campo di sacche"), ("Tempo", "Spesso vicino o dopo un temporale")],
     body="""<h2>Cosa sono le nubi mammatus</h2>
<p>Il mammatus (ufficialmente <b>mamma</b>, dal latino «mammella») non è un tipo di nube a sé. Nella classificazione dell’OMM è una <b>particolarità supplementare</b>: un disegno che compare sulla parte inferiore di un’altra nube. Le sacche possono essere lisce o bitorzolute, larghe da qualche centinaio di metri a oltre un chilometro, e possono coprire gran parte del cielo.</p>
<h2>Come riconoscerle</h2>
<ul>
<li>Rigonfiamenti tondeggianti e cadenti che pendono <b>verso il basso</b> dalla base di una nube</li>
<li>Spesso sotto l’<b>incudine</b> di un cumulonembo che si allarga, davanti o dietro il nucleo del temporale</li>
<li>Più spettacolari quando un sole basso le illumina di lato, accendendole di arancio o rosa</li>
</ul>
<h2>Come si formano</h2>
<p>La maggior parte delle nubi si forma in aria che sale. I mammatus si formano dove l’aria nuvolosa <b>scende</b>. Sotto l’incudine di un temporale, l’aria carica di cristalli di ghiaccio e goccioline si raffredda perché le particelle evaporano e sublimano nell’aria più secca sottostante. Quest’aria fredda e pesante sprofonda in sacche, trascinando la nube verso il basso e creando i rigonfiamenti. Gli scienziati discutono ancora sul mix esatto di processi, tra raffreddamento per evaporazione, discesa di aria più pesante e moti ondulatori, ma al centro c’è sempre aria fredda che scende.</p>
<h2>Cosa significano le nubi mammatus?</h2>
<p>I mammatus non sono temporali e non producono tornado, grandine o fulmini. Però, poiché si formano di solito sulle incudini di temporali forti, ti dicono che <b>un grosso temporale è o è stato nelle vicinanze</b>. Possono comparire prima del suo arrivo, quando l’incudine si allarga in avanti, oppure dopo il suo passaggio. Se vedi mammatus e noti anche il cielo che si scurisce a ovest, senti tuonare o avverti raffiche di vento, consideralo un temporale e mettiti al riparo. Se il temporale si è chiaramente allontanato, sono solo uno spettacolo.</p>
<p>I mammatus possono pendere anche da altostrati, altocumuli, stratocumuli o cirri, e a volte da nubi di cenere vulcanica. In questi casi sono di solito meno profondi e non hanno legami con i temporali.</p>
<h2>Le nubi mammatus sono pericolose?</h2>
<p>Le sacche in sé sono innocue. Per gli aerei la zona intorno può essere turbolenta, uno dei motivi per cui i piloti evitano le incudini temporalesche. Per chi è a terra il rischio viene dal temporale che le ha generate. Segui le allerte ufficiali.</p>
<h2>Nuvole simili</h2>
<ul>
<li>L’<b>asperitas</b> ha ondulazioni caotiche sulla base della nube, non sacche separate che pendono.</li>
<li>Il <b>cumulus fractus</b> o «scud» è fatto di brandelli sfrangiati che scorrono sotto una nube, non di rigonfiamenti lisci attaccati a essa.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>Le foto migliori dei mammatus arrivano vicino al tramonto, quando il sole basso entra sotto l’incudine e illumina le sacche di lato. Usa un grandangolo e includi il paesaggio come riferimento. Scatta una foto in Cloud Identifier per capire da quale nube pendono i mammatus e chiedi nella chat cosa dicono sul temporale.</p>""",
     faq=[("Cosa significano le nuvole mammatus?", "Di solito che un temporale forte è o è stato nelle vicinanze, perché si formano soprattutto sotto le incudini dei cumulonembi. Non sono un temporale di per sé."),
          ("I mammatus annunciano un tornado?", "No. Possono comparire vicino a temporali intensi che producono tornado, ma non li causano né li prevedono."),
          ("Quanto durano le nubi mammatus?", "Le singole sacche cambiano in pochi minuti; un campo di mammatus dura in genere da 10 a 30 minuti.")],
     related=["cumulonimbus", "storm-clouds", "asperitas"]),

dict(key="lenticular", kind="k2", lang="it", path="/it/nuvole-speciali/nubi-lenticolari/",
     title="Nubi lenticolari: cosa significano e come si formano",
     desc="Le nubi lenticolari sono nuvole lisce a forma di lente o di UFO vicino ai monti. Cosa significano, come le formano le onde orografiche e perché restano ferme.",
     h1="Nubi lenticolari",
     intro="Le nubi lenticolari sono nuvole lisce a forma di lente o di disco che restano quasi immobili, spesso vicino alle montagne. A volte vengono scambiate per UFO e rivelano onde invisibili nel vento.",
     facts=[("Nome ufficiale", "Specie lenticularis (Altocumulus, Cirrocumulus, Stratocumulus)"), ("Altitudine", "Soprattutto quota media; anche bassa o alta"),
            ("Aspetto", "Forme lisce a lente, mandorla o disco, a volte sovrapposte"),
            ("Dove si formano", "Nelle onde orografiche sottovento a colline e catene montuose"), ("Tempo", "Venti forti in quota; turbolenza; a volte umidità in aumento")],
     body="""<h2>Cosa sono le nubi lenticolari</h2>
<p>Nella classificazione dell’OMM, lenticolare è una <b>specie</b> chiamata lenticularis. Si presenta soprattutto come <b>altocumulus lenticularis</b> (il classico «disco volante» di quota media), e anche come stratocumulus o cirrocumulus lenticularis. Il nome viene dal latino lenticula, lenticchia, per la sua forma a lente.</p>
<h2>Come riconoscerle</h2>
<ul>
<li><b>Contorni molto lisci</b>, spesso con bordi netti</li>
<li>Forme a lente, mandorla, sigaro o disco, a volte <b>sovrapposte</b> come una pila di piatti</li>
<li><b>Restano ferme</b> mentre il vento le attraversa</li>
<li>Spesso in file sottovento a una catena montuosa, o a cappello su una vetta</li>
<li>Sono frequenti colori iridescenti sui bordi</li>
</ul>
<h2>Come si formano</h2>
<p>Quando un vento forte e costante soffia su una montagna o una collina, l’aria viene spinta in alto e poi ridiscende dall’altra parte, creando una serie di onde sottovento, come le increspature dietro un sasso in un torrente. Si chiamano <b>onde orografiche</b> o onde sottovento. Dove l’aria umida sale sulla cresta di un’onda, si raffredda e condensa in nube; dove scende di nuovo, la nube evapora. L’aria continua a muoversi, ma lo schema delle onde resta fisso rispetto al terreno, quindi la nube sembra immobile. Diversi strati umidi a quote diverse danno una pila di lenti.</p>
<p>Una nube posata direttamente su una vetta si chiama <b>nube a cappello</b>; le nubi nello schema di onde sottovento sono nubi d’onda. Sotto onde forti, più in basso, può formarsi una turbolenta nube di <b>rotore</b>.</p>
<h2>Cosa significano le nubi lenticolari?</h2>
<p>Le nubi lenticolari ti dicono che alla loro quota soffiano <b>venti forti</b> sui rilievi e che l’aria è stabile con uno strato umido. Per chi è a valle sono di solito innocue, ma possono significare:</p>
<ul>
<li><b>Turbolenza</b> per gli aerei, soprattutto sotto le onde nella zona del rotore. I volovelisti usano le stesse onde per salire di quota.</li>
<li><b>Vento forte</b> su vette e creste, importante per escursionisti e alpinisti.</li>
<li>In alcune zone di montagna, umidità in aumento prima di una perturbazione. Nubi lenticolari che si infittiscono e si abbassano possono indicare un peggioramento più tardi, ma questo varia da regione a regione.</li>
</ul>
<h2>Dove vederle</h2>
<p>Le nubi lenticolari sono comuni vicino a grandi montagne e catene: Montagne Rocciose e Sierra Nevada, Ande, Alpi, Alpi meridionali della Nuova Zelanda, vulcani come il Monte Fuji e il Monte Rainier, e anche sottovento a colline più piccole quando il vento è forte. Possono comparire in qualsiasi periodo dell’anno.</p>
<h2>Nuvole simili</h2>
<ul>
<li>L’<b>altocumulo normale</b> è fatto di tante piccole nuvolette e si sposta con il vento.</li>
<li>Il <b>pileus</b> è una cuffia liscia sopra un cumulo in crescita, non legata a una montagna.</li>
<li>Le <b>scie di condensazione</b> sono linee lunghe e dritte.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>La luce radente all’alba e al tramonto fa risaltare le superfici lisce e i colori. Includi la montagna per mostrare quanto la nube sia legata al terreno. Un time-lapse mostra la nube ferma mentre le altre corrono via. Cloud Identifier può confermare una nube lenticolare e dirti a quale genere appartiene.</p>""",
     faq=[("Cosa significano le nubi lenticolari?", "Indicano venti forti che soffiano su colline o montagne in uno strato stabile e umido. Spesso significano turbolenza in quota e vento forte sui rilievi."),
          ("Perché le nubi lenticolari non si muovono?", "L’aria le attraversa, ma l’onda orografica che le crea è fissa rispetto al terreno, quindi la nube continua a formarsi sul lato sopravvento e a evaporare su quello sottovento."),
          ("Le nubi lenticolari sono pericolose?", "Non a terra, ma indicano turbolenza per gli aerei e vento forte per alpinisti ed escursionisti su creste e vette.")],
     related=["altocumulus", "pileus", "kelvin-helmholtz"]),

dict(key="shelf-cloud", kind="k2", lang="it", path="/it/nuvole-speciali/nube-a-mensola/",
     title="Nube a mensola (shelf cloud): cosa significa e cosa fare",
     desc="La nube a mensola è una nube bassa a cuneo sul fronte di un temporale. Cosa significa, come si distingue dalla nube a muro e cosa fare per stare al sicuro.",
     h1="Nube a mensola (shelf cloud)",
     intro="La nube a mensola è una nube lunga, bassa e a forma di cuneo lungo il bordo anteriore di un temporale o di una linea di groppo. Segna il fronte delle raffiche, e di solito vento forte e pioggia intensa arrivano entro pochi minuti.",
     facts=[("Nome ufficiale", "Arcus (una particolarità supplementare)"), ("Dove si trova", "Cumulonembi, a volte grandi cumuli"),
            ("Altitudine", "Bassa, attaccata alla base del temporale"), ("Aspetto", "Banda scura, stratificata, a cuneo o a mensola"),
            ("Tempo", "Raffiche improvvise, calo di temperatura, pioggia forte, fulmini")],
     body="""<h2>Cos’è una nube a mensola</h2>
<p>Nella classificazione dell’OMM la nube a mensola è un tipo di <b>arcus</b>, una particolarità supplementare del cumulonembo (e a volte del cumulo). Si forma lungo il <b>fronte delle raffiche</b> (gust front), il confine dove l’aria fredda che esce di corsa da un temporale si infila sotto l’aria calda e umida davanti a esso. L’aria calda viene sollevata e condensa in una mensola lunga e bassa che sembra avanzare verso di te.</p>
<h2>Come riconoscerla</h2>
<ol class="checks">
<li><b>Posizione:</b> sul bordo anteriore del temporale, davanti alla pioggia forte.</li>
<li><b>Forma:</b> un cuneo o una mensola, liscia o stratificata sopra, spesso sfrangiata e turbolenta sotto.</li>
<li><b>Lunghezza:</b> lungo una linea di groppo può estendersi per tutto l’orizzonte.</li>
<li><b>Colore:</b> da grigio scuro a nero-bluastro, a volte con una superficie superiore più chiara e a strati.</li>
</ol>
<h2>Cosa significa</h2>
<p>Una nube a mensola significa che l’aria fredda in uscita da un temporale sta per raggiungerti. Quando passa sopra di te, aspettati <b>un’improvvisa raffica di vento</b>, a volte abbastanza forte da causare danni, un netto <b>calo della temperatura</b> e poi <b>pioggia forte</b>, spesso con fulmini e a volte grandine. Le allerte per temporali intensi vengono spesso emesse per le linee di groppo con nubi a mensola spettacolari, perché i loro venti possono essere dannosi.</p>
<h2>Sicurezza</h2>
<p>Se vedi avvicinarsi una nube a mensola, <b>entra al chiuso subito</b>, o in un veicolo con tetto rigido. Fissa gli oggetti liberi e allontanati da alberi e acqua. Non aspettare che inizi a piovere: le raffiche più forti arrivano spesso proprio con il fronte delle raffiche, e i fulmini possono cadere prima della pioggia. Segui il servizio meteorologico nazionale e le allerte ufficiali.</p>
<h2>Nube a mensola o nube a muro?</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nube a mensola</th><th>Nube a muro</th></tr>
<tr><td>Posizione</td><td>Bordo anteriore del temporale</td><td>Sotto la corrente ascendente principale, di solito verso il retro dell’area di pioggia</td></tr>
<tr><td>Moto dell’aria</td><td>Outflow: aria che esce dal temporale</td><td>Inflow: aria che entra nel temporale</td></tr>
<tr><td>Forma</td><td>Lunga, a cuneo, inclinata</td><td>Blocco isolato e abbassato sotto la base</td></tr>
<tr><td>Rotazione</td><td>Di solito nessuna rotazione persistente</td><td>Può ruotare; può precedere i tornado</td></tr>
</table></div>
<p>Una nube a muro in rotazione è il segno di una supercella che potrebbe generare tornado; una nube a mensola in genere no, ma entrambe appartengono a temporali pericolosi.</p>
<h2>Quando e dove vederla</h2>
<p>Le nubi a mensola sono più comuni nei temporali e nelle linee di groppo della stagione calda, spesso lungo i fronti freddi, ma possono formarsi ovunque i temporali producano un forte outflow. Pianure e coste offrono la vista più chiara.</p>
<h2>Altre nuvole simili</h2>
<ul>
<li>La <b>nube a rotolo</b> (volutus) è un tubo di nube separato dalla base del temporale, che sembra rotolare in orizzontale.</li>
<li>Uno <b>stratocumulo basso</b> può sembrare scuro, ma non è attaccato a un temporale e non è accompagnato da tuoni.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>Le nubi a mensola sono tra gli elementi dei temporali più fotografati, ma si muovono in fretta. Fotografa da un riparo o da una posizione sicura con una via di fuga, usa un grandangolo e vai via prima che arrivi il fronte delle raffiche. Dopo, una foto in Cloud Identifier ti aiuta a confermare ciò che hai visto e a saperne di più nella chat.</p>""",
     faq=[("Cosa significa una nube a mensola?", "Significa che il fronte delle raffiche di un temporale si avvicina: di solito entro pochi minuti seguono vento forte improvviso, calo della temperatura e pioggia intensa."),
          ("La nube a mensola è un tornado?", "No. Le nubi a mensola segnano l’aria in uscita, non una rotazione. Possono comunque arrivare con venti lineari dannosi, quindi mettiti al riparo."),
          ("Che differenza c’è tra nube a mensola e nube a muro?", "La nube a mensola è un lungo cuneo sul bordo anteriore del temporale; la nube a muro è un blocco abbassato, a volte rotante, sotto la corrente ascendente.")],
     related=["cumulonimbus", "storm-clouds", "mammatus"]),

dict(key="contrails", kind="k2", lang="it", path="/it/nuvole-speciali/scie-di-condensazione/",
     title="Scie di condensazione: perché gli aerei lasciano scie bianche",
     desc="Le scie di condensazione sono nubi a linea create dagli aerei nell’aria fredda e umida. Perché alcune spariscono, altre si allargano e cosa dicono sul tempo.",
     h1="Scie di condensazione",
     intro="Le scie di condensazione (contrail) sono nubi a forma di linea che si formano dietro gli aerei. Se spariscono in pochi secondi o si allargano nel cielo, ti dicono quanto è umida l’aria in quota.",
     facts=[("Nome ufficiale", "Cirrus homogenitus (nube prodotta dagli aerei)"), ("Altitudine", "Quota di crociera, in genere circa 8–12 km (26.000–40.000 ft)"),
            ("Composizione", "Cristalli di ghiaccio"), ("Aspetto", "Linee bianche dritte, a volte allargate in veli"),
            ("Tempo", "Scie persistenti che si allargano indicano aria umida in quota")],
     body="""<h2>Cosa sono le scie di condensazione</h2>
<p>I motori degli aerei bruciano carburante e rilasciano gas di scarico caldi e umidi, che contengono vapore acqueo e particelle minuscole. Alla quota di crociera l’aria è freddissima, spesso sotto i −40 °C circa, quindi il vapore acqueo condensa e congela rapidamente sulle particelle, formando una scia di cristalli di ghiaccio. L’edizione 2017 dell’Atlante internazionale delle nubi dell’OMM le classifica come nubi <b>homogenitus</b>, cioè create dall’attività umana; una scia persistente è un cirrus homogenitus.</p>
<h2>Perché alcune scie spariscono e altre restano</h2>
<ul>
<li><b>Scie di breve durata</b>: spariscono in pochi secondi o in un minuto. L’aria intorno è secca, quindi i cristalli di ghiaccio sublimano in fretta.</li>
<li><b>Scie persistenti</b>: durano molti minuti o ore. L’aria è vicina alla saturazione rispetto al ghiaccio, quindi i cristalli sopravvivono.</li>
<li><b>Scie che si allargano</b>: si espandono in veli simili ai cirri. L’aria in quota è abbastanza umida da far crescere il ghiaccio e il wind shear le stira. Quando evolvono in cirri che non sembrano più una scia, l’Atlante delle nubi le chiama cirrus homomutatus.</li>
</ul>
<h2>Cosa dicono le scie sul tempo</h2>
<p>Le scie di condensazione sono un modo utile per osservare l’umidità in quota. Se gli aerei lasciano scie lunghe e persistenti che si allargano, l’alta atmosfera è umida, cosa che può accadere quando si avvicina un sistema frontale. Se le scie spariscono subito, l’aria in quota è secca, il che spesso va di pari passo con tempo stabile. È solo un indizio: i tempi e l’eventuale arrivo della pioggia dipendono da molto più di una singola osservazione.</p>
<h2>Come riconoscerle</h2>
<ol class="checks">
<li><b>Linee dritte,</b> che spesso si incrociano a griglia vicino alle rotte aeree trafficate.</li>
<li><b>Un aereo</b> all’estremità anteriore, oppure una scia che parte dal nulla e si interrompe di colpo.</li>
<li><b>Spazi vuoti</b> subito dietro i motori, dove i gas di scarico non si sono ancora raffreddati abbastanza da condensare.</li>
<li><b>Fasi successive</b> che possono mostrare piccoli grumi o «anelli» lungo la scia mentre si dissolve.</li>
</ol>
<h2>Scie di dissipazione e altri effetti</h2>
<p>A volte un aereo che attraversa un sottile strato di nubi lascia invece un <b>canale sgombro</b>, chiamato scia di dissipazione (distrail). Gli aerei che salgono o scendono attraverso una nube sopraffusa possono anche aprirvi dei buchi, creando un fallstreak hole, la «nube bucata».</p>
<h2>Scie di condensazione e clima</h2>
<p>Le scie persistenti e i cirri da scia trattengono parte del calore in uscita, soprattutto di notte, e i ricercatori le studiano come parte dell’impatto climatico dell’aviazione. Alcune compagnie aeree e progetti di controllo del traffico aereo stanno sperimentando rotte che evitano gli strati umidi in cui si formano le scie persistenti.</p>
<h2>Nuvole simili</h2>
<ul>
<li>I <b>cirri naturali</b> formano striature e uncini, non linee perfettamente dritte, e non seguono le rotte aeree.</li>
<li>Il <b>cirrostrato</b> è un velo uniforme; le vecchie scie allargate possono confondersi con esso.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>Illuminate dal sole al tramonto, le scie diventano dorate e rosa mentre il suolo è già buio. Un teleobiettivo può catturare anche l’aereo. Non sai se una striatura è una scia o un cirro naturale? Chiedilo a Cloud Identifier con una foto.</p>""",
     faq=[("Perché alcuni aerei lasciano scie e altri no?", "Dipende dall’aria che l’aereo attraversa. In aria molto fredda e umida i gas di scarico formano nubi di ghiaccio durature; in aria secca la scia evapora in pochi secondi."),
          ("Le scie di condensazione annunciano pioggia?", "Scie persistenti che si allargano mostrano che l’aria in quota è umida, cosa che può accadere prima di un fronte. È un indizio debole, non una previsione."),
          ("Le scie di condensazione sono nuvole?", "Sì. Sono nubi di ghiaccio prodotte dagli aerei. L’OMM le classifica come homogenitus, nubi causate dall’attività umana.")],
     related=["cirrus", "cirrostratus", "clouds-and-weather-forecast"]),

dict(key="fog", kind="k2", lang="it", path="/it/nuvole-speciali/nebbia/",
     title="Nebbia: tipi di nebbia, come si forma e quando si dirada",
     desc="La nebbia è una nube al livello del suolo. I tipi di nebbia (da irraggiamento, avvezione, orografica, da evaporazione), come si formano e quando si diradano.",
     h1="Nebbia",
     intro="La nebbia è una nube che tocca il suolo: minuscole goccioline d’acqua sospese nell’aria che riducono la visibilità sotto 1 km. Si forma quando l’aria vicino alla superficie si raffredda fino al punto di rugiada o riceve abbastanza umidità in più.",
     facts=[("Definizione ufficiale", "Visibilità sotto 1 km a causa di goccioline sospese"), ("Tipo di nube", "Strato al livello del suolo"),
            ("Foschia", "Uguale, ma con visibilità di 1 km o più"), ("Momenti tipici", "Notti serene e calme e primo mattino; mari freddi"),
            ("Tempo", "Calmo e umido; spesso si dirada entro tarda mattinata")],
     body="""<h2>Cos’è la nebbia</h2>
<p>La nebbia è fatta delle stesse minuscole goccioline di uno strato. La differenza è solo che la sua base è al suolo. I meteorologi parlano di <b>nebbia</b> quando la visibilità è sotto 1 km e di <b>foschia</b> quando l’aria è velata di goccioline ma la visibilità è di 1 km o più. La nebbia si forma quando l’aria si raffredda fino al punto di rugiada, oppure quando riceve umidità fino a saturarsi.</p>
<h2>Tipi di nebbia</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Come si forma</th><th>Luogo e momento tipici</th></tr>
<tr><td>Nebbia da irraggiamento</td><td>In una notte serena e calma il suolo perde calore e raffredda l’aria sovrastante</td><td>Valli e pianure, mattine d’autunno e d’inverno</td></tr>
<tr><td>Nebbia da avvezione</td><td>Aria calda e umida scorre su una superficie fredda</td><td>Coste con correnti fredde, mari freddi, terreni innevati</td></tr>
<tr><td>Nebbia orografica</td><td>L’aria umida viene spinta su un pendio e si raffredda salendo</td><td>Pedemontane e versanti montuosi</td></tr>
<tr><td>Nebbia da evaporazione</td><td>Aria fredda passa sopra acqua molto più calda</td><td>Laghi e fiumi nelle mattine fredde, il «fumo di mare»</td></tr>
<tr><td>Nebbia frontale</td><td>La pioggia cade in aria fredda e la satura</td><td>Davanti ai fronti caldi</td></tr>
<tr><td>Nebbia congelantesi</td><td>Le goccioline di nebbia sotto 0 °C congelano al contatto</td><td>Inverno; forma brina (galaverna) su alberi e superfici</td></tr>
</table></div>
<h2>Quando si dirada la nebbia?</h2>
<p>La nebbia da irraggiamento di solito <b>si dirada nel corso della mattinata</b>, quando il sole scalda il suolo: si assottiglia dai bordi, si solleva in uno strato basso e poi si rompe in stratocumuli o cumuli. In inverno, con un sole debole e una forte inversione termica, la nebbia può durare tutto il giorno, come accade spesso in Pianura Padana. La nebbia da avvezione dipende dal vento e dalla temperatura del mare, quindi la nebbia costiera può restare per giorni o andare e venire con la brezza di mare.</p>
<h2>Cosa dice la nebbia sul tempo</h2>
<p>La nebbia da irraggiamento si forma con cielo sereno e vento debole, il che di solito significa alta pressione; una volta diradata, la giornata è spesso bella. Il vecchio detto inglese «nebbia d’estate, bel tempo» lo riflette. La nebbia che arriva con pioggia o pioviggine, invece, è più probabilmente legata a un fronte. Sono indizi, non previsioni.</p>
<h2>Sicurezza</h2>
<p>La nebbia è un vero pericolo su strada, in mare e in volo. Quando guidi nella nebbia, rallenta, usa gli anabbaglianti e i fendinebbia dove consentito, aumenta la distanza di sicurezza ed evita frenate brusche. La nebbia congelantesi può rendere le strade ghiacciate. Controlla le allerte nebbia ufficiali e le notizie sul traffico.</p>
<h2>Fenomeni simili</h2>
<ul>
<li>La <b>caligine</b> è causata da particelle secche come polvere o inquinamento; l’aria non è umida e il cielo appare brunastro o bluastro.</li>
<li>Lo <b>strato basso</b> è la stessa nube, con la base sopra il suolo.</li>
<li>Il <b>fumo</b> ha un odore e spesso una tinta giallastra o marrone.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>La nebbia regala alcune delle foto più suggestive. Scatta presto, dall’alto di una valle per catturare un «mare di nebbia», oppure dentro di essa per cogliere i raggi di sole tra gli alberi. Esponi un po’ più chiaro di quanto suggerisce la fotocamera per mantenere la nebbia bianca. Una foto in Cloud Identifier distingue la nebbia da uno strato basso e spiega come si è formata.</p>""",
     faq=[("Che differenza c’è tra nebbia e foschia?", "Entrambe sono goccioline d’acqua sospese. Si parla di nebbia quando la visibilità è sotto 1 km e di foschia quando è di 1 km o più."),
          ("La nebbia è una nuvola?", "Sì. La nebbia è una nube di tipo strato con la base al suolo."),
          ("Perché la nebbia si forma di notte?", "Nelle notti serene e calme il suolo perde calore e raffredda l’aria appena sopra. Quando l’aria arriva al punto di rugiada, le goccioline condensano e si forma la nebbia."),
          ("Quando si dirada la nebbia del mattino?", "Di solito entro tarda mattinata, quando il sole scalda il suolo. In inverno, con una forte inversione, può durare tutto il giorno.")],
     related=["stratus", "stratocumulus", "clouds-and-weather-forecast"]),
]

PAGES += [
dict(key="noctilucent", kind="k2", lang="it", path="/it/nuvole-speciali/nubi-nottilucenti/",
     title="Nubi nottilucenti: quando e dove vedere le nuvole della notte",
     desc="Le nubi nottilucenti sono le nuvole più alte della Terra e brillano di blu nelle notti d’estate. Cosa sono, quando e dove vederle e come fotografarle.",
     h1="Nubi nottilucenti",
     intro="Le nubi nottilucenti, cioè «che brillano di notte», sono le nuvole più alte dell’atmosfera terrestre, a circa 80 km di quota. Nelle notti d’estate splendono di un blu argenteo nel cielo crepuscolare, molto tempo dopo il tramonto.",
     facts=[("Chiamate anche", "Nubi mesosferiche polari"), ("Altitudine", "Circa 76–85 km, nella mesosfera"),
            ("Composizione", "Minuscoli cristalli di ghiaccio"), ("Aspetto", "Veli, bande e onde blu elettrico o argentee nel crepuscolo"),
            ("Stagione", "Circa da fine maggio a inizio agosto (nord); da fine novembre a febbraio (sud)"), ("Latitudine", "Soprattutto circa 50–70°")],
     body="""<h2>Cosa sono le nubi nottilucenti</h2>
<p>Tutte le nuvole dei dieci tipi principali si formano nella troposfera, lo strato più basso dell’atmosfera, sotto i 12–18 km circa. Le nubi nottilucenti sono diverse: si formano nella <b>mesosfera</b>, a circa 80 km dal suolo, vicino al confine con lo spazio. Sono fatte di cristalli di ghiaccio piccolissimi che si formano su granelli di polvere, forse anche detriti di meteore, nella parte più fredda dell’atmosfera, dove d’estate la temperatura può scendere sotto i −130 °C circa. Viste dallo spazio si chiamano nubi mesosferiche polari.</p>
<h2>Perché brillano di notte</h2>
<p>Le nubi nottilucenti sono troppo sottili per vederle di giorno. Dopo il tramonto, quando il sole è circa 6–16 gradi sotto l’orizzonte, la bassa atmosfera è in ombra ma queste nubi altissime sono ancora illuminate dal sole. Così brillano contro il cielo crepuscolare più scuro. Ecco perché le vedi nella parte nord del cielo (emisfero boreale) o sud (emisfero australe), nelle ore dopo il tramonto o prima dell’alba.</p>
<h2>Come riconoscerle</h2>
<ol class="checks">
<li><b>Orario:</b> crepuscolo profondo, spesso 1–2 ore dopo il tramonto o prima dell’alba.</li>
<li><b>Direzione:</b> basse sull’orizzonte verso il polo, dove il sole è sotto l’orizzonte.</li>
<li><b>Colore:</b> blu elettrico, argento o bianco, a volte con bordi dorati vicino all’orizzonte.</li>
<li><b>Struttura:</b> bande sottili, disegni a spina di pesce, increspature e vortici.</li>
<li><b>Illuminazione:</b> restano luminose mentre le nubi più basse appaiono scure, in controluce.</li>
</ol>
<h2>Quando e dove vederle</h2>
<p>Nell’emisfero boreale la stagione va da circa fine maggio a inizio agosto, con il picco intorno al solstizio d’estate. Nell’emisfero australe va da circa fine novembre a febbraio. Le latitudini migliori sono circa tra 50° e 70°: gran parte del Canada, gli stati settentrionali degli USA, il Regno Unito, la Scandinavia, il Nord Europa e la Russia, e l’estremo sud del Sud America. In alcuni anni sono state segnalate anche a latitudini più basse. Più vicino ai poli, il cielo estivo è troppo luminoso perché risaltino.</p>
<h2>Influenzano il tempo?</h2>
<p>No. Le nubi nottilucenti stanno molto al di sopra dei fenomeni meteorologici e non dicono nulla su pioggia o temporali. Gli scienziati le studiano perché sono sensibili a temperatura e vapore acqueo nell’alta atmosfera. Le osservazioni suggeriscono che siano diventate più frequenti e luminose da quando furono descritte per la prima volta nel 1885, cosa che potrebbe essere legata a cambiamenti nell’alta atmosfera, un campo di ricerca molto attivo.</p>
<h2>Fenomeni simili</h2>
<ul>
<li>I <b>cirri al tramonto</b> sono illuminati solo poco dopo il tramonto e diventano presto grigi; le nubi nottilucenti brillano molto più tardi e sono bluastre.</li>
<li>L’<b>aurora</b> brilla per luce emessa dal gas stesso, di solito verde o rossa, e si muove a tende; le nubi nottilucenti riflettono la luce del sole e hanno una trama fine e ferma.</li>
<li>Le <b>scie dei razzi</b> possono anch’esse brillare nel crepuscolo, ma di solito durano poco e hanno spesso forma a spirale.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>Usa un treppiede ed esposizioni di qualche secondo; la modalità notte del telefono spesso funziona bene. Metti a fuoco all’infinito, includi un primo piano in silhouette e scatta verso l’orizzonte in direzione del polo. Se fotografi un fenomeno di nubi e non sei sicuro di cosa sia, Cloud Identifier può aiutarti a distinguere i cirri alti al crepuscolo da altre nubi e rispondere alle tue domande nella chat.</p>""",
     faq=[("Quando si vedono le nubi nottilucenti?", "Nell’emisfero boreale da circa fine maggio a inizio agosto e in quello australe da circa fine novembre a febbraio, nel crepuscolo profondo dopo il tramonto o prima dell’alba."),
          ("A che altezza sono le nubi nottilucenti?", "Circa 76–85 km, nella mesosfera, molto più in alto di qualsiasi nuvola ordinaria."),
          ("Perché le nubi nottilucenti sono blu?", "Sono illuminate da luce solare che ha attraversato l’alta atmosfera, dove l’ozono assorbe parte della luce rossa, e i minuscoli cristalli di ghiaccio diffondono la luce in modo efficiente.")],
     related=["cirrus", "cloud-photography-tips", "cloud-altitude-levels"]),

dict(key="kelvin-helmholtz", kind="k2", lang="it", path="/it/nuvole-speciali/kelvin-helmholtz/",
     title="Nubi di Kelvin-Helmholtz: nuvole come onde che si frangono",
     desc="Le nubi di Kelvin-Helmholtz sembrano onde del mare che si frangono nel cielo. Come le crea il wind shear, quanto sono rare, cosa significano e come avvistarle.",
     h1="Nubi di Kelvin-Helmholtz",
     intro="Le nubi di Kelvin-Helmholtz sembrano una fila di onde del mare che si arricciano lungo la sommità di uno strato di nubi. Durano poco e rivelano un forte wind shear tra due strati d’aria.",
     facts=[("Nome ufficiale", "Fluctus (una particolarità supplementare)"), ("Dove si trovano", "Cirri, altocumuli, stratocumuli, strati, a volte cumuli"),
            ("Aspetto", "Onde arricciate o creste regolarmente distanziate lungo il bordo di una nube"),
            ("Durata", "Di solito solo pochi minuti"), ("Tempo", "Forte wind shear; possibile turbolenza in quota")],
     body="""<h2>Cosa sono le nubi di Kelvin-Helmholtz</h2>
<p>L’OMM chiama questo disegno <b>fluctus</b>, una particolarità supplementare aggiunta nell’Atlante internazionale delle nubi del 2017. Prende il nome da Lord Kelvin e Hermann von Helmholtz, che studiarono la fisica dell’instabilità che lo genera. Può comparire su diversi tipi di nubi, più spesso cirri, altocumuli e stratocumuli.</p>
<h2>Come si formano</h2>
<p>Quando due strati d’aria sovrapposti si muovono a velocità diverse, o in direzioni diverse, il confine tra loro può diventare instabile. Lo strato superiore, più veloce, trascina la parte alta di quello inferiore, che si arrotola in una serie di onde arricciate. È lo stesso processo che crea le increspature del vento sull’acqua e fa arricciare le onde. Se lo strato inferiore è abbastanza umido da contenere nubi, le onde diventano visibili come «cavalloni» di Kelvin-Helmholtz. L’instabilità richiede un <b>forte wind shear verticale</b> e uno strato non troppo stabile.</p>
<h2>Come riconoscerle</h2>
<ul>
<li>Una fila di <b>creste regolarmente distanziate</b>, arricciate tutte nella stessa direzione</li>
<li>Sembrano onde che si frangono viste di lato, o una fila di uncini</li>
<li>Di solito sulla sommità o sul bordo di uno strato di nubi</li>
<li>Cambiano e svaniscono in pochi minuti, quindi devi essere rapido</li>
</ul>
<h2>Cosa significano?</h2>
<p>Le nubi di Kelvin-Helmholtz ti dicono che a quella quota c’è un <b>forte wind shear</b>. Per gli aerei può significare turbolenza, e lo stesso processo avviene anche in aria limpida, dove causa la turbolenza in aria chiara che i piloti non possono vedere. A terra le nubi in sé sono innocue e non sono un segnale di previsione affidabile. Compaiono spesso nelle giornate ventose, a volte vicino ai fronti o in zone montuose.</p>
<h2>Quanto sono rare?</h2>
<p>L’instabilità è comune nell’atmosfera, ma diventa visibile solo quando c’è lo strato di nubi giusto esattamente alla quota giusta, e le onde durano solo pochi minuti. Per questo onde di Kelvin-Helmholtz nitide sono considerate poco comuni e molto ambite da chi osserva il cielo. Versioni meno perfette, qualche increspatura lungo il bordo di una nube, si vedono più spesso se le cerchi.</p>
<h2>Dove vederle</h2>
<p>Guarda nelle giornate ventose quando c’è uno strato di nubi vicino alla quota in cui il vento cambia, per esempio vicino ai fronti, sopra le montagne o vicino alla sommità di uno strato di foschia. Possono comparire in ogni stagione e in qualsiasi parte del mondo.</p>
<h2>Nuvole simili</h2>
<ul>
<li>Le nubi <b>undulatus</b> mostrano onde o increspature parallele, ma non si arricciano.</li>
<li>Le <b>nubi lenticolari</b> sono lenti lisce che restano ferme.</li>
<li>L’<b>asperitas</b> è una base caotica e ondulata di uno strato di nubi.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>Tieni la fotocamera pronta nelle giornate ventose con nubi a strati e scatta una raffica o un breve video appena vedi formarsi le creste. La luce laterale di un sole basso dà profondità alle onde. Una foto in Cloud Identifier ti dice a quale nube appartengono le onde; nella chat puoi chiedere cosa significa fluctus.</p>""",
     faq=[("Cosa causa le nubi di Kelvin-Helmholtz?", "Un forte wind shear: uno strato d’aria più veloce che scorre sopra uno più lento arrotola la parte alta dello strato nuvoloso inferiore in onde arricciate."),
          ("Le nubi di Kelvin-Helmholtz sono pericolose?", "Non a terra. Indicano wind shear e possibile turbolenza per gli aerei."),
          ("Quanto durano le onde di Kelvin-Helmholtz?", "Di solito solo pochi minuti, prima di rompersi o appiattirsi.")],
     related=["lenticular", "asperitas", "altocumulus"]),

dict(key="virga", kind="k2", lang="it", path="/it/nuvole-speciali/virga/",
     title="Virga: la pioggia che non arriva mai a terra",
     desc="La virga è pioggia o neve che cade da una nube ed evapora prima di toccare terra. Che aspetto ha, perché si forma, cosa significa e quali rischi comporta.",
     h1="Virga",
     intro="La virga è fatta di strisce di pioggia o neve che pendono sotto una nube ed evaporano prima di raggiungere il suolo. Sembrano tentacoli di medusa grigi o bianchi che scendono dalla base della nube.",
     facts=[("Nome ufficiale", "Virga (una particolarità supplementare)"), ("Dove si trova", "Altocumuli, altostrati, cirrocumuli, stratocumuli, cumuli, cumulonembi, nembostrati"),
            ("Aspetto", "Strisce o tende che pendono dalla base e svaniscono prima del suolo"),
            ("Frequente in", "Climi secchi, pomeriggi caldi, davanti ai fronti"), ("Tempo", "Aria secca sotto la nube; possibili raffiche di vento")],
     body="""<h2>Cos’è la virga</h2>
<p>La virga (dal latino «verga» o «striscia») è una <b>particolarità supplementare</b> nella classificazione dell’OMM: scie di precipitazione che pendono dalla base di una nube e non raggiungono la superficie. La precipitazione è reale, ma l’aria sotto la nube è così secca che gocce o fiocchi di neve evaporano o sublimano durante la discesa. Quando invece la precipitazione arriva al suolo, la particolarità si chiama praecipitatio.</p>
<h2>Come riconoscerla</h2>
<ol class="checks">
<li><b>Strisce</b> che pendono in verticale o in obliquo dalla base di una nube.</li>
<li><b>Estremità che svaniscono:</b> le strisce si assottigliano e spariscono prima del suolo.</li>
<li><b>Forma curva:</b> spesso si piegano, perché il vento cambia con la quota e le particelle cadono a velocità diverse.</li>
<li><b>Trama:</b> la virga di pioggia è grigia e liscia; quella di neve è spesso più bianca e fibrosa.</li>
</ol>
<p>Le scie di caduta che pendono da cirri o cirrocumuli sono virga di ghiaccio, che cade da nubi alte. Un «fallstreak hole», o nube bucata, è un varco in uno strato di nubi sopraffuse dove il ghiaccio si è formato ed è precipitato, spesso innescato da un aereo.</p>
<h2>Perché si forma la virga</h2>
<p>La virga è frequente dove l’aria tra la base della nube e il suolo è calda e secca: nei deserti e nelle regioni semiaride, nei caldi pomeriggi estivi con basi delle nubi alte e davanti ai fronti caldi, quando le prime precipitazioni cadono in aria non ancora inumidita. Evaporando, la pioggia inumidisce l’aria sottostante, quindi la virga è spesso la prima fase di una pioggia che alla fine arriva a terra.</p>
<h2>Cosa significa la virga</h2>
<p>La virga significa che l’aria sotto la nube è secca. Può anche significare:</p>
<ul>
<li><b>Raffiche di vento:</b> l’evaporazione raffredda l’aria, che può scendere rapidamente. Sotto la virga delle nubi convettive questo può creare forti correnti discendenti e raffiche improvvise, i cosiddetti microburst secchi, un pericolo noto per l’aviazione.</li>
<li><b>Pioggia in arrivo:</b> se la virga si abbassa nel tempo, la pioggia può cominciare a raggiungere il suolo man mano che l’aria sotto si inumidisce.</li>
<li><b>Rischio incendi:</b> nelle regioni secche, i temporali con virga possono produrre fulmini e raffiche con poca pioggia, che possono innescare e propagare incendi.</li>
</ul>
<p>Se vedi virga sotto nubi torreggianti, fai attenzione a cambiamenti improvvisi del vento e segui le eventuali allerte ufficiali.</p>
<h2>Quando e dove vederla</h2>
<p>La virga si vede in tutto il mondo ma è più frequente in deserti, altopiani e zone interne secche, e nei caldi pomeriggi estivi con basi delle nubi alte. Nei climi più freschi compare spesso da altocumuli e altostrati davanti a un fronte in arrivo.</p>
<h2>Fenomeni simili</h2>
<ul>
<li>Le <b>colonne di pioggia</b> (praecipitatio) raggiungono il suolo; spesso si vedono scurire il paesaggio.</li>
<li>I <b>mammatus</b> sono sacche tondeggianti, non strisce.</li>
<li>Le <b>nubi a imbuto</b> sono coni rotanti e affusolati, non tende morbide. Nel dubbio, mettiti al riparo.</li>
</ul>
<h2>Consigli per le foto</h2>
<p>La virga è più visibile quando è illuminata di lato o da dietro, soprattutto al tramonto, quando le strisce si accendono di arancione. Un teleobiettivo isola le scie contro il cielo. Cloud Identifier può dirti da quale nube cade la virga.</p>""",
     faq=[("Cos’è la virga?", "Pioggia o neve che cade da una nube ma evapora prima di raggiungere il suolo, visibile come strisce che pendono sotto la nube."),
          ("La virga significa che pioverà?", "Non necessariamente. Mostra che sotto la nube l’aria è secca. Se le strisce si abbassano nel tempo, la pioggia può cominciare ad arrivare al suolo."),
          ("La virga è pericolosa?", "Può esserlo. La pioggia che evapora raffredda l’aria e può creare correnti discendenti e raffiche forti e improvvise, soprattutto sotto le nubi convettive.")],
     related=["altocumulus", "rain-clouds", "mammatus"]),

dict(key="pileus", kind="k2", lang="it", path="/it/nuvole-speciali/pileus/",
     title="Pileus: la nube a cuffia sopra un cumulo in crescita",
     desc="Il pileus è una cuffia liscia sopra un cumulo o un cumulonembo in crescita. Come si forma, cosa significa per i temporali e come distinguerlo dalle lenticolari.",
     h1="Pileus (nube a cuffia)",
     intro="Il pileus è una piccola cuffia liscia, o cappuccio, che si forma appena sopra la sommità di un cumulo o di un cumulonembo in rapida salita. È il segno di una corrente ascendente potente e spesso dura solo pochi minuti.",
     facts=[("Nome ufficiale", "Pileus (una nube accessoria)"), ("Dove si trova", "Cumuli (soprattutto congestus) e cumulonembi"),
            ("Aspetto", "Cuffia o cappuccio liscio e sottile sopra la sommità di una nube"), ("Durata", "Minuti; spesso la nube in crescita lo sfonda"),
            ("Tempo", "Forte crescita verticale; possibili rovesci o temporali")],
     body="""<h2>Cos’è il pileus</h2>
<p>Pileus (in latino «berretto di feltro») è una <b>nube accessoria</b> nella classificazione dell’OMM: una piccola nube che si forma in relazione a una nube «madre» più grande. Appare come una cuffia o un cappuccio sottile e liscio sopra la sommità di un cumulo o di un cumulonembo, o attaccato a essa, e a volte viene chiamato sciarpa o nube a cappuccio.</p>
<h2>Come si forma</h2>
<p>Il pileus si forma quando una torre di cumulo cresce verso l’alto molto rapidamente. La nube in salita spinge in alto anche l’aria sopra di sé. Se questo strato sovrastante è umido e vicino alla saturazione, il sollevamento lo raffredda abbastanza da farlo condensare in una nube sottile e liscia, adagiata sulla cupola sottostante. Spesso il cumulo continua a salire e <b>sfonda</b> il pileus, che allora sembra un colletto o una gonna intorno alla torre. Più strati di pileus possono sovrapporsi.</p>
<h2>Come riconoscerlo</h2>
<ul>
<li>Liscio e setoso, a differenza della trama a cavolfiore del cumulo sottostante</li>
<li>Sottile, spesso bianco o iridescente con colori pastello</li>
<li>Poggia direttamente sopra, o appena sopra, la sommità di una nube in crescita</li>
<li>Cambia in fretta: osservalo per qualche minuto e potrebbe venire inghiottito</li>
</ul>
<h2>Cosa significa il pileus</h2>
<p>Il pileus ti dice che un cumulo sta crescendo <b>con vigore</b> e che sopra di esso c’è aria umida. È un segno di atmosfera instabile. La nube sottostante è spesso un cumulus congestus che sta diventando cumulonembo, quindi rovesci, tuoni e fulmini possono seguire entro un’ora circa. Se sei all’aperto e le nubi continuano a crescere, pensa a dove ripararti ed entra al chiuso se senti tuonare.</p>
<h2>Pileus o nube lenticolare?</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Pileus</th><th>Lenticolare</th></tr>
<tr><td>Causa</td><td>Corrente ascendente di un cumulo in crescita</td><td>Vento che scorre sui rilievi (onde orografiche)</td></tr>
<tr><td>Posizione</td><td>Sopra una nube convettiva</td><td>Sopra o sottovento alle montagne</td></tr>
<tr><td>Durata</td><td>Minuti</td><td>Può persistere per ore</td></tr>
</table></div>
<p>Una nube a cappello posata su una vetta è un fenomeno diverso, legato al terreno e non a un cumulo in crescita. Cuffie simili si formano anche sopra le colonne delle eruzioni vulcaniche e i grandi pennacchi degli incendi (pirocumuli).</p>
<h2>Quando e dove vederlo</h2>
<p>Il pileus è più comune nelle giornate calde e umide di primavera ed estate, quando i cumuli crescono in fretta. È frequente anche ai tropici.</p>
<h2>Altre particolarità collegate</h2>
<p>Il <b>velum</b> è un velo ampio e sottile in cui un cumulo cresce, e dura più a lungo di un pileus. Il <b>pannus</b> è fatto di brandelli sfrangiati sotto la base di una nube. Insieme al pileus, sono le nubi accessorie dell’Atlante internazionale delle nubi.</p>
<h2>Consigli per le foto</h2>
<p>Il pileus è fugace, quindi quando vedi torri di cumuli crescere in fretta in un pomeriggio d’estate, continua a guardare le sommità. Uno zoom e un time-lapse o una raffica catturano la cuffia che si forma e viene sfondata. L’iridescenza è frequente, quindi scatta anche quando la cuffia è vicina al sole, senza guardarlo direttamente. Cloud Identifier può confermare la nube sottostante e puoi chiedere della cuffia nella chat.</p>""",
     faq=[("Cosa significa una nube pileus?", "Significa che il cumulo sottostante sta crescendo rapidamente in un’atmosfera instabile. Possono seguire rovesci o temporali."),
          ("Quanto dura una nube pileus?", "Di solito solo pochi minuti, finché la nube in crescita non la sfonda o finché non evapora."),
          ("Perché le nubi pileus sono spesso colorate?", "Sono sottili e fatte di goccioline piccole e uniformi che diffrangono la luce del sole, producendo colori pastello iridescenti.")],
     related=["cumulus", "cumulonimbus", "lenticular"]),

dict(key="asperitas", kind="k2", lang="it", path="/it/nuvole-speciali/asperitas/",
     title="Asperitas: la nuvola ondulata dall’aspetto tempestoso",
     desc="L’asperitas ha una base ondulata e drammatica, come un mare agitato visto da sotto. Cos’è, come è entrata nell’Atlante delle nubi e cosa significa per il tempo.",
     h1="Nubi asperitas",
     intro="L’asperitas è una particolarità spettacolare con una base ondulata e caotica che ricorda un mare agitato visto da sotto. È stata riconosciuta ufficialmente nell’Atlante internazionale delle nubi dell’OMM nel 2017.",
     facts=[("Nome ufficiale", "Asperitas (una particolarità supplementare)"), ("Dove si trova", "Soprattutto stratocumuli e altocumuli"),
            ("Aspetto", "Ondulazioni caotiche sulla base della nube"), ("Inserita nell’atlante", "Edizione 2017 dell’Atlante internazionale delle nubi"),
            ("Tempo", "Spesso vicino a fenomeni convettivi; di solito non porta maltempo intenso di per sé")],
     body="""<h2>Cos’è l’asperitas</h2>
<p>Asperitas (in latino «asprezza, ruvidità») è una <b>particolarità supplementare</b> visibile sulla base di uno strato di nubi, soprattutto stratocumuli e altocumuli. La parte inferiore ha <b>strutture ondulate</b> ben definite, più caotiche e meno regolari delle onde parallele della varietà undulatus. Vista da sotto, può sembrare la superficie di un mare mosso osservata da sott’acqua.</p>
<h2>Come è entrata nell’Atlante delle nubi</h2>
<p>L’asperitas è un raro caso di particolarità proposta da appassionati del cielo. Le foto condivise dai membri della Cloud Appreciation Society di molti paesi portarono a una proposta, pubblicata dapprima con il nome «undulatus asperatus». Dopo una revisione, l’Organizzazione Meteorologica Mondiale l’ha inclusa come particolarità supplementare asperitas nell’edizione 2017 dell’Atlante internazionale delle nubi, la prima nuova classificazione di nubi da decenni.</p>
<h2>Come riconoscerla</h2>
<ul>
<li>Una <b>base ruvida e ondulata</b>, con avvallamenti e rigonfiamenti in direzioni diverse</li>
<li>Forte contrasto e ombre scure, per cui sembra spesso tempestosa</li>
<li>Di solito uno strato continuo, non sacche tondeggianti separate</li>
<li>Più visibile con la luce laterale di un sole basso</li>
</ul>
<h2>Come si forma</h2>
<p>La fisica dell’asperitas è ancora oggetto di studio. Le ipotesi principali riguardano onde sulla base di uno strato di nubi, forse create dal wind shear, da onde di gravità o da aria più fredda che scende dalla nube, in modo simile ai mammatus. Si vede spesso nei pressi di fenomeni convettivi, per esempio dopo che i temporali del mattino si sono esauriti.</p>
<h2>Cosa significa</h2>
<p>L’asperitas sembra minacciosa, ma di solito non porta maltempo intenso di per sé. La sua presenza suggerisce un’atmosfera turbolenta, forse instabile, a volte vicino ad attività convettiva. Se ci sono altri segni di temporale, come nubi torreggianti, tuoni, raffiche di vento o una nube a mensola, consideralo un temporale e segui le allerte ufficiali. Altrimenti goditi lo spettacolo.</p>
<h2>Nuvole simili</h2>
<div class="table-scroll"><table>
<tr><th>Particolarità</th><th>Differenza</th></tr>
<tr><td>Mammatus</td><td>Sacche tondeggianti separate che pendono, non onde continue</td></tr>
<tr><td>Undulatus</td><td>Onde o increspature regolari e parallele</td></tr>
<tr><td>Kelvin-Helmholtz (fluctus)</td><td>Onde arricciate che si frangono lungo il bordo di una nube</td></tr>
</table></div>
<h2>Asperitas e sicurezza</h2>
<p>Poiché l’asperitas compare spesso vicino a temporali in dissolvimento o in sviluppo, tieni d’occhio il resto del cielo. Se la base delle nubi si abbassa, si sentono tuoni o il vento soffia a raffiche improvvise, entra al chiuso. Se l’aria è calma e il resto del cielo è tranquillo, di solito è solo uno strato di nubi spettacolare, ma controlla le previsioni ufficiali se devi stare a lungo all’aperto.</p>
<h2>Dove e quando vederla</h2>
<p>L’asperitas è stata fotografata in tutti i continenti. È poco comune e, poiché si vede spesso su terreni pianeggianti con cieli ampi, pianure e campagne aperte sono buoni posti dove cercarla, soprattutto nelle giornate estive instabili.</p>
<h2>Consigli per le foto</h2>
<p>Un grandangolo puntato dritto verso l’alto mostra al meglio la struttura. Esponi per le nubi e valuta la conversione in bianco e nero per esaltare la trama. Se catturi qualcosa che pensi sia asperitas, Cloud Identifier può dirti a quale strato di nubi appartiene e nella chat puoi fare altre domande sulla particolarità.</p>""",
     faq=[("Cosa significa una nube asperitas?", "Indica uno strato di nubi turbolento, spesso vicino a fenomeni convettivi. Da sola di solito non porta maltempo intenso, anche se sembra tempestosa."),
          ("Quando è stata riconosciuta l’asperitas?", "È stata aggiunta all’Atlante internazionale delle nubi dell’OMM come particolarità supplementare nel 2017, dopo una proposta nata dalle foto di appassionati osservatori di nuvole."),
          ("Che differenza c’è tra asperitas e mammatus?", "I mammatus sono sacche tondeggianti separate che pendono da una nube, mentre l’asperitas è una base continua, ondulata e caotica.")],
     related=["mammatus", "kelvin-helmholtz", "stratocumulus"]),
]

# ---------------------------------------------------------------- k3: guides
PAGES += [
dict(key="how-to-identify-clouds", kind="k3", lang="it", path="/it/guide/come-riconoscere-le-nuvole/",
     title="Come riconoscere le nuvole: un metodo semplice passo dopo passo",
     desc="Come riconoscere le nuvole in quattro passi: quota, forma, spessore e precipitazioni. Un metodo semplice per i 10 tipi di nuvole, con prove ed errori comuni.",
     h1="Come riconoscere le nuvole",
     intro="Riconoscere le nuvole è più facile di quanto sembri, una volta capito quali indizi contano. Questo metodo passo dopo passo ti aiuta a dare un nome a uno qualsiasi dei dieci tipi principali in meno di un minuto.",
     facts=[],
     body="""<h2>Le quattro domande</h2>
<p>Ogni nome di nube dell’Atlante internazionale delle nubi dell’OMM descrive due cose: <b>quanto è alta</b> la nube e <b>che forma</b> ha. Aggiungi quanto è spessa e se ne cade qualcosa, e puoi riconoscere quasi ogni nuvola.</p>
<ol class="checks">
<li><b>Quanto è alta?</b> Alta (cirro-), media (alto-) o bassa.</li>
<li><b>Che forma ha?</b> Ammassi (cumulus), strati (stratus) o striature (cirrus).</li>
<li><b>Quanto è spessa?</b> Il sole la attraversa, è attenuato o è nascosto?</li>
<li><b>Cade qualcosa?</b> Niente, pioviggine, pioggia continua o rovesci forti.</li>
</ol>
<h2>Passo 1: valuta la quota</h2>
<p>La quota è l’indizio più difficile da giudicare a occhio. Usa questi suggerimenti:</p>
<ul>
<li>Le <b>nubi alte</b> (circa 5–13 km alle medie latitudini) sono sottili, bianche e fatte di ghiaccio. Sembrano fibrose o setose, mai grigio scuro.</li>
<li>Le <b>nubi medie</b> (circa 2–7 km) sono grigie o bianche e sembrano più lontane delle cime delle colline.</li>
<li>Le <b>nubi basse</b> (sotto i 2 km circa) sembrano vicine, possono nascondere la cima di colline o edifici alti e spesso si muovono veloci.</li>
</ul>
<p>La <b>prova del braccio teso</b> aiuta con le nubi a banchi: tendi il braccio e confronta una singola nuvoletta con le dita. Più piccola di un mignolo è di solito un cirrocumulo (alto), da uno a tre dita circa un altocumulo (medio), più grande uno stratocumulo (basso).</p>
<h2>Passo 2: osserva la forma</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Ammassi</th><th>Strati</th><th>Striature/chiazze</th></tr>
<tr><td>Alte</td><td>Cirrocumulus (granelli minuscoli)</td><td>Cirrostratus</td><td>Cirrus</td></tr>
<tr><td>Medie</td><td>Altocumulus</td><td>Altostratus</td><td></td></tr>
<tr><td>Basse</td><td>Stratocumulus</td><td>Stratus, nimbostratus</td><td></td></tr>
<tr><td>Verticali</td><td>Cumulus, cumulonimbus</td><td></td><td></td></tr>
</table></div>
<h2>Passo 3: controlla il sole</h2>
<ul>
<li>Sole nitido, ombre visibili, magari un alone: <b>cirrostrato</b>.</li>
<li>Sole sfocato, come dietro un vetro smerigliato: <b>altostrato</b>.</li>
<li>Sole completamente nascosto, cielo grigio scuro: <b>nembostrato</b> o strato spesso.</li>
</ul>
<h2>Passo 4: nota le precipitazioni</h2>
<ul>
<li>Pioviggine: <b>strato</b>.</li>
<li>Pioggia o neve continua per ore: <b>nembostrato</b>.</li>
<li>Rovesci forti e brevi, grandine, tuoni: <b>cumulonembo</b>.</li>
<li>Strisce che svaniscono prima del suolo: <b>virga</b> da una nube media o alta.</li>
</ul>
<h2>Errori comuni</h2>
<ul>
<li><b>Chiamare cumulo ogni nuvola gonfia.</b> Se i grumi sono uniti in uno strato, probabilmente è uno stratocumulo o un altocumulo.</li>
<li><b>Confondere le scie di condensazione con i cirri.</b> Le scie sono dritte e seguono le rotte aeree.</li>
<li><b>Ignorare i cambiamenti.</b> Le nuvole evolvono. Riguarda dopo 15 minuti: un cumulo potrebbe essere diventato un congestus torreggiante.</li>
<li><b>Usare un solo indizio.</b> Combina quota, forma e spessore per una risposta affidabile.</li>
</ul>
<h2>Impara un livello alla volta</h2>
<p>Un buon modo per esercitarsi è partire dalle tre nubi alte, le più facili da riconoscere perché sottili, bianche e ghiacciate. Poi aggiungi le nubi medie e infine quelle basse. Dopo qualche settimana passata a guardare regolarmente in alto, la maggior parte dei cieli diventa facile da leggere.</p>
<h2>Usa gli strumenti</h2>
<p>Prova il quiz per trovare il tipo di nuvola, cinque domande veloci, oppure scatta una foto con Cloud Identifier: l’app riconosce il tipo di nuvola e ti spiega il tempo che suggerisce, la sua quota e le sue caratteristiche, e puoi fare altre domande nella chat. Esercitarsi con entrambi è il modo più rapido per allenare l’occhio.</p>""",
     faq=[("Qual è il modo più facile per riconoscere le nuvole?", "Fatti quattro domande: quanto è alta, che forma ha (ammassi, strati o striature), si vede il sole attraverso e ne cade qualcosa."),
          ("Come capisco quanto è alta una nuvola?", "Guarda trama e dimensioni. Le nubi alte sono sottili, bianche e fibrose. Per le nubi a banchi, confronta un elemento con le dita a braccio teso: gli elementi più piccoli sono di solito più alti."),
          ("Un’app può riconoscere le nuvole da una foto?", "Sì. Cloud Identifier riconosce il tipo di nuvola da una foto e ne spiega tempo, altitudine e caratteristiche. Combinala con la tua osservazione per il risultato migliore.")],
     related=["cloud-types-chart", "cumulus", "cloud-altitude-levels"]),

dict(key="cloud-types-chart", kind="k3", lang="it", path="/it/guide/tabella-tipi-di-nuvole/",
     title="Tabella dei tipi di nuvole: le 10 nubi per quota, forma e tempo",
     desc="Una tabella dei tipi di nuvole con tutti i 10 generi: altitudine, sigla, aspetto, pioggia e il tempo che suggerisce ciascuno, più le radici latine dei nomi.",
     h1="Tabella dei tipi di nuvole",
     intro="Questa tabella mette a confronto i dieci tipi principali di nuvole: a che quota si formano, che aspetto hanno e che tempo portano di solito. Usala come riferimento rapido quando guardi il cielo.",
     facts=[],
     body="""<h2>I dieci generi di nubi</h2>
<p>L’Atlante internazionale delle nubi dell’Organizzazione Meteorologica Mondiale raggruppa le nubi in dieci generi. Le quote qui sotto sono tipiche delle medie latitudini; ai tropici le nubi si formano più in alto e vicino ai poli più in basso.</p>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Sigla</th><th>Livello</th><th>Base tipica</th><th>Aspetto</th><th>Precipitazioni</th></tr>
<tr><td>Cirrus</td><td>Ci</td><td>Alto</td><td>5–13 km</td><td>Striature bianche fibrose, uncini</td><td>Nessuna al suolo</td></tr>
<tr><td>Cirrocumulus</td><td>Cc</td><td>Alto</td><td>5–12 km</td><td>Minuscoli granelli o increspature bianche</td><td>Nessuna</td></tr>
<tr><td>Cirrostratus</td><td>Cs</td><td>Alto</td><td>5–12 km</td><td>Velo sottile e lattiginoso, alone</td><td>Nessuna</td></tr>
<tr><td>Altocumulus</td><td>Ac</td><td>Medio</td><td>2–7 km</td><td>Banchi tondeggianti bianco-grigi, rotoli</td><td>Rare; virga</td></tr>
<tr><td>Altostratus</td><td>As</td><td>Medio</td><td>2–7 km</td><td>Strato grigio, sole slavato</td><td>Pioggia o neve leggera</td></tr>
<tr><td>Nimbostratus</td><td>Ns</td><td>Medio/basso</td><td>Di solito sotto i 2 km</td><td>Strato spesso grigio scuro</td><td>Pioggia o neve continua</td></tr>
<tr><td>Stratocumulus</td><td>Sc</td><td>Basso</td><td>0,5–2 km</td><td>Grumi o rotoli bianco-grigi in uno strato</td><td>Occasionale pioviggine o pioggia leggera</td></tr>
<tr><td>Stratus</td><td>St</td><td>Basso</td><td>Suolo–0,5 km</td><td>Strato grigio piatto, nasconde le colline</td><td>Pioviggine</td></tr>
<tr><td>Cumulus</td><td>Cu</td><td>Base bassa, cresce in alto</td><td>0,5–2 km</td><td>Ammassi gonfi con base piatta</td><td>Da nessuna a rovesci</td></tr>
<tr><td>Cumulonimbus</td><td>Cb</td><td>Base bassa, altissimo</td><td>0,5–2 km</td><td>Torre enorme, sommità a incudine</td><td>Rovesci forti, grandine, tuoni</td></tr>
</table></div>
<h2>Cosa suggerisce ogni nuvola</h2>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Indizio sul tempo</th></tr>
<tr><td>Cirri sparsi</td><td>Bello per ora; osserva se si infittiscono</td></tr>
<tr><td>Cirrostrato con alone</td><td>Possibile fronte caldo entro un giorno circa</td></tr>
<tr><td>Altostrato</td><td>Pioggia o neve spesso entro poche ore</td></tr>
<tr><td>Nembostrato</td><td>Precipitazioni continue per ore</td></tr>
<tr><td>Altocumulus castellanus (al mattino)</td><td>Possibili temporali più tardi</td></tr>
<tr><td>Cumuli piccoli</td><td>Bel tempo</td></tr>
<tr><td>Cumuli torreggianti</td><td>Possibili rovesci</td></tr>
<tr><td>Cumulonembo</td><td>Temporale: mettiti al riparo</td></tr>
<tr><td>Strato, stratocumulo</td><td>Grigio, per lo più asciutto o con pioviggine</td></tr>
</table></div>
<p>Sono schemi generali, non previsioni. Geografia locale e stagione contano, e il servizio meteorologico nazionale ha il quadro completo.</p>
<h2>Il latino dietro i nomi</h2>
<ul>
<li><b>Cirrus</b>: ricciolo o ciocca di capelli (nube alta, fibrosa, di ghiaccio)</li>
<li><b>Cumulus</b>: mucchio, cumulo</li>
<li><b>Stratus</b>: strato, disteso</li>
<li><b>Nimbus</b>: nube di pioggia</li>
<li><b>Alto</b>: da altum, alto; usato per il livello medio</li>
</ul>
<p>Combinandoli, i nomi descrivono la nube: nimbostratus è uno strato di pioggia, stratocumulus uno strato di cumuli, cirrostratus un velo alto.</p>
<h2>Oltre i dieci tipi</h2>
<p>Ogni genere può essere precisato con le <b>specie</b> (forma, come lenticularis o castellanus), le <b>varietà</b> (disposizione e trasparenza, come undulatus o translucidus), le <b>particolarità supplementari</b> e le <b>nubi accessorie</b> (come mamma, virga, arcus e pileus). Le nuvole speciali come i mammatus, le nubi lenticolari e le nubi a mensola sono descritte in questo modo.</p>
<h2>Nuvole che si trasformano in altre</h2>
<p>Le nuvole si trasformano spesso in altri tipi, e la classificazione ha un modo per dirlo: un suffisso di «nube madre». Per esempio, uno stratocumulo nato da cumuli che si allargano si chiama stratocumulus cumulogenitus, e un cirro nato dall’incudine di un cumulonembo è un cirrus cumulonimbogenitus.</p>
<h2>Usa la tabella all’aperto</h2>
<p>Parti dal livello, poi la forma, poi controlla il sole. Se due righe sembrano adatte, guarda le foto nella guida di ogni nuvola. Oppure scatta una foto con Cloud Identifier, che risponde con il tipo di nuvola, il tempo che suggerisce, la sua altitudine e una descrizione.</p>""",
     faq=[("Quanti tipi di nuvole esistono?", "Nella classificazione dell’OMM ci sono dieci tipi principali (generi), suddivisi a loro volta in specie, varietà e particolarità, che danno molte combinazioni con un nome proprio."),
          ("Quali nuvole portano pioggia?", "Soprattutto il nembostrato (pioggia o neve continua) e il cumulonembo (rovesci forti e temporali). Altostrato, stratocumulo, strato e cumulus congestus possono dare precipitazioni più deboli."),
          ("Quali sono le nuvole più alte?", "Cirri, cirrocumuli e cirrostrati sono le nubi alte. La sommità dei cumulonembi può arrivare ancora più in alto, e le nubi nottilucenti si formano molto sopra tutte, a circa 80 km.")],
     related=["how-to-identify-clouds", "cloud-altitude-levels", "cirrus"]),

dict(key="clouds-and-weather-forecast", kind="k3", lang="it", path="/it/guide/nuvole-e-previsioni-meteo/",
     title="Prevedere il tempo dalle nuvole: cosa ti dice il cielo",
     desc="Come leggere il tempo dalle nuvole: la sequenza del fronte caldo, i segni dei temporali, le nubi di bel tempo e i vecchi proverbi, con i limiti del metodo.",
     h1="Leggere il tempo dalle nuvole",
     intro="Molto prima dei satelliti meteo, le persone leggevano il cielo per intuire cosa avrebbero portato le ore successive. Le nuvole danno ancora oggi indizi utili, purché le consideri indizi e non una previsione.",
     facts=[],
     body="""<h2>Osserva la tendenza, non una singola nuvola</h2>
<p>Una nuvola da sola dice poco. Ciò che aiuta è <b>come cambia il cielo</b> nell’arco di un’ora o di diverse ore: le nubi si infittiscono e si abbassano, oppure si assottigliano e si alzano? I cumuli crescono in altezza o restano piatti? Guarda il cielo al mattino, a mezzogiorno e nel pomeriggio, e confronta.</p>
<h2>La sequenza del fronte caldo</h2>
<p>Alle medie latitudini molte fasi piovose arrivano con un fronte caldo, e la sequenza di nubi che lo precede è uno dei segnali più affidabili del cielo:</p>
<ol>
<li><b>Cirri</b> si allargano su un cielo azzurro, spesso 12–24 ore prima.</li>
<li>Si infittiscono in un <b>cirrostrato</b>, un velo lattiginoso, spesso con un alone intorno al sole o alla luna.</li>
<li>Il velo si ispessisce in un <b>altostrato</b> grigio; il sole sembra dietro un vetro smerigliato.</li>
<li>Arriva il <b>nembostrato</b>, basso e scuro, con pioggia o neve continua che può durare ore.</li>
</ol>
<p>Durante questa sequenza il vento spesso ruota in senso antiorario (nell’emisfero boreale) e la pressione scende. Non ogni alone porta pioggia; a volte la nube si assottiglia di nuovo.</p>
<h2>Segni di rovesci e temporali</h2>
<ul>
<li><b>Altocumulus castellanus o floccus</b> in una mattina calda e umida: l’aria in quota è instabile e nel pomeriggio possono svilupparsi temporali.</li>
<li><b>Cumuli che crescono più alti che larghi</b> prima di mezzogiorno, con sommità dure a cavolfiore: possibili rovesci.</li>
<li><b>Sommità che diventano fibrose o si allargano in un’incudine</b>: la nube è ormai un cumulonembo. Possono seguire tuoni, fulmini, pioggia forte o grandine.</li>
<li><b>Una nube a mensola</b> in avvicinamento: raffiche forti e pioggia intensa entro pochi minuti. Entra al chiuso.</li>
</ul>
<h2>Segni di tempo stabile</h2>
<ul>
<li>Piccoli <b>cumulus humilis</b> piatti che compaiono in tarda mattinata e si dissolvono la sera.</li>
<li><b>Nebbia</b> o strati mattutini nelle valli che si diradano entro mezzogiorno, tipici dell’alta pressione.</li>
<li><b>Scie di condensazione</b> che spariscono subito, un indizio che l’aria in quota è secca.</li>
</ul>
<h2>I vecchi proverbi: veri o falsi?</h2>
<div class="table-scroll"><table>
<tr><th>Proverbio</th><th>Verdetto</th></tr>
<tr><td>Rosso di sera, bel tempo si spera; rosso di mattina, la pioggia s’avvicina</td><td>In parte vero alle medie latitudini, dove il tempo si sposta di solito da ovest a est: un orizzonte occidentale sereno al tramonto lascia passare la luce rossa; un cielo rosso a est al mattino può indicare nubi in arrivo da ovest.</td></tr>
<tr><td>Cielo a pecorelle, acqua a catinelle</td><td>Spesso vero: cirri e cirrocumuli/altocumuli possono precedere un fronte.</td></tr>
<tr><td>Cerchio lontano, pioggia vicina</td><td>A volte vero: un alone indica un cirrostrato, che spesso arriva prima di un fronte caldo.</td></tr>
<tr><td>Più alte sono le nuvole, più bello è il tempo</td><td>Grosso modo vero: basi alte significano aria più secca vicino al suolo.</td></tr>
</table></div>
<h2>I limiti della lettura del cielo</h2>
<p>Le nuvole mostrano il tempo nel tuo campo visivo, al massimo qualche decina di chilometri. Non possono dirti nulla di una perturbazione oltre l’orizzonte, di quanta pioggia cadrà o di quando esattamente. Montagne, coste e laghi creano nubi locali che non seguono le regole classiche. E ai tropici molte delle sequenze delle medie latitudini non valgono. Per tutto ciò che conta, da un’escursione al maltempo intenso, consulta il servizio meteorologico nazionale e segui le allerte ufficiali.</p>
<h2>Esercitati</h2>
<p>Tieni un piccolo diario del cielo: annota le nuvole del mattino e cosa è successo dopo. Cloud Identifier può aiutarti: scatta una foto, guarda il tipo di nuvola e il tempo che suggerisce, salvala nella cronologia, e col tempo imparerai a conoscere il tuo cielo.</p>""",
     faq=[("Si può prevedere il tempo guardando le nuvole?", "Puoi ricavare indizi utili per le ore successive, come un fronte in arrivo o temporali in sviluppo, ma le nuvole non sostituiscono una previsione ufficiale."),
          ("Quali nuvole annunciano pioggia?", "Un cirrostrato che si infittisce seguito da un altostrato significa spesso pioggia entro poche ore. Cumuli che crescono in fretta in torri alte possono portare rovesci e temporali."),
          ("«Rosso di sera, bel tempo si spera» è vero?", "In parte, alle medie latitudini dove il tempo si sposta di solito da ovest a est. Funziona meglio come indizio che come regola.")],
     related=["cirrostratus", "rain-clouds", "storm-clouds"]),

dict(key="rain-clouds", kind="k3", lang="it", path="/it/guide/nuvole-di-pioggia/",
     title="Nuvole di pioggia: quali nuvole portano pioggia e come capirlo",
     desc="Quali nuvole portano pioggia? Il nembostrato per la pioggia continua, il cumulonembo per i rovesci, più pioviggine e virga. Come capire quando inizia a piovere.",
     h1="Nuvole di pioggia",
     intro="Non tutte le nuvole grigie portano pioggia, e alcune bianche sì. Questa guida spiega quali nuvole producono pioggia, che tipo di pioggia aspettarsi da ciascuna e come capire quando sta per iniziare.",
     facts=[],
     body="""<h2>Perché solo alcune nuvole danno pioggia</h2>
<p>Le goccioline delle nubi sono minuscole, circa un centesimo di millimetro, e galleggiano nell’aria. Per cadere come pioggia devono crescere di circa un milione di volte in volume. Succede in due modi principali: goccioline che si scontrano e si uniscono in nubi spesse e umide, oppure cristalli di ghiaccio che crescono a spese delle goccioline sopraffuse e cadono, fondendo in pioggia durante la discesa. Entrambi richiedono una <b>nube spessa</b>, con molta umidità e abbastanza tempo. Ecco perché nubi sottili come i cirri o i piccoli cumuli non danno pioggia, mentre le nubi profonde sì.</p>
<h2>Le principali nuvole di pioggia</h2>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Tipo di pioggia</th><th>Durata</th></tr>
<tr><td>Nimbostratus</td><td>Pioggia o neve regolare e moderata</td><td>Ore</td></tr>
<tr><td>Cumulonimbus</td><td>Rovesci forti, grandine, tuoni</td><td>Da minuti a circa un’ora nello stesso punto</td></tr>
<tr><td>Cumulus congestus</td><td>Rovesci</td><td>Breve</td></tr>
<tr><td>Altostratus</td><td>Pioggia o neve leggera, spesso virga</td><td>Variabile</td></tr>
<tr><td>Stratocumulus</td><td>Occasionale pioggia leggera o pioviggine</td><td>Brevi episodi</td></tr>
<tr><td>Stratus</td><td>Pioviggine</td><td>Può durare a lungo</td></tr>
</table></div>
<h2>Pioggia continua o rovesci</h2>
<p>La <b>pioggia continua</b> viene dalle nubi stratificate, soprattutto il nembostrato, che si forma dove l’aria sale lentamente su un’area vasta, come in un fronte caldo. Il cielo è uniformemente grigio e la pioggia inizia gradualmente e dura.</p>
<p>I <b>rovesci</b> vengono dalle nubi convettive, cumulus congestus e cumulonembi, formate da forti correnti ascendenti locali. Iniziano all’improvviso, sono spesso intensi e smettono in fretta, con schiarite tra uno e l’altro. Una giornata di «sole e rovesci» segue spesso un fronte freddo.</p>
<h2>Segni che sta per piovere</h2>
<ol class="checks">
<li><b>La base delle nubi si abbassa e si scurisce</b> e il sole sparisce del tutto.</li>
<li>In lontananza si vedono <b>colonne di pioggia</b> che si muovono verso di te.</li>
<li><b>Il vento cambia</b>: una raffica fresca improvvisa arriva spesso subito prima di un rovescio.</li>
<li><b>La virga si abbassa</b> finché le strisce toccano il suolo.</li>
<li>Sotto la nube principale compaiono <b>brandelli sfrangiati</b> (stratus fractus).</li>
</ol>
<h2>Perché le nuvole di pioggia sono scure</h2>
<p>Le nubi spesse e piene di goccioline grandi diffondono e assorbono gran parte della luce del sole prima che possa attraversarle, quindi viste da sotto la loro base appare grigio scuro. La stessa nube vista dall’alto, o di lato alla luce del sole, è bianca brillante. Una base scura è un buon indizio di una nube profonda e carica d’acqua.</p>
<h2>Pioviggine, pioggia e virga</h2>
<ul>
<li><b>Pioviggine</b>: gocce finissime, sotto 0,5 mm circa, di solito da uno strato.</li>
<li><b>Pioggia</b>: gocce più grandi, da nembostrati o nubi convettive.</li>
<li><b>Virga</b>: precipitazione che evapora prima di arrivare al suolo.</li>
</ul>
<h2>Sicurezza con la pioggia intensa</h2>
<p>Rovesci intensi e temporali lenti possono causare alluvioni lampo in pochi minuti. Non camminare né guidare mai nell’acqua alta e segui le allerte ufficiali del servizio meteorologico nazionale.</p>
<h2>Controlla il tuo cielo</h2>
<p>Se ti chiedi se le nuvole sopra di te porteranno pioggia, scatta una foto in Cloud Identifier. Ti dice il tipo di nuvola e il tempo che porta di solito, e nella chat puoi chiedere se di solito produce pioggia o rovesci.</p>""",
     faq=[("Quali nuvole portano pioggia?", "Soprattutto il nembostrato (pioggia continua) e il cumulonembo (rovesci forti e temporali). Cumulus congestus, altostrato, stratocumulo e strato possono dare pioggia più debole o pioviggine."),
          ("Perché le nuvole di pioggia sono grigie?", "Sono spesse e piene di goccioline grandi che diffondono e assorbono la luce del sole, quindi viste da sotto la loro base appare scura."),
          ("Come capisco se una nuvola porterà pioggia?", "Cerca una base scura, bassa e sempre più spessa, colonne di pioggia in lontananza, raffiche fresche improvvise e virga che scende sempre più in basso.")],
     related=["nimbostratus", "cumulonimbus", "virga"]),
]

PAGES += [
dict(key="storm-clouds", kind="k3", lang="it", path="/it/guide/nuvole-temporalesche/",
     title="Nuvole temporalesche: come riconoscere un temporale in arrivo",
     desc="Come riconoscere le nuvole da temporale: cumuli torreggianti, incudini, nubi a mensola, nubi a muro e cielo verdastro. Cosa significano e come stare al sicuro.",
     h1="Nuvole temporalesche",
     intro="I temporali nascono da normali cumuli, spesso nel giro di un’ora. Conoscere i segni di un temporale in sviluppo ti dà il tempo di metterti al sicuro.",
     facts=[],
     body="""<h2>Come si sviluppa un temporale</h2>
<p>Un temporale ha bisogno di tre ingredienti: <b>umidità</b>, un’<b>atmosfera instabile</b> (aria calda e umida vicino al suolo con aria più fredda sopra) e qualcosa che <b>sollevi</b> l’aria, come il riscaldamento diurno, un fronte freddo, la brezza di mare o i rilievi. Un temporale tipico attraversa tre fasi:</p>
<ol>
<li><b>Fase di cumulo</b>: il cumulo cresce fino a diventare un alto cumulus congestus con sommità nette a cavolfiore.</li>
<li><b>Fase di maturità</b>: la sommità congela e si allarga in un’incudine; la nube è ora un cumulonembo. Arrivano pioggia forte, fulmini, raffiche e a volte grandine.</li>
<li><b>Fase di dissipazione</b>: prevalgono le correnti discendenti, la pioggia si attenua e l’incudine si allontana, a volte con dei mammatus sotto.</li>
</ol>
<h2>Segnali di allarme nel cielo</h2>
<div class="table-scroll"><table>
<tr><th>Cosa vedi</th><th>Cosa significa</th></tr>
<tr><td>Altocumulus castellanus al mattino</td><td>Aria instabile in quota; possibili temporali più tardi</td></tr>
<tr><td>Cumuli che torreggiano rapidamente, cuffie di pileus</td><td>Forti correnti ascendenti; un temporale può formarsi presto</td></tr>
<tr><td>Incudine che si allarga sopra di te</td><td>C’è un cumulonembo vicino, forse sopravvento</td></tr>
<tr><td>Nube a mensola all’orizzonte</td><td>Fronte delle raffiche: vento forte e pioggia intensa entro pochi minuti</td></tr>
<tr><td>Nube a muro abbassata e rotante</td><td>Possibile supercella; rischio di tornado in alcune regioni</td></tr>
<tr><td>Tinta scura e verdastra sotto il temporale</td><td>Si vede spesso con temporali molto profondi, a volte con grandine</td></tr>
<tr><td>Mammatus sotto un’incudine</td><td>Un temporale forte è o è stato nelle vicinanze</td></tr>
</table></div>
<h2>Tuoni e fulmini</h2>
<p>Se senti il tuono, sei abbastanza vicino da essere colpito da un fulmine, che può cadere ben oltre 10 km dal temporale. Conta i secondi tra il lampo e il tuono e dividi per 3: ottieni la distanza in chilometri. Un intervallo breve e in diminuzione significa che il temporale è vicino e si sta avvicinando.</p>
<h2>Cosa fare</h2>
<ol class="checks">
<li><b>Entra al chiuso</b> in un edificio solido, o in un veicolo con tetto rigido e finestrini chiusi.</li>
<li><b>Evita</b> campi aperti, cime, acqua, alberi isolati, recinzioni metalliche e piccoli ripari.</li>
<li><b>Resta dentro</b> fino a un po’ di tempo dopo l’ultimo tuono; molti servizi meteo consigliano circa 30 minuti.</li>
<li><b>Non guidare mai</b> su strade allagate.</li>
<li><b>Segui le allerte ufficiali</b> del servizio meteorologico nazionale, che usa radar e osservazioni che nessuna foto può sostituire.</li>
</ol>
<h2>Dove e quando si formano i temporali</h2>
<p>I temporali sono più comuni nelle stagioni calde e umide e, sulla terraferma, nel pomeriggio e la sera, quando il riscaldamento diurno raggiunge il massimo. Sul mare hanno spesso il picco di notte. Montagne e coste possono innescare temporali negli stessi luoghi giorno dopo giorno.</p>
<h2>Temporali intensi</h2>
<p>Alcuni temporali diventano intensi, con grandine grossa, venti dannosi, alluvioni lampo o tornado. Le supercelle, temporali di lunga durata con una corrente ascendente in rotazione, sono i più pericolosi. Le allerte per maltempo vengono emesse dai servizi ufficiali; questa guida serve a riconoscere le nuvole, non a decidere quando è sicuro.</p>
<h2>Osservare i temporali in sicurezza</h2>
<p>La vista migliore sui temporali è da lontano, a 30 km o più, da dove si vedono la torre intera e l’incudine. Fotografa da un riparo, tieni una via di uscita e vai via prima che arrivi il temporale. Una volta al sicuro, Cloud Identifier può aiutarti a capire cosa hai fotografato, da una nube a mensola ai mammatus, e rispondere alle tue domande nella chat.</p>""",
     faq=[("Come capisco se sta arrivando un temporale?", "Osserva cumuli che crescono rapidamente in torri alte, un’incudine che si allarga sopra di te, il cielo che si scurisce, una nube a mensola, raffiche fresche improvvise e tuoni. Controlla le allerte ufficiali."),
          ("Quali sono le nuvole dei temporali?", "I cumulonembi. I temporali nascono dai cumulus congestus, e con loro arrivano particolarità come incudini, nubi a mensola, nubi a muro e mammatus."),
          ("Quanto è lontano un temporale?", "Conta i secondi tra lampo e tuono e dividi per 3 per avere i chilometri. Se senti tuonare, comunque, mettiti al riparo.")],
     related=["cumulonimbus", "shelf-cloud", "mammatus"]),

dict(key="cloud-altitude-levels", kind="k3", lang="it", path="/it/guide/altitudine-delle-nuvole/",
     title="Altitudine delle nuvole: nubi alte, medie e basse spiegate",
     desc="A che altezza sono le nuvole? I tre livelli delle nubi con le quote per regioni polari, temperate e tropicali, e semplici metodi per stimare da solo l’altezza.",
     h1="Altitudine delle nuvole",
     intro="I meteorologi dividono le nubi in tre livelli in base all’altezza della base: alte, medie e basse. Alcune nubi, come il cumulonembo, si estendono attraverso tutti e tre.",
     facts=[],
     body="""<h2>I tre livelli (piani)</h2>
<p>L’Atlante internazionale delle nubi dell’OMM divide la bassa atmosfera in tre livelli che si sovrappongono, a volte chiamati piani (in francese étages). La loro quota dipende dalla latitudine, perché la troposfera è più profonda sopra i tropici caldi e meno sopra i poli freddi.</p>
<div class="table-scroll"><table>
<tr><th>Livello</th><th>Regioni polari</th><th>Regioni temperate</th><th>Regioni tropicali</th></tr>
<tr><td>Alto</td><td>3–8 km</td><td>5–13 km</td><td>6–18 km</td></tr>
<tr><td>Medio</td><td>2–4 km</td><td>2–7 km</td><td>2–8 km</td></tr>
<tr><td>Basso</td><td>Suolo–2 km</td><td>Suolo–2 km</td><td>Suolo–2 km</td></tr>
</table></div>
<p>Gli intervalli si sovrappongono e le nubi reali non sempre li rispettano. Considerali valori tipici, non limiti rigidi.</p>
<h2>Quali nubi stanno a quale livello</h2>
<ul>
<li><b>Nubi alte:</b> cirri, cirrocumuli, cirrostrati. Fatte di ghiaccio, sottili e bianche.</li>
<li><b>Nubi medie:</b> altocumuli, altostrati e nembostrati (la cui base di solito scende fino al livello basso).</li>
<li><b>Nubi basse:</b> stratocumuli, strati.</li>
<li><b>Nubi a sviluppo verticale:</b> cumuli e cumulonembi hanno basi basse ma possono crescere attraverso i livelli medio e alto. La sommità di un cumulonembo può arrivare a 12–18 km.</li>
</ul>
<h2>Sopra i fenomeni meteo</h2>
<p>Alcuni tipi di nube si formano molto sopra la troposfera. Le <b>nubi madreperlacee (nubi stratosferiche polari)</b> si formano a circa 15–30 km negli inverni polari e brillano di colori madreperla. Le <b>nubi nottilucenti</b> si formano a circa 80 km nella mesosfera e brillano nelle notti d’estate.</p>
<h2>Come stimare l’altezza di una nuvola</h2>
<ol class="checks">
<li><b>Trama:</b> le nubi fibrose, setose o dall’aspetto ghiacciato sono alte; quelle con bordi netti e a grumi sono più basse.</li>
<li><b>Prova del braccio teso:</b> per le nubi a banchi, confronta un elemento con le dita. Più piccolo di un mignolo è di solito alto; da uno a tre dita è medio; più grande è basso.</li>
<li><b>Punti di riferimento:</b> le nubi che nascondono cime di colline, torri o edifici alti sono basse.</li>
<li><b>Velocità:</b> le nubi basse sembrano muoversi più in fretta di quelle alte, anche con venti simili.</li>
<li><b>Luce del tramonto:</b> le nubi alte restano illuminate più a lungo dopo il tramonto rispetto a quelle basse.</li>
<li><b>Calcolo:</b> per i cumuli, il calcolo della base delle nubi stima la base da temperatura e punto di rugiada, con circa 125 m per ogni °C di differenza.</li>
</ol>
<h2>L’altezza cambia con le stagioni</h2>
<p>Anche la quota delle nubi varia nel corso dell’anno. Nelle calde giornate estive la base dei cumuli è spesso più alta che in primavera, perché l’aria vicino al suolo è più secca rispetto alla sua temperatura. In inverno tutta la troposfera è meno profonda e le nubi alte si formano più in basso.</p>
<h2>Perché la quota conta</h2>
<p>La quota ti dice di cosa è fatta una nube e come si è formata. Le nubi alte sono di ghiaccio e di solito non danno pioggia al suolo; le nubi basse e spesse sono d’acqua e spesso sì. Per l’aviazione, l’altezza dello strato di nubi significativo più basso, chiamato plafond (ceiling), è un valore chiave per la sicurezza, misurato negli aeroporti da strumenti chiamati ceilometri.</p>
<h2>La quota nell’app</h2>
<p>Quando fotografi il cielo con Cloud Identifier, la risposta include l’altitudine tipica del tipo di nuvola riconosciuto, insieme al tempo che suggerisce e a una descrizione. È un intervallo tipico per quel tipo, non una misura della nube nella tua foto.</p>""",
     faq=[("A che altezza sono le nuvole?", "Nelle regioni temperate le nubi basse hanno la base sotto i 2 km circa, quelle medie circa tra 2 e 7 km e quelle alte circa tra 5 e 13 km. Il cumulonembo può estendersi da vicino al suolo fino a 12 km o più."),
          ("Quali sono le nuvole più alte?", "Tra le nubi ordinarie, cirri, cirrocumuli e cirrostrati, più la sommità dei cumulonembi. Sopra ci sono le nubi madreperlacee nella stratosfera e le nubi nottilucenti a circa 80 km."),
          ("Come posso stimare l’altezza di una nuvola?", "Usa trama, dimensioni a braccio teso, punti di riferimento e luce. Per i cumuli, moltiplica la differenza tra temperatura e punto di rugiada per circa 125 m per °C.")],
     related=["cloud-types-chart", "how-to-identify-clouds", "noctilucent"]),

dict(key="cloud-photography-tips", kind="k3", lang="it", path="/it/guide/fotografare-le-nuvole/",
     title="Fotografare le nuvole: consigli per foto del cielo spettacolari",
     desc="Consigli per fotografare le nuvole con telefono e fotocamera: luce, esposizione, polarizzatore, composizione, time-lapse, sicurezza e foto da riconoscere.",
     h1="Fotografare le nuvole",
     intro="Le nuvole sono gratis, cambiano sempre e si vedono da ovunque. Questi consigli ti aiutano a scattare foto del cielo migliori con il telefono o la fotocamera, e foto più facili da riconoscere in seguito.",
     facts=[],
     body="""<h2>La luce è tutto</h2>
<ul>
<li>L’<b>ora d’oro</b>, l’ora dopo l’alba e quella prima del tramonto, regala colori caldi e luce laterale che mostra forma e trama delle nuvole.</li>
<li>L’<b>ora blu e il crepuscolo</b> sono ideali per le nubi alte che brillano dopo il tramonto e, d’estate, per le nubi nottilucenti.</li>
<li>Il <b>mezzogiorno</b> dà una luce più dura, ma è perfetto per cumuli bianchi e nitidi contro un blu intenso.</li>
<li>La <b>luce laterale</b> rivela il rilievo; il <b>controluce</b> crea bordi argentati e raggi di sole tra i varchi.</li>
</ul>
<h2>Esposizione</h2>
<p>I cieli luminosi ingannano le fotocamere. Tocca le nuvole sullo schermo del telefono per impostare messa a fuoco ed esposizione, poi abbassa un po’ l’esposizione per mantenere i dettagli nelle zone chiare. Con una fotocamera usa la compensazione dell’esposizione o controlla l’istogramma. Per i tramonti, esponi per il cielo e lascia il paesaggio in silhouette. Se il tuo dispositivo lo supporta, scatta in RAW per recuperare le alte luci in seguito.</p>
<h2>Polarizzatori e filtri</h2>
<p>Un <b>filtro polarizzatore circolare</b> scurisce il cielo azzurro e fa risaltare le nuvole bianche, con l’effetto massimo a circa 90° dal sole. Usalo con cautela con i grandangoli, perché può rendere il cielo disomogeneo. Alcuni polarizzatori a clip per telefono funzionano bene.</p>
<h2>Composizione</h2>
<ol class="checks">
<li><b>Includi l’orizzonte o un punto di riferimento</b> per la scala: un albero, un edificio o una montagna mostrano quanto è grande e alta la nube.</li>
<li><b>Tieni l’orizzonte basso</b> perché il cielo riempia gran parte dell’inquadratura.</li>
<li><b>Cerca linee guida</b>: strade di nubi, scie di condensazione e file di altocumuli guidano lo sguardo.</li>
<li><b>Usa il grandangolo</b> per cieli ampi e strutture temporalesche; usa lo <b>zoom</b> per dettagli come il pileus o le onde di Kelvin-Helmholtz.</li>
<li><b>Scatta dritto verso l’alto</b> per disegni come l’asperitas o il cielo a pecorelle.</li>
</ol>
<h2>Time-lapse</h2>
<p>Le nuvole rivelano il loro comportamento nel tempo: cumuli che crescono, nubi lenticolari ferme, nebbia che scorre sulle colline. La maggior parte dei telefoni ha una modalità time-lapse. Usa un treppiede o appoggia il telefono su qualcosa di stabile, e registra almeno 10–20 minuti.</p>
<h2>Foto facili da riconoscere</h2>
<p>Se vuoi riconoscere la nube in seguito, qualche abitudine aiuta molto:</p>
<ul>
<li>Inquadra una <b>porzione ampia di cielo</b>, non solo un piccolo ritaglio.</li>
<li>Includi un po’ di <b>orizzonte</b>, così si possono valutare dimensioni e quota.</li>
<li>Evita di mettere il <b>sole direttamente nell’inquadratura</b>, che causa riflessi e nubi scure.</li>
<li>Scatta una <b>seconda foto qualche minuto dopo</b> per mostrare come cambia la nube.</li>
<li>Annota <b>ora e condizioni meteo</b>: pioggia, vento, tuoni.</li>
</ul>
<p>Poi scatta o carica la foto in Cloud Identifier per vedere il tipo di nuvola, il tempo che suggerisce, la sua altitudine e una descrizione, e salvala nella tua galleria personale per costruire la tua collezione di nuvole.</p>
<h2>Sicurezza</h2>
<p>Non guardare mai direttamente il sole, soprattutto attraverso uno zoom o un mirino. Non inseguire i temporali senza preparazione; fotografa da un riparo o da lontano, con una via di fuga. I fulmini possono cadere ben prima della pioggia. Se senti tuonare, entra al chiuso.</p>""",
     faq=[("Qual è il momento migliore per fotografare le nuvole?", "L’ora dopo l’alba e quella prima del tramonto, quando il sole basso illumina le nuvole di lato e aggiunge colore. Il crepuscolo è ideale per le nubi alte e luminose."),
          ("Come faccio risaltare le nuvole nelle foto?", "Abbassa leggermente l’esposizione, usa un filtro polarizzatore a circa 90° dal sole e includi un primo piano o un orizzonte scuro per il contrasto."),
          ("Come devo fotografare una nuvola per riconoscerla?", "Inquadra un’ampia porzione di cielo con un po’ di orizzonte, tieni il sole fuori dall’inquadratura e scatta una seconda foto qualche minuto dopo.")],
     related=["how-to-identify-clouds", "noctilucent", "cumulus"]),

dict(key="cloud-classification-history", kind="k3", lang="it", path="/it/guide/storia-classificazione-nuvole/",
     title="Storia della classificazione delle nuvole: da Luke Howard all’OMM",
     desc="Come le nuvole hanno avuto un nome: la classificazione latina di Luke Howard del 1803, il primo Atlante internazionale delle nubi (1896) e l’edizione OMM 2017.",
     h1="La storia della classificazione delle nuvole",
     intro="Le nuvole hanno ricevuto nomi scientifici solo all’inizio dell’Ottocento. Il sistema usato oggi è nato dai nomi latini di un appassionato ed è diventato un atlante internazionale curato dall’Organizzazione Meteorologica Mondiale.",
     facts=[],
     body="""<h2>Prima dei nomi</h2>
<p>Le persone hanno sempre osservato le nuvole per giudicare il tempo, e molte culture avevano parole proprie per indicarle. Ma per gran parte della storia le nuvole furono considerate troppo mutevoli per essere classificate. Intorno al 1802 il naturalista francese Jean-Baptiste Lamarck propose una serie di nomi in francese, che però non ebbero successo.</p>
<h2>Luke Howard, 1803</h2>
<p>Nel 1802 e 1803 <b>Luke Howard</b>, chimico inglese e meteorologo dilettante, presentò un saggio sulle modificazioni delle nubi. La sua idea chiave era che le nuvole, pur cambiando di continuo, si presentano in poche forme di base a cui si può dare un nome, proprio come piante e animali nel sistema di Linneo. Scelse il <b>latino</b>, la lingua internazionale della scienza di allora, perché i nomi potessero essere usati ovunque.</p>
<ul>
<li><b>Cirrus</b>: fibre o riccioli di capelli</li>
<li><b>Cumulus</b>: mucchi</li>
<li><b>Stratus</b>: strati</li>
<li><b>Nimbus</b>: nube di pioggia</li>
</ul>
<p>Li combinò per descrivere le forme di transizione, come cirrocumulus, cirrostratus e cumulostratus. I suoi nomi divennero presto popolari, e lo scrittore tedesco Goethe fu tra gli ammiratori del suo lavoro.</p>
<h2>Verso un sistema internazionale</h2>
<p>Nel corso dell’Ottocento le reti di osservazione meteorologica crebbero, e i meteorologi avevano bisogno che gli osservatori di paesi diversi descrivessero le nubi allo stesso modo. Il meteorologo svedese <b>Hugo Hildebrandsson</b> e il meteorologo inglese <b>Ralph Abercromby</b> lavorarono a una classificazione che aggiungeva i livelli di quota e nuovi generi come altocumulus e altostratus. Il loro lavoro portò al primo <b>Atlante internazionale delle nubi</b>, pubblicato nel 1896 per il Comitato Meteorologico Internazionale, con fotografie a colori e illustrazioni.</p>
<h2>L’Atlante internazionale delle nubi dell’OMM</h2>
<p>Nel Novecento seguirono nuove edizioni, in particolare nel 1932, nel 1956 e nel 1975 (con un volume II di fotografie nel 1987). Dopo la sua fondazione nel 1950, l’Organizzazione Meteorologica Mondiale ne divenne responsabile. Il sistema che ha codificato è ancora in uso:</p>
<div class="table-scroll"><table>
<tr><th>Livello</th><th>Esempi</th></tr>
<tr><td>Generi (10)</td><td>Cirrus, altocumulus, cumulonimbus…</td></tr>
<tr><td>Specie</td><td>Lenticularis, castellanus, congestus…</td></tr>
<tr><td>Varietà</td><td>Undulatus, radiatus, translucidus…</td></tr>
<tr><td>Particolarità supplementari e nubi accessorie</td><td>Mamma, virga, arcus, pileus…</td></tr>
<tr><td>Nubi madri</td><td>Nube nata da un’altra, per esempio stratocumulus cumulogenitus</td></tr>
</table></div>
<h2>L’edizione online del 2017</h2>
<p>Nel 2017 l’OMM ha pubblicato un nuovo Atlante internazionale delle nubi, interamente online. Ha aggiunto diversi termini nuovi, tra cui:</p>
<ul>
<li><b>Asperitas</b>, una particolarità supplementare proposta grazie alle foto di appassionati osservatori di nuvole</li>
<li><b>Fluctus</b>, per le onde di Kelvin-Helmholtz</li>
<li><b>Murus</b> (nube a muro) e <b>cauda</b> (nube a coda)</li>
<li><b>Cavum</b>, la nube bucata (fallstreak hole)</li>
<li><b>Volutus</b>, una specie di nube a rotolo</li>
<li><b>Homogenitus</b> e altre «nubi speciali», come le scie di condensazione e le nubi prodotte da industrie, incendi (flammagenitus) e cascate</li>
</ul>
<p>L’aggiornamento ha mostrato come la fotografia, e le tante persone che fotografano il cielo, siano diventate parte della scienza delle nubi.</p>
<h2>Dare un nome alle nuvole oggi</h2>
<p>Grazie alle radici latine di Howard, il nome di una nube è una breve descrizione: altostratus undulatus è uno strato ondulato di quota media. Imparare poche radici ti aiuta a capire qualsiasi nome tu senta. Cloud Identifier usa questa classificazione standard, quindi quando fotografi il cielo il tipo che ti indica corrisponde a quello usato dai meteorologi di tutto il mondo.</p>""",
     faq=[("Chi ha dato il nome alle nuvole?", "Luke Howard, chimico inglese e meteorologo dilettante, diede alle nuvole i loro nomi latini (cirrus, cumulus, stratus, nimbus) nel 1802–1803."),
          ("Cos’è l’Atlante internazionale delle nubi?", "È l’opera di riferimento che definisce nomi e classificazione delle nubi. La prima edizione uscì nel 1896; oggi è curato dall’Organizzazione Meteorologica Mondiale, con un’edizione interamente online dal 2017."),
          ("Quando sono stati aggiunti gli ultimi nuovi tipi di nubi?", "Nell’edizione del 2017, che ha aggiunto termini come asperitas, fluctus, murus, cauda, cavum e volutus, e nubi speciali come homogenitus.")],
     related=["cloud-types-chart", "asperitas", "how-to-identify-clouds"]),
]
