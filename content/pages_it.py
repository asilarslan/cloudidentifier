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
<p>Il cirro (dal latino <i>cirrus</i>, «ricciolo di capelli») è il più alto tra i tipi di nuvole comuni. Si forma dove l’aria è molto sotto lo zero, quindi è fatto di cristalli di ghiaccio e non di goccioline d’acqua. Da qui il suo aspetto tipico: <b>filamenti fini, setosi e fibrosi</b> con bordi sfumati, di solito bianco brillante, senza ombreggiature sotto. La sera il cirro è spesso la prima nuvola a tingersi di giallo e rosso e l’ultima a spegnersi, perché è abbastanza alto da ricevere il sole anche quando per te è già tramontato.</p>
<ul>
<li>Filamenti bianchi separati, bande strette o chiazze</li>
<li>Una lucentezza setosa, simile a capelli</li>
<li>Elementi così sottili che il sole li attraversa senza attenuarsi</li>
<li>Striature quasi immobili mentre le nubi più basse scorrono via</li>
</ul>
<h2>Specie e varietà</h2>
<p>L’Atlante internazionale delle nubi descrive diverse specie. <b>Cirrus uncinus</b> ha estremità a uncino o a virgola: sono i classici cirri «a coda di cavallo» (in inglese <i>mares’ tails</i>), in cui i cristalli di ghiaccio cadono da una piccola testa e vengono spinti di lato da venti che cambiano con la quota. <b>Cirrus fibratus</b> è formato da filamenti quasi dritti o leggermente curvi, senza uncini. <b>Cirrus spissatus</b> è abbastanza denso da sembrare grigio controsole e spesso deriva dall’incudine di un temporale. <b>Cirrus castellanus</b> e <b>floccus</b> mostrano piccole torrette o ciuffi. Varietà come <b>radiatus</b> descrivono bande che sembrano convergere verso l’orizzonte.</p>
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
     title="Cirrocumulus: il cielo a pecorelle, significato e come riconoscerlo",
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
     desc="Il cirrostrato è un velo sottile e lattiginoso di nubi di ghiaccio che crea aloni intorno a sole e luna. Come riconoscerlo e perché precede spesso pioggia o neve.",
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
     desc="L’altostrato è uno strato grigio di quota media che fa sembrare il sole dietro un vetro smerigliato. Come riconoscerlo e perché precede spesso la pioggia continua.",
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
     title="Stratocumulus: come riconoscere gli stratocumuli e cosa significano",
     desc="Lo stratocumulo è la nube più comune sulla Terra: grumi e rotoli bassi, grigi o bianchi, con varchi. Come riconoscerlo, distinguerlo dall’altocumulo e cosa significa.",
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
     desc="Lo strato (Stratus) è una nube bassa, grigia e uniforme che può nascondere le colline e portare pioviggine. Come riconoscerlo, il legame con la nebbia e cosa significa.",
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
     desc="Il cumulonembo è la nube del temporale: una torre con sommità a incudine che porta fulmini, pioggia forte, grandine e raffiche. Come riconoscerlo e stare al sicuro.",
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
