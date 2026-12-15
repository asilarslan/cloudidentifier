# Contenu des pages en français pour cloudidentifier.com. Météorologie générale (niveau Atlas international des
# nuages de l’OMM) avec des fourchettes approximatives ; affirmations sur l’app limitées aux fiches des stores et
# aux vraies captures d’écran.

PAGES = []

# ---------------------------------------------------------------- k1 : les 10 genres de nuages
PAGES += [
dict(key="cirrus", kind="k1", lang="fr", path="/fr/types-de-nuages/cirrus/",
     title="Cirrus : nuages en queue de cheval, signification et météo",
     desc="Les cirrus sont de fins nuages de glace, filamenteux, tout en haut du ciel. Comment les reconnaître, ce qu’ils annoncent pour la météo et leurs sosies.",
     h1="Les cirrus",
     intro="Les cirrus sont ces fines traînées blanches, comme des cheveux, que l’on voit très haut dans le ciel, souvent par beau temps. Entièrement composés de cristaux de glace, ils peuvent être le premier signe d’un changement de temps.",
     facts=[("Abréviation", "Ci"), ("Altitude", "Étage supérieur : environ 5–13 km (16 500–43 000 ft) aux latitudes moyennes"),
            ("Composition", "Cristaux de glace"), ("Aspect", "Filaments blancs, traînées, crochets ou touffes plumeuses"),
            ("Précipitations", "Aucune n’atteint le sol"), ("Météo", "Beau pour l’instant ; des cirrus qui envahissent le ciel peuvent précéder un front de 12 à 24 h")],
     body="""<h2>Comment reconnaître un cirrus</h2>
<p>Cirrus (du latin « boucle de cheveux ») est le plus élevé des genres de nuages courants. Il se forme là où l’air est bien en dessous de zéro, si bien qu’il est fait de cristaux de glace et non de gouttelettes d’eau. D’où son aspect typique : <b>des filaments fins, soyeux et fibreux</b> aux bords flous, généralement d’un blanc éclatant, sans ombre en dessous. Le soir, le cirrus est souvent le premier nuage à s’embraser de jaune et de rouge et le dernier à s’éteindre, car il est assez haut pour capter le soleil alors qu’il est déjà couché pour vous.</p>
<ul>
<li>Des filaments blancs séparés, des bandes étroites ou des plaques</li>
<li>Un aspect chevelu ou un reflet soyeux</li>
<li>Des éléments si fins que le soleil brille au travers sans être atténué</li>
<li>Des traînées qui restent presque immobiles pendant que les nuages plus bas défilent</li>
</ul>
<h2>Espèces et variétés</h2>
<p>L’Atlas international des nuages décrit plusieurs espèces. Le <b>cirrus uncinus</b> se termine en crochet ou en virgule : ce sont les fameuses « queues de cheval » (ou « queues de chat »), où des cristaux de glace tombent d’une petite tête et sont balayés de côté par des vents changeants. Le <b>cirrus fibratus</b> est formé de filaments presque droits ou légèrement courbes, sans crochets. Le <b>cirrus spissatus</b> est assez dense pour paraître gris face au soleil et provient souvent de l’enclume d’un orage. Les <b>cirrus castellanus</b> et <b>floccus</b> présentent de petites tourelles ou des flocons. Des variétés comme <b>radiatus</b> décrivent des bandes qui semblent converger vers l’horizon.</p>
<h2>Les cirrus et la météo</h2>
<p>Quelques cirrus épars dans un ciel bleu signifient généralement du beau temps. Ce qu’il faut surveiller, c’est <b>l’évolution dans le temps</b>. Si les cirrus se multiplient, s’épaississent et laissent place à un voile laiteux de cirrostratus puis à un altostratus gris, un front chaud approche probablement, et la pluie ou la neige peut suivre dans les 12 à 24 heures. Le dicton « ciel pommelé et queues de cheval, grands navires ont les voiles basses » évoque cette séquence. C’est un indice, pas une garantie : bien des ciels de cirrus passent sans la moindre pluie.</p>
<p>Des cirrus denses qui dérivent depuis des orages lointains indiquent une convection profonde quelque part en amont, même si votre ciel reste dégagé.</p>
<h2>Les sosies</h2>
<ul>
<li>Les <b>traînées de condensation</b> sont rectilignes, naissent derrière un avion et peuvent s’étaler en voiles semblables à des cirrus. Une vieille traînée étalée est parfois difficile à distinguer d’un cirrus naturel.</li>
<li>Le <b>cirrostratus</b> forme un voile continu plutôt que des traînées séparées ; cherchez un halo autour du soleil.</li>
<li>Le <b>cirrocumulus</b> montre de minuscules grains ou rides, pas des fibres.</li>
<li>L’<b>altostratus</b> est plus gris et plus bas, et voile le soleil au lieu de le laisser briller nettement.</li>
</ul>
<h2>Quand et où l’observer</h2>
<p>Les cirrus apparaissent en toute saison et sous tous les climats, des tropiques aux régions polaires, où ils peuvent se former plus bas car l’air y est plus froid. Ils sont fréquents en avant des perturbations et sous le vent des orages.</p>
<h2>Conseils photo</h2>
<p>Le cirrus est discret : exposez pour le ciel, pas pour le sol, et utilisez un filtre polarisant ou la partie la plus bleue du ciel pour renforcer le contraste. Le lever et le coucher du soleil donnent les plus belles couleurs. Si vous hésitez entre cirrus, cirrostratus ou vieille traînée d’avion, prenez une photo avec Cloud Identifier : l’app nomme le type de nuage et explique le temps qu’il annonce habituellement.</p>""",
     faq=[("Que signifient les cirrus pour la météo ?", "Des cirrus épars annoncent en général du beau temps pour le moment. Des cirrus qui se multiplient et s’épaississent en voile peuvent signaler l’approche d’un front chaud et de la pluie ou de la neige dans la journée qui suit."),
          ("À quelle altitude se trouvent les cirrus ?", "En général entre 5 et 13 km environ (16 500 à 43 000 ft) aux latitudes moyennes, plus haut sous les tropiques et plus bas près des pôles."),
          ("Pourquoi les cirrus sont-ils filamenteux ?", "Ils sont faits de cristaux de glace qui tombent lentement et sont étirés par des vents dont la vitesse et la direction changent avec l’altitude, ce qui crée traînées et crochets."),
          ("Les « queues de cheval » sont-elles des cirrus ?", "Oui. « Queues de cheval » est le nom courant du cirrus uncinus, l’espèce aux extrémités en crochet ou en virgule.")],
     related=["cirrostratus", "contrails", "clouds-and-weather-forecast"]),

dict(key="cirrocumulus", kind="k1", lang="fr", path="/fr/types-de-nuages/cirrocumulus/",
     title="Cirrocumulus : ciel pommelé, signification et identification",
     desc="Le cirrocumulus forme un ciel pommelé de minuscules rides blanches en altitude. Comment le reconnaître, le distinguer de l’altocumulus et ce qu’il annonce.",
     h1="Les cirrocumulus",
     intro="Le cirrocumulus est une couche haute et mince de minuscules nuages blancs disposés en rides ou en grains : le ciel pommelé classique. C’est l’un des genres les moins fréquents, et il dure rarement longtemps.",
     facts=[("Abréviation", "Cc"), ("Altitude", "Étage supérieur : environ 5–12 km (16 500–40 000 ft)"),
            ("Composition", "Surtout des cristaux de glace, parfois des gouttelettes surfondues"),
            ("Aspect", "Minuscules grains ou rides blancs, sans ombre"),
            ("Précipitations", "Aucune"), ("Météo", "Beau ; peut signaler une humidité croissante en altitude")],
     body="""<h2>Comment reconnaître un cirrocumulus</h2>
<p>Cirrocumulus associe « cirrus » (haut, glacé) et « cumulus » (amas). Il se présente comme un voile ou une plaque mince faite de <b>très petits éléments</b> : grains, rides ou minuscules flocons arrondis, souvent alignés en rangées régulières. Les critères clés sont la taille et l’ombre. Chaque élément est minuscule, et le cirrocumulus n’a <b>aucune ombre grise</b> sur sa face inférieure : il est uniformément blanc ou pâle.</p>
<ol class="checks">
<li><b>Test de la taille :</b> tendez le bras. Chaque élément doit être plus étroit que votre petit doigt. S’ils font environ un à trois doigts de large, il s’agit probablement d’un altocumulus.</li>
<li><b>Ombre :</b> le cirrocumulus est entièrement blanc. L’altocumulus présente généralement des parties plus sombres.</li>
<li><b>Texture :</b> il évoque souvent des écailles de poisson, des rides de sable ou un fin nid d’abeilles.</li>
</ol>
<h2>Espèces et variétés</h2>
<p>Les espèces courantes sont <b>stratiformis</b> (une nappe étendue), <b>lenticularis</b> (des lentilles lisses, souvent près des montagnes), <b>castellanus</b> (de petites tourelles) et <b>floccus</b> (de petits flocons déchiquetés). La variété <b>undulatus</b> montre des ondulations parallèles, et <b>lacunosus</b> un réseau de petits trous ronds. On aperçoit parfois de l’irisation, des couleurs pastel près du soleil, car les éléments peuvent contenir de petites gouttelettes de taille uniforme.</p>
<h2>Pourquoi il dure peu</h2>
<p>Le cirrocumulus se forme souvent quand une fine couche d’air humide en altitude devient légèrement instable et se retourne en minuscules cellules. Les gouttelettes surfondues gèlent vite, et le nuage se transforme alors en cirrus ou en cirrostratus. C’est pourquoi un ciel pommelé ne se voit parfois que peu de temps avant de se fondre en voile ou en traînées.</p>
<h2>Le cirrocumulus et la météo</h2>
<p>À lui seul, le cirrocumulus ne donne pas de pluie. Il montre qu’il y a de l’humidité et un peu d’instabilité en altitude. Lorsqu’il accompagne des cirrus et des cirrostratus qui s’étendent, il peut faire partie du bouclier nuageux élevé qui précède un front chaud : le temps peut alors se dégrader dans la journée. Dans le dicton « ciel pommelé, femme fardée ne sont pas de longue durée », le ciel pommelé peut désigner des cirrocumulus ou des altocumulus ; voyez-y un indice et consultez les prévisions.</p>
<h2>Les sosies</h2>
<div class="table-scroll"><table>
<tr><th>Nuage</th><th>Taille des éléments</th><th>Ombre</th><th>Altitude</th></tr>
<tr><td>Cirrocumulus</td><td>Plus petits qu’un petit doigt</td><td>Aucune</td><td>Haute</td></tr>
<tr><td>Altocumulus</td><td>Environ 1–3 doigts</td><td>Généralement un peu de gris</td><td>Moyenne</td></tr>
<tr><td>Stratocumulus</td><td>Plus gros qu’un poing</td><td>Grise, souvent sombre</td><td>Basse</td></tr>
</table></div>
<p>Le cirrus est fait de filaments fibreux plutôt que de grains, et le cirrostratus est un voile lisse sans éléments visibles.</p>
<h2>Quand et où l’observer</h2>
<p>Le cirrocumulus s’observe partout dans le monde et en toute saison, mais il est moins fréquent que le cirrus ou l’altocumulus et ne couvre généralement qu’une partie du ciel. Cherchez-le en bordure des voiles nuageux élevés, souvent mêlé à des cirrus ou des cirrostratus, et regardez de nouveau quelques minutes plus tard : le motif change vite.</p>
<h2>Conseils photo</h2>
<p>Zoomez ou recadrez pour montrer le motif fin, et incluez un bord éclairé par le soleil ou un nuage plus bas pour l’échelle. Le soleil rasant de l’aube et du crépuscule fait ressortir la texture. Si vous hésitez entre un ciel de cirrocumulus et d’altocumulus, une photo dans Cloud Identifier vous donne le type, l’altitude habituelle et ce qu’il annonce.</p>""",
     faq=[("Qu’est-ce qu’un ciel pommelé ?", "Un ciel couvert de petits nuages disposés régulièrement, qui ressemblent à des écailles de poisson ou à la robe d’une pomme. Il s’agit généralement de cirrocumulus ou d’altocumulus."),
          ("Le cirrocumulus annonce-t-il la pluie ?", "Pas à lui seul. Il peut faire partie de la séquence nuageuse qui précède un front chaud : surveillez si les nuages élevés continuent de s’épaissir."),
          ("Comment distinguer cirrocumulus et altocumulus ?", "Les éléments du cirrocumulus sont minuscules (plus étroits qu’un doigt à bout de bras) et sans ombre. Ceux de l’altocumulus sont plus gros et généralement en partie gris.")],
     related=["altocumulus", "cirrus", "how-to-identify-clouds"]),

dict(key="cirrostratus", kind="k1", lang="fr", path="/fr/types-de-nuages/cirrostratus/",
     title="Cirrostratus : halo autour du soleil et ce qu’il signifie",
     desc="Le cirrostratus est un voile de glace mince et laiteux qui crée des halos autour du soleil et de la lune. Le reconnaître et pourquoi il précède la pluie.",
     h1="Les cirrostratus",
     intro="Le cirrostratus est un voile de glace transparent et blanchâtre qui peut couvrir tout le ciel. Son signe le plus connu est un anneau de lumière autour du soleil ou de la lune : le halo de 22°.",
     facts=[("Abréviation", "Cs"), ("Altitude", "Étage supérieur : environ 5–12 km (16 500–40 000 ft)"),
            ("Composition", "Cristaux de glace"), ("Aspect", "Voile mince et blanc laiteux, lisse ou légèrement fibreux"),
            ("Précipitations", "Aucune"), ("Météo", "Souvent 12 à 24 h avant un front chaud")],
     body="""<h2>Comment reconnaître un cirrostratus</h2>
<p>Le cirrostratus est si mince qu’il passe facilement inaperçu. Le ciel paraît simplement plus pâle et plus laiteux qu’un ciel bleu dégagé, et le soleil projette toujours des ombres. Cherchez ces signes :</p>
<ul>
<li>Un <b>voile blanchâtre</b> sur une partie ou la totalité du ciel, sans éléments distincts</li>
<li>Le soleil ou la lune reste bien visible, avec un contour net</li>
<li>Un <b>halo</b> : un anneau de lumière à environ 22° du soleil ou de la lune (à peu près la largeur d’une main tendue)</li>
<li>Parfois de fines fibres ou stries dans le voile</li>
</ul>
<p>Les halos se forment quand la lumière du soleil est réfractée par des cristaux de glace hexagonaux. En voir un est un indice fort qu’il s’agit d’un cirrostratus. On peut aussi observer des parhélies (points lumineux de part et d’autre du soleil) et des arcs, qui proviennent des mêmes cristaux.</p>
<h2>Espèces</h2>
<p>Le <b>cirrostratus fibratus</b> montre un voile fibreux à fines stries. Le <b>cirrostratus nebulosus</b> est un voile lisse et uniforme, parfois si ténu que seul un halo le trahit. Les variétés <b>duplicatus</b> et <b>undulatus</b> désignent des nappes superposées ou ondulées.</p>
<h2>Le cirrostratus et la météo</h2>
<p>Le cirrostratus est l’étape intermédiaire classique de la séquence nuageuse qui précède un front chaud. Viennent d’abord des cirrus épars, puis un voile de cirrostratus qui s’étend, puis un altostratus gris qui voile le soleil, et enfin un nimbostratus bas et épais avec pluie ou neige continue. Le dicton « halo autour du soleil ou de la lune, pluie ou neige pour demain » reflète cette séquence : un halo apparaît souvent 12 à 24 heures environ avant les précipitations. Beaucoup de halos ne sont pourtant suivis d’aucune pluie, surtout si le voile ne s’épaissit pas. Observez la tendance et consultez une prévision officielle.</p>
<h2>Les sosies</h2>
<ul>
<li>L’<b>altostratus</b> est plus gris et plus épais ; le soleil semble derrière un verre dépoli, sans contour net, et sans halo.</li>
<li>Le <b>cirrus</b> est fait de filaments séparés, avec du ciel bleu entre eux.</li>
<li>La <b>brume sèche ou la fumée</b> blanchissent aussi le ciel, mais ne produisent pas de halo et paraissent souvent brunâtres ou jaunâtres près de l’horizon.</li>
</ul>
<h2>Comment repérer un halo</h2>
<p>Placez-vous à l’ombre d’un bâtiment pour masquer le soleil, puis regardez autour. Un anneau pâle à environ une main tendue du soleil, rougeâtre côté intérieur, confirme la présence d’un nuage de glace. La nuit, un halo autour d’une lune brillante fonctionne de la même façon.</p>
<h2>Quand et où l’observer</h2>
<p>Le cirrostratus s’observe partout dans le monde, en toute saison. Aux latitudes moyennes, on le voit le plus souvent en avant des perturbations qui arrivent par l’ouest. Il peut aussi s’étendre à partir des enclumes de gros orages.</p>
<h2>Conseils photo</h2>
<p>Pour photographier un halo, masquez le soleil avec un bâtiment, un arbre ou votre main et utilisez un grand-angle : un halo de 22° est plus grand qu’on ne l’imagine. Ne regardez jamais le soleil en face. Une photo du voile dans Cloud Identifier vous dira s’il s’agit d’un cirrostratus ou d’un altostratus plus épais, et vous pourrez poser d’autres questions sur le halo dans le chat.</p>""",
     faq=[("Que signifie un halo autour du soleil ?", "Il indique la présence d’un mince nuage de glace, généralement un cirrostratus. Il apparaît souvent avant un front chaud : la pluie ou la neige peut suivre dans la journée, mais pas toujours."),
          ("Comment distinguer cirrostratus et altostratus ?", "À travers un cirrostratus, le soleil est net et projette des ombres, souvent avec un halo. À travers un altostratus, il est voilé et flou, sans halo."),
          ("Le cirrostratus donne-t-il de la pluie ?", "Non. Il est trop mince et trop haut. La pluie éventuelle vient plus tard de nuages plus bas et plus épais si un front arrive.")],
     related=["cirrus", "altostratus", "clouds-and-weather-forecast"]),

dict(key="altocumulus", kind="k1", lang="fr", path="/fr/types-de-nuages/altocumulus/",
     title="Altocumulus : comment les reconnaître et ce qu’ils annoncent",
     desc="L’altocumulus est un nuage de l’étage moyen fait de petits amas arrondis blancs et gris. Le reconnaître, ses espèces et ce qu’il annonce pour la météo.",
     h1="Les altocumulus",
     intro="L’altocumulus est un nuage de l’étage moyen formé de bancs arrondis, de rouleaux ou de rides, blancs avec des ombres grises. C’est l’un des nuages les plus courants et les plus photogéniques, surtout au lever et au coucher du soleil.",
     facts=[("Abréviation", "Ac"), ("Altitude", "Étage moyen : environ 2–7 km (6 500–23 000 ft)"),
            ("Composition", "Surtout des gouttelettes d’eau, souvent surfondues"),
            ("Aspect", "Petits nuages arrondis, rouleaux ou ondulations en bancs ou en nappes"),
            ("Précipitations", "Rarement ; parfois de la virga"), ("Météo", "Généralement beau ; le castellanus peut annoncer des orages plus tard")],
     body="""<h2>Comment reconnaître un altocumulus</h2>
<p>L’altocumulus (« amas élevé », bien qu’il s’agisse d’un nuage moyen) forme des couches ou des bancs composés de nombreux éléments distincts : masses arrondies, rouleaux, galets ou ondulations. Ils sont généralement blancs avec des <b>ombres grises</b>, et souvent alignés en rangées ou en bandes.</p>
<ol class="checks">
<li><b>Taille :</b> à bout de bras, la plupart des éléments font environ un à trois doigts de large. Plus petits, c’est du cirrocumulus ; plus gros, du stratocumulus.</li>
<li><b>Ombre :</b> une partie de chaque élément est grise, contrairement au cirrocumulus tout blanc.</li>
<li><b>Trouées :</b> du ciel bleu ou des nuages plus hauts apparaissent souvent entre les éléments.</li>
<li><b>Couleur au crépuscule :</b> l’altocumulus s’embrase d’orange et de rose de façon spectaculaire au lever et au coucher du soleil.</li>
</ol>
<h2>Espèces et variétés</h2>
<ul>
<li><b>Altocumulus stratiformis :</b> une vaste nappe de petits éléments, la forme la plus courante.</li>
<li><b>Altocumulus lenticularis :</b> des formes lisses en lentille ou en amande, créées par des ondes dans l’air au-dessus des reliefs. Voir les nuages lenticulaires.</li>
<li><b>Altocumulus castellanus :</b> de petites tourelles qui s’élèvent d’une base commune. Par une matinée chaude et humide, il révèle un air instable à l’étage moyen et peut être un signe précoce d’orages l’après-midi.</li>
<li><b>Altocumulus floccus :</b> des flocons déchiquetés, souvent avec de la virga en dessous.</li>
<li>Parmi les variétés : <b>undulatus</b> (ondulations), <b>radiatus</b> (rangées), <b>lacunosus</b> (trous) et <b>translucidus</b>/<b>opacus</b> (mince ou épais).</li>
</ul>
<p>Une <b>couronne</b>, des anneaux colorés serrés autour du soleil ou de la lune, et l’<b>irisation</b> sont fréquentes dans un altocumulus mince, car ses gouttelettes sont petites et de taille semblable.</p>
<h2>L’altocumulus et la météo</h2>
<p>La plupart des ciels d’altocumulus s’accompagnent d’un temps stable, ou variable mais sec. Quelques situations méritent l’attention. Un altocumulus qui s’épaissit et se fond en une couche grise peut faire partie d’un front qui approche. Du castellanus ou du floccus par une chaude matinée d’été suggère une atmosphère instable et des orages possibles plus tard dans la journée. L’altocumulus lenticulaire signale des vents forts en altitude au-dessus des collines ou des montagnes. Comme toujours, ce sont des indices, pas une prévision.</p>
<h2>Les sosies</h2>
<div class="table-scroll"><table>
<tr><th>Nuage</th><th>Altitude</th><th>Taille des éléments à bout de bras</th></tr>
<tr><td>Cirrocumulus</td><td>Haute</td><td>Plus petits qu’un petit doigt, sans ombre</td></tr>
<tr><td>Altocumulus</td><td>Moyenne</td><td>Environ 1–3 doigts, un peu d’ombre</td></tr>
<tr><td>Stratocumulus</td><td>Basse</td><td>De la taille d’un poing ou plus, gris</td></tr>
</table></div>
<p>Les exemples de ce site incluent un vrai résultat Altocumulus photographié au coucher du soleil, avec la description du type, de la météo et de l’altitude donnée par l’app.</p>
<h2>Quand et où l’observer</h2>
<p>L’altocumulus est courant en toute saison et sous tous les climats. Aux latitudes moyennes, il apparaît souvent par temps variable entre deux fronts, les matins d’été avant les orages, et sous le vent des montagnes sous forme de nuages lenticulaires. Il peut côtoyer presque tous les autres genres : cherchez la couche de bancs arrondis à mi-hauteur, au-dessus des cumulus ou stratocumulus bas et sous les cirrus filamenteux. Comme il est fait de petites gouttelettes, il offre souvent les couleurs les plus vives de tous les nuages au lever et au coucher du soleil.</p>
<h2>Conseils photo</h2>
<p>Les plus belles photos d’altocumulus se prennent dans les 20 minutes autour du lever et du coucher du soleil, quand la face inférieure est éclairée. Utilisez un grand-angle pour montrer le motif à travers le ciel, et incluez l’horizon pour l’échelle. Cloud Identifier distingue l’altocumulus de ses sosies en une seule photo.</p>""",
     faq=[("Quel temps annoncent les altocumulus ?", "En général un temps beau ou variable. Un altocumulus qui s’épaissit peut précéder un front, et du castellanus en tourelles par une matinée chaude peut annoncer des orages plus tard."),
          ("À quelle altitude se trouvent les altocumulus ?", "Environ 2 à 7 km (6 500 à 23 000 ft), selon la latitude et la saison."),
          ("Quelle différence entre altocumulus et cirrocumulus ?", "L’altocumulus est plus bas, ses éléments sont plus gros (un à trois doigts à bout de bras) et en partie gris. Le cirrocumulus est plus haut, avec de minuscules grains blancs.")],
     related=["cirrocumulus", "stratocumulus", "lenticular"]),

dict(key="altostratus", kind="k1", lang="fr", path="/fr/types-de-nuages/altostratus/",
     title="Altostratus : ciel gris, soleil voilé et pluie à venir",
     desc="L’altostratus est une nappe grise de l’étage moyen qui voile le soleil comme un verre dépoli. Comment le reconnaître et pourquoi il précède souvent la pluie.",
     h1="Les altostratus",
     intro="L’altostratus est une nappe nuageuse grise ou bleutée qui couvre une grande partie du ciel, voire tout le ciel, et à travers laquelle le soleil apparaît comme derrière un verre dépoli. C’est en général le signe qu’une perturbation arrive.",
     facts=[("Abréviation", "As"), ("Altitude", "Étage moyen : base vers 2–7 km (6 500–23 000 ft), souvent épais de plusieurs km"),
            ("Composition", "Gouttelettes d’eau et cristaux de glace"), ("Aspect", "Nappe grise ou bleutée uniforme ; soleil pâle et voilé"),
            ("Précipitations", "Pluie ou neige faible possible, souvent de la virga"), ("Météo", "Précède souvent une pluie ou une neige continue")],
     body="""<h2>Comment reconnaître un altostratus</h2>
<p>L’altostratus est l’un des nuages les moins spectaculaires, mais l’un des plus utiles pour lire le temps. C’est une <b>couche grise ou gris bleuté sans relief</b> qui peut s’étendre jusqu’à l’horizon. Son test clé, c’est le soleil :</p>
<ul>
<li>Le soleil ou la lune n’apparaît que comme un <b>disque pâle et flou</b>, « comme à travers un verre dépoli ».</li>
<li>Les objets au sol ne projettent <b>pas d’ombres nettes</b>.</li>
<li>Il n’y a <b>pas de halo</b> ; les halos demandent le voile de glace plus mince du cirrostratus.</li>
<li>Les parties plus épaisses peuvent masquer complètement le soleil.</li>
</ul>
<h2>Variétés</h2>
<p>L’altostratus n’a pas d’espèces, seulement des variétés : <b>translucidus</b> (assez mince pour laisser voir le soleil), <b>opacus</b> (assez épais pour le cacher), <b>duplicatus</b> (plusieurs couches), <b>undulatus</b> (ondulé) et <b>radiatus</b> (en bandes). Il présente souvent des particularités comme la <b>virga</b> (des précipitations qui s’évaporent avant d’atteindre le sol) ou des <b>mamma</b> sur sa face inférieure.</p>
<h2>Comment il se forme</h2>
<p>L’altostratus se forme quand une grande masse d’air est soulevée lentement sur une vaste zone, typiquement le long d’un front chaud où l’air chaud et humide glisse au-dessus de l’air plus froid. Comme le soulèvement est doux et étendu, le nuage forme une nappe plutôt que des amas. Il naît souvent d’un cirrostratus qui s’épaissit et peut encore s’épaissir et s’abaisser pour devenir un nimbostratus.</p>
<h2>L’altostratus et la météo</h2>
<p>De tous les nuages de l’étage moyen, l’altostratus est le plus étroitement lié aux précipitations à venir. Dans la séquence classique d’un front chaud, le ciel passe du cirrus au cirrostratus (halo), puis à l’altostratus (soleil voilé), puis au nimbostratus avec pluie ou neige continue, parfois en quelques heures. Une pluie ou une neige faible peut tomber de l’altostratus lui-même. Si vous voyez le soleil s’effacer derrière un voile gris qui s’épaissit et la base des nuages s’abaisser, c’est le bon moment pour consulter les prévisions. L’altostratus peut aussi naître de l’enclume étalée d’un orage ou s’attarder derrière un front sans donner grand-chose.</p>
<h2>Les sosies</h2>
<ul>
<li><b>Cirrostratus :</b> plus mince et plus blanc, le soleil reste net, les ombres sont visibles, souvent avec un halo.</li>
<li><b>Nimbostratus :</b> plus sombre et plus bas, avec une base déchiquetée et des précipitations continues ; le soleil est totalement caché.</li>
<li><b>Stratus :</b> plus bas, il masque souvent le sommet des collines ; il donne de la bruine plutôt que de la pluie. Un jour de stratus bas, le nuage semble proche ; l’altostratus paraît lointain et uniforme.</li>
</ul>
<h2>Quand et où l’observer</h2>
<p>Aux latitudes moyennes, l’altostratus est le plus fréquent en automne, en hiver et au printemps, quand les perturbations passent le plus souvent. Il peut couvrir des milliers de kilomètres carrés : si tout le ciel devient uniformément gris en quelques heures, l’altostratus est un bon candidat.</p>
<h2>Conseils photo</h2>
<p>L’altostratus est difficile à rendre intéressant à lui seul. Incluez le soleil voilé (prudemment, sans le fixer) et un élément au sol pour montrer la lumière terne. Un time-lapse d’un ciel qui passe du cirrostratus à l’altostratus est une excellente façon de documenter l’arrivée d’un front. Une photo dans Cloud Identifier vous dit si vous êtes sous un altostratus ou un nimbostratus, et à quoi vous attendre ensuite.</p>""",
     faq=[("L’altostratus annonce-t-il la pluie ?", "Souvent, oui. Il précède fréquemment de quelques heures la pluie ou la neige continue d’un front qui approche, et de faibles précipitations peuvent en tomber directement."),
          ("Pourquoi le soleil est-il flou à travers un altostratus ?", "Le nuage est assez épais pour diffuser l’essentiel de la lumière : le soleil apparaît comme un disque pâle sans bord net, comme à travers un verre dépoli."),
          ("Quelle différence entre altostratus et nimbostratus ?", "Le nimbostratus est plus bas, plus sombre et plus épais ; il cache complètement le soleil et apporte des précipitations continues. L’altostratus laisse encore deviner le soleil.")],
     related=["cirrostratus", "nimbostratus", "rain-clouds"]),
]

PAGES += [
dict(key="nimbostratus", kind="k1", lang="fr", path="/fr/types-de-nuages/nimbostratus/",
     title="Nimbostratus : le nuage gris de pluie expliqué",
     desc="Le nimbostratus est le nuage gris sombre et épais des longues pluies ou chutes de neige. Le reconnaître, le distinguer du cumulonimbus, sa durée.",
     h1="Les nimbostratus",
     intro="Le nimbostratus est la couche gris sombre et épaisse qui apporte des heures de pluie ou de neige continue. Quand il est au-dessus de vous, tout le ciel paraît terne et le soleil est entièrement caché.",
     facts=[("Abréviation", "Ns"), ("Altitude", "Base généralement basse (sous 2 km environ), sommet souvent vers 3–6 km ou plus"),
            ("Composition", "Gouttelettes, gouttes de pluie, flocons de neige et cristaux de glace"),
            ("Aspect", "Couche gris sombre sans relief, à la base déchiquetée et diffuse"),
            ("Précipitations", "Pluie ou neige continue"), ("Météo", "Longues périodes de précipitations régulières")],
     body="""<h2>Comment reconnaître un nimbostratus</h2>
<p>Le nimbostratus (« couche de pluie ») est le nuage type des jours pluvieux. Il couvre tout le ciel d’une couche <b>gris sombre et uniforme</b>, assez épaisse pour cacher complètement le soleil. Sa base est diffuse, souvent estompée par la pluie ou la neige qui tombe, et des lambeaux de nuages bas déchiquetés (appelés pannus ou « diablotins ») dérivent fréquemment en dessous.</p>
<ol class="checks">
<li><b>Aucun soleil :</b> impossible de dire où il se trouve.</li>
<li><b>Précipitations continues :</b> pluie ou neige régulière, pas en brèves averses.</li>
<li><b>Aucune structure :</b> ni tours, ni rouleaux, ni bancs, juste un gris uniforme.</li>
<li><b>Lumière terne :</b> la journée paraît sombre, même à midi.</li>
</ol>
<h2>Comment il se forme</h2>
<p>Le nimbostratus se forme là où une épaisse couche d’air humide est soulevée lentement sur une vaste zone, typiquement le long d’un front chaud ou au cœur d’une dépression des latitudes moyennes. Il naît généralement d’un altostratus qui s’épaissit et s’abaisse. Bien qu’il soit classé comme nuage bas ou moyen selon les conventions, il est très épais verticalement : il peut s’étendre sur plusieurs kilomètres, ce qui explique qu’il produise autant de précipitations.</p>
<h2>Le nimbostratus et la météo</h2>
<p>Sous un nimbostratus, attendez-vous à une <b>pluie ou une neige régulière et modérée</b> qui peut durer plusieurs heures, parfois presque toute la journée. Elle s’accompagne rarement d’éclairs, de tonnerre ou de grêle. Au passage du front, la pluie a tendance à cesser, le ciel peut se dégager et le vent tourne souvent. En hiver, le nimbostratus est responsable de nombreuses chutes de neige prolongées et, en présence d’une couche chaude en altitude, il peut aussi apporter de la pluie verglaçante : suivez les vigilances officielles.</p>
<h2>Nimbostratus ou cumulonimbus</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nimbostratus</th><th>Cumulonimbus</th></tr>
<tr><td>Forme</td><td>Couche plate sans relief</td><td>Tour immense, souvent avec une enclume</td></tr>
<tr><td>Précipitations</td><td>Régulières, modérées, durables</td><td>Fortes averses, brèves</td></tr>
<tr><td>Tonnerre et grêle</td><td>Peu typiques</td><td>Fréquents</td></tr>
<tr><td>Durée</td><td>Des heures</td><td>Généralement moins d’une heure au même endroit</td></tr>
</table></div>
<p>Des orages peuvent parfois être noyés dans une couche de nimbostratus, invisibles. Si vous entendez le tonnerre sous un ciel gris, considérez qu’il s’agit d’un orage et mettez-vous à l’abri.</p>
<h2>Autres sosies</h2>
<ul>
<li>L’<b>altostratus</b> est plus mince et plus haut ; le soleil s’y devine faiblement.</li>
<li>Le <b>stratus</b> est lui aussi gris et bas, mais plus mince, souvent d’un gris plus clair, et donne de la bruine plutôt que de la pluie.</li>
<li>Le <b>stratocumulus</b> présente des masses et des trouées visibles.</li>
</ul>
<h2>Quand et où l’observer</h2>
<p>Le nimbostratus est le plus fréquent aux latitudes moyennes et élevées, surtout pendant la moitié froide de l’année, quand les perturbations sont nombreuses. Il couvre d’immenses surfaces d’un coup, souvent des centaines de kilomètres : voilà pourquoi un jour de pluie peut être gris partout où vous allez.</p>
<h2>Conseils photo</h2>
<p>Avec le nimbostratus, c’est l’ambiance qui compte, pas la forme. Cherchez des rideaux de pluie sur fond sombre, des lambeaux de nuages bas qui dérivent ou des reflets sur les rues mouillées. Protégez votre téléphone de la pluie. Si vous ne savez pas si ce ciel gris est un nimbostratus ou un altostratus, Cloud Identifier vous le dit à partir d’une photo et explique à quoi vous attendre.</p>""",
     faq=[("Quel temps apportent les nimbostratus ?", "Une pluie ou une neige continue et régulière, qui dure souvent plusieurs heures, en général sans tonnerre ni grêle."),
          ("Le nimbostratus est-il un nuage bas ou moyen ?", "Sa base est généralement basse, mais c’est un nuage épais qui traverse l’étage moyen. Selon les sources, il est classé bas ou moyen ; l’OMM le range parmi les genres de l’étage moyen, avec une base qui descend souvent à l’étage inférieur."),
          ("Le nimbostratus peut-il donner des orages ?", "Pas à lui seul, mais des orages peuvent être cachés dans une couche de nimbostratus. Si vous entendez le tonnerre, mettez-vous à l’abri.")],
     related=["altostratus", "rain-clouds", "stratus"]),

dict(key="stratocumulus", kind="k1", lang="fr", path="/fr/types-de-nuages/stratocumulus/",
     title="Stratocumulus : identification et signification météo",
     desc="Le stratocumulus, nuage le plus répandu sur Terre : masses et rouleaux bas, gris ou blancs, avec des trouées. Le reconnaître et le distinguer de l’altocumulus.",
     h1="Les stratocumulus",
     intro="Le stratocumulus est une couche basse de masses, de rouleaux ou de bancs gris et blancs, souvent avec du ciel bleu entre eux. C’est le genre de nuage le plus répandu sur Terre, surtout au-dessus des océans.",
     facts=[("Abréviation", "Sc"), ("Altitude", "Étage inférieur : base vers 0,5–2 km (1 500–6 500 ft)"),
            ("Composition", "Gouttelettes d’eau"), ("Aspect", "Masses, rouleaux ou bancs gris-blanc en couche"),
            ("Précipitations", "En général aucune ; parfois bruine, pluie ou neige faible"), ("Météo", "Surtout sec, souvent terne ; fréquent par temps stable")],
     body="""<h2>Comment reconnaître un stratocumulus</h2>
<p>Le stratocumulus (« amas en couche ») se situe entre le stratus plat et le cumulus bourgeonnant. Il forme une couche ou des bancs composés de <b>grandes masses arrondies ou de rouleaux</b>, du blanc au gris foncé, généralement soudés entre eux ou séparés par d’étroites trouées.</p>
<ul>
<li><b>Grands éléments :</b> à bout de bras, chaque masse dépasse trois doigts, souvent la taille d’un poing ou plus.</li>
<li><b>Ombres grises :</b> certaines parties du nuage sont d’un gris plus foncé, surtout au centre de chaque masse.</li>
<li><b>Couche à sommet plat :</b> contrairement au cumulus, les éléments ne bourgeonnent pas ; les sommets sont tous à peu près à la même hauteur.</li>
<li><b>Trouées :</b> du ciel bleu ou des rayons de soleil peuvent percer entre les rouleaux.</li>
</ul>
<h2>Espèces et variétés</h2>
<p>Le <b>stratocumulus stratiformis</b> est une nappe étendue. Le <b>lenticularis</b> forme des lentilles lisses dans l’air ondulant près des collines. Le <b>castellanus</b> présente de petites tourelles et peut évoluer en cumulus. Le <b>volutus</b> est un long nuage en rouleau, bas et horizontal. Parmi les variétés : <b>opacus</b> (épais, cache le soleil), <b>translucidus</b> (mince), <b>perlucidus</b> (avec des trouées), <b>undulatus</b> et <b>radiatus</b>. Les exemples de ce site incluent un vrai résultat Stratocumulus de l’app.</p>
<h2>Comment il se forme</h2>
<p>Le stratocumulus se forme souvent quand une couche d’air humide se trouve sous une inversion de température, une couche où la température augmente avec l’altitude et empêche l’air de monter plus haut. Un léger brassage sous l’inversion crée le motif en masses. Il se forme aussi quand les cumulus s’étalent le soir, ou quand un stratus se soulève et se fragmente dans la journée. D’immenses nappes de stratocumulus couvrent une partie des océans subtropicaux, où elles réfléchissent la lumière du soleil et contribuent à refroidir la planète.</p>
<h2>Le stratocumulus et la météo</h2>
<p>Le stratocumulus signifie le plus souvent un temps <b>sec mais gris</b>. Sous un anticyclone en automne et en hiver, il peut persister des jours entiers : c’est la « grisaille anticyclonique ». S’il est épais, il peut donner une faible bruine, une petite pluie ou quelques flocons. Un jour d’été, un stratocumulus qui se fragmente en cumulus séparés indique que l’air se réchauffe et se brasse. À lui seul, ce n’est pas un nuage d’orage.</p>
<h2>Les sosies</h2>
<ul>
<li>L’<b>altocumulus</b> lui ressemble, mais il est plus haut et ses éléments sont plus petits (environ un à trois doigts).</li>
<li>Les <b>cumulus</b> sont séparés, avec des sommets en dôme qui grandissent et des bases plates.</li>
<li>Le <b>stratus</b> est une couche grise uniforme, sans masses.</li>
<li>Le <b>nimbostratus</b> est plus sombre, sans relief, et apporte une pluie continue.</li>
</ul>
<h2>Quand et où l’observer</h2>
<p>Le stratocumulus s’observe presque partout et en toute saison. Il est particulièrement fréquent au-dessus des océans et des côtes, en hiver sous les anticyclones, et le soir quand les cumulus de la journée s’étalent et s’aplatissent.</p>
<h2>Conseils photo</h2>
<p>Le stratocumulus est le plus beau quand le soleil perce et crée des rayons crépusculaires, ces faisceaux de lumière qui s’échappent par les trouées. Un soleil bas fait ressortir le relief des rouleaux. Stratocumulus ou altocumulus ? Prenez une photo dans Cloud Identifier et demandez la différence dans le chat.</p>""",
     faq=[("Les stratocumulus apportent-ils de la pluie ?", "En général non. Un stratocumulus épais peut donner une faible bruine, une petite pluie ou quelques flocons, mais pas de fortes précipitations."),
          ("Pourquoi le stratocumulus est-il si courant ?", "Il se forme facilement sous les inversions de température, très répandues au-dessus des océans et sous les anticyclones : il couvre donc de vastes régions du globe."),
          ("Comment distinguer stratocumulus et altocumulus ?", "Le stratocumulus est plus bas et ses masses paraissent plus grosses : plus de trois doigts à bout de bras. Les éléments de l’altocumulus sont plus petits.")],
     related=["altocumulus", "stratus", "cumulus"]),

dict(key="stratus", kind="k1", lang="fr", path="/fr/types-de-nuages/stratus/",
     title="Stratus : couche grise basse, bruine et brouillard expliqués",
     desc="Le stratus est une couche nuageuse grise, basse et uniforme qui masque les collines et donne de la bruine. Le reconnaître, son lien avec le brouillard.",
     h1="Les stratus",
     intro="Le stratus est une couche de nuage grise, plate et sans relief, tout près du sol : le nuage qui cache les collines et les grands immeubles par un matin maussade. Le brouillard n’est rien d’autre qu’un stratus qui touche le sol.",
     facts=[("Abréviation", "St"), ("Altitude", "Étage inférieur : base du ras du sol à environ 0,5 km (1 500 ft)"),
            ("Composition", "Gouttelettes d’eau"), ("Aspect", "Couche grise uniforme, parfois en lambeaux"),
            ("Précipitations", "Bruine, neige en grains"), ("Météo", "Terne et humide ; se dissipe souvent quand la journée se réchauffe")],
     body="""<h2>Comment reconnaître un stratus</h2>
<p>Le stratus (« couche ») est le plus bas des genres principaux. Il forme une <b>nappe grise uniforme</b> à la base assez régulière, très près du sol. Repérez :</p>
<ol class="checks">
<li><b>Base basse :</b> les grands immeubles, les tours ou le sommet des collines disparaissent dans le nuage.</li>
<li><b>Aucune structure :</b> ni masses, ni rouleaux, ni trouées, juste une couche grise plate.</li>
<li><b>Contour du soleil :</b> quand le stratus est mince, on distingue nettement le contour du soleil à travers, mais sans halo.</li>
<li><b>Bruine :</b> de fines gouttelettes plutôt que de vraies gouttes de pluie.</li>
</ol>
<h2>Espèces et variétés</h2>
<p>Le <b>stratus nebulosus</b> est la couche lisse et sans relief. Le <b>stratus fractus</b> est fait de lambeaux déchiquetés ; quand ils dérivent sous des nuages de pluie, on les appelle souvent « diablotins ». Les variétés sont <b>opacus</b>, <b>translucidus</b> et <b>undulatus</b>.</p>
<h2>Comment il se forme</h2>
<p>Le stratus se forme quand l’air près de la surface se refroidit jusqu’à son point de rosée sans grand mouvement vertical. Causes fréquentes :</p>
<ul>
<li><b>Brouillard qui se lève :</b> par un matin calme, le brouillard se réchauffe par le bas et s’élève en couche de stratus.</li>
<li><b>Advection :</b> de l’air humide qui circule au-dessus d’une mer froide ou d’un sol froid, comme sur de nombreuses côtes.</li>
<li><b>Ascendance orographique :</b> de l’air humide poussé doucement le long d’une pente.</li>
<li><b>Refroidissement par la pluie :</b> du stratus fractus qui se forme dans l’air humide sous un nimbostratus.</li>
</ul>
<h2>Le stratus et la météo</h2>
<p>Le stratus signifie un temps <b>gris, humide et souvent frais</b>, mais pas de forte pluie. Bruine, neige en grains ou rien du tout : c’est typique. Le stratus matinal se dissipe souvent en fin de matinée ou en début d’après-midi quand le soleil réchauffe le sol, en se fragmentant d’abord en stratocumulus ou en cumulus. Le stratus côtier peut persister toute la journée, surtout à la fin du printemps et au début de l’été. Le stratus bas compte beaucoup pour l’aviation, car il peut réduire la visibilité et le plafond nuageux à des niveaux très bas.</p>
<h2>Stratus ou brouillard</h2>
<p>Le brouillard et le stratus sont le même type de nuage. Seule change la position de la base : si le nuage touche le sol et que la visibilité tombe sous 1 km, c’est du brouillard ; si la base est au-dessus du sol, c’est du stratus. En montant une colline dans des nuages bas, vous passez d’un stratus au-dessus de vous à un brouillard autour de vous.</p>
<h2>Les sosies</h2>
<ul>
<li>Le <b>nimbostratus</b> est plus sombre, plus épais et apporte une pluie ou une neige continue.</li>
<li>L’<b>altostratus</b> est plus haut, paraît plus lointain et rend le soleil flou.</li>
<li>Le <b>stratocumulus</b> présente des masses et des trouées visibles.</li>
</ul>
<h2>Quand et où l’observer</h2>
<p>Le stratus est fréquent sur les côtes bordées d’une mer fraîche, dans les vallées après une nuit de brouillard et dans les régions vallonnées à l’air humide. On le voit souvent les matins d’automne et d’hiver, ainsi que dans la « couche marine » des zones côtières à la fin du printemps et au début de l’été.</p>
<h2>Conseils photo</h2>
<p>Le stratus est le plus saisissant quand il enveloppe des collines, des ponts ou des gratte-ciel. Depuis un sommet au-dessus de la couche, vous aurez peut-être une « mer de nuages ». Par jour gris et plat, misez sur les silhouettes et la lumière douce. Une photo dans Cloud Identifier distingue le stratus de l’altostratus et du nimbostratus et vous dit à quoi vous attendre.</p>""",
     faq=[("Le stratus annonce-t-il la pluie ?", "Le stratus donne tout au plus de la bruine, pas une vraie pluie. La pluie continue vient du nimbostratus, plus épais."),
          ("Le brouillard est-il un stratus ?", "Oui. Le brouillard est un nuage de type stratus dont la base touche le sol. Quand le brouillard se lève, il devient souvent une couche de stratus bas."),
          ("Quand le stratus se dissipe-t-il ?", "À l’intérieur des terres, le stratus matinal se dissipe souvent en fin de matinée ou en début d’après-midi, quand le sol se réchauffe. Le stratus côtier peut durer toute la journée.")],
     related=["fog", "nimbostratus", "stratocumulus"]),

dict(key="cumulus", kind="k1", lang="fr", path="/fr/types-de-nuages/cumulus/",
     title="Nuage cumulus : le nuage de beau temps expliqué",
     desc="Les cumulus sont les nuages blancs bourgeonnants à base plate. Comment ils se forment, leurs espèces de humilis à congestus et quand ils deviennent des orages.",
     h1="Les cumulus",
     intro="Les cumulus sont les nuages blancs bourgeonnants classiques, à base plate et grise et au sommet arrondi en chou-fleur. Petits, ils annoncent le beau temps ; hauts et en pleine croissance, ils peuvent donner des averses et des orages.",
     facts=[("Abréviation", "Cu"), ("Altitude", "Base basse, vers 0,5–2 km (1 500–6 500 ft) ; sommets de 1 à plus de 6 km"),
            ("Composition", "Gouttelettes d’eau (glace au sommet des plus grands)"),
            ("Aspect", "Amas blancs séparés, à base plate et sommet en dôme"),
            ("Précipitations", "Aucune pour les petits cumulus ; averses avec le congestus"), ("Météo", "Beau ; une forte croissance peut annoncer des averses")],
     body="""<h2>Comment reconnaître un cumulus</h2>
<p>Le cumulus (« amas ») est le nuage que dessinent les enfants. C’est un <b>nuage séparé, dense, aux contours nets</b>, qui se développe vers le haut en mamelons, en dômes ou en tours. Là où le soleil le frappe, il est d’un blanc éclatant ; sa <b>base est assez plate et plus sombre</b>. Un jour ordinaire, toutes les bases sont à peu près à la même hauteur, comme posées sur une étagère invisible.</p>
<h2>Comment se forme un cumulus</h2>
<p>Quand le soleil chauffe le sol, des bulles d’air chaud (les thermiques) s’élèvent. En montant, elles se refroidissent et, à une certaine hauteur, la vapeur d’eau se condense en gouttelettes : c’est la base plate. Cette hauteur, le niveau de condensation par soulèvement, peut être estimée à partir de la température et du point de rosée ; essayez le calcul de la base des nuages. Le cumulus apparaît généralement en fin de matinée, grandit l’après-midi et se dissout le soir quand le réchauffement cesse.</p>
<h2>Espèces : du beau temps aux averses</h2>
<div class="table-scroll"><table>
<tr><th>Espèce</th><th>Aspect</th><th>Météo</th></tr>
<tr><td>Cumulus humilis</td><td>Petit, aplati, plus large que haut</td><td>Beau temps</td></tr>
<tr><td>Cumulus mediocris</td><td>Hauteur moyenne, à peu près aussi haut que large</td><td>Généralement beau</td></tr>
<tr><td>Cumulus congestus</td><td>Hautes tours en chou-fleur</td><td>Averses possibles ; peut devenir un cumulonimbus</td></tr>
<tr><td>Cumulus fractus</td><td>Lambeaux déchiquetés</td><td>Nuage qui se forme ou se dissout, ou diablotins sous la pluie</td></tr>
</table></div>
<p>Parmi les variétés, <b>radiatus</b> (alignés en rangées appelées « rues de nuages »). Parmi les particularités, <b>pileus</b> (un chapeau lisse au-dessus d’un sommet qui grandit vite) et <b>arcus</b> (un bourrelet à la base quand le cumulus devient un orage).</p>
<h2>Le cumulus et la météo</h2>
<p>De petits cumulus humilis épars par une journée ensoleillée sont signe de beau temps : l’air se brasse, mais une couche stable au-dessus empêche les nuages de grandir. L’essentiel est de surveiller la <b>croissance verticale</b>. Si vers midi les nuages sont plus hauts que larges, avec des sommets durs et nets en chou-fleur (congestus), des averses peuvent se développer. Si les sommets deviennent fibreux et s’étalent en enclume, le nuage est devenu un cumulonimbus : tonnerre, éclairs, fortes pluies ou grêle sont possibles. Dès que vous entendez le tonnerre, rentrez à l’intérieur.</p>
<h2>Les sosies</h2>
<ul>
<li>Le <b>stratocumulus</b> forme une couche de masses soudées à sommet plat, pas des dômes séparés.</li>
<li>L’<b>altocumulus</b> est plus haut, avec des éléments bien plus petits.</li>
<li>Le <b>cumulonimbus</b> est un cumulus devenu un véritable orage, au sommet fibreux ou en enclume.</li>
</ul>
<h2>Quand et où l’observer</h2>
<p>Le cumulus est le plus fréquent au-dessus des terres par journées chaudes et ensoleillées au printemps et en été, et au-dessus des mers chaudes à tout moment. Sur les côtes, il se forme souvent à l’intérieur des terres pendant la journée tandis que la plage reste dégagée, grâce à la brise de mer.</p>
<h2>Conseils photo</h2>
<p>Photographiez les cumulus soleil dans le dos pour des sommets d’un blanc éclatant sur un bleu profond, ou utilisez un polarisant. Un time-lapse montre comment ils se forment et se dissolvent. Les exemples de ce site incluent un vrai résultat Cumulus de Cloud Identifier ; prenez votre propre photo et demandez au chat si les nuages risquent de grandir.</p>""",
     faq=[("Que signifient les cumulus ?", "De petits cumulus plats annoncent le beau temps. Des cumulus hauts qui grandissent (congestus) peuvent donner des averses et se transformer en orages plus tard dans la journée."),
          ("Pourquoi les cumulus ont-ils une base plate ?", "L’air ascendant atteint son niveau de condensation à peu près à la même hauteur sur toute la zone : le nuage se forme à partir de là et les bases s’alignent."),
          ("À quelle altitude se trouvent les cumulus ?", "Leur base se situe généralement entre 0,5 et 2 km environ au-dessus du sol ; les petits font quelques centaines de mètres d’épaisseur, tandis que le congestus peut atteindre 6 km ou plus."),
          ("Les cumulus donnent-ils de la pluie ?", "Les petits cumulus de beau temps, non. Le cumulus congestus peut donner des averses, et un cumulus qui devient cumulonimbus apporte fortes pluies et tonnerre.")],
     related=["cumulonimbus", "stratocumulus", "pileus"]),

dict(key="cumulonimbus", kind="k1", lang="fr", path="/fr/types-de-nuages/cumulonimbus/",
     title="Cumulonimbus : le nuage d’orage, son enclume et la sécurité",
     desc="Le cumulonimbus est le nuage d’orage : une tour géante en enclume qui apporte éclairs, fortes pluies, grêle et rafales. Le reconnaître et se protéger.",
     h1="Les cumulonimbus",
     intro="Le cumulonimbus est le roi des nuages : une masse colossale qui peut s’étendre du voisinage du sol jusqu’au sommet de la troposphère. C’est le seul nuage qui produit éclairs et tonnerre, et il peut apporter fortes pluies, grêle et vents destructeurs.",
     facts=[("Abréviation", "Cb"), ("Altitude", "Base basse (souvent 0,5–2 km) ; sommets couramment à 10–15 km ou plus"),
            ("Composition", "Gouttelettes d’eau en bas, cristaux de glace dans la partie supérieure"),
            ("Aspect", "Tour immense, souvent coiffée d’une enclume plate qui s’étale"),
            ("Précipitations", "Fortes averses, grêle, parfois neige ou grésil"), ("Météo", "Orages ; mettez-vous à l’abri")],
     body="""<h2>Comment reconnaître un cumulonimbus</h2>
<p>Le cumulonimbus (« amas de pluie ») est un cumulus devenu si haut que son sommet gèle. De loin, il ressemble à une <b>montagne de nuages</b>, avec une base sombre, souvent déchiquetée, et une partie supérieure qui devient fibreuse et s’étale. Quand le sommet atteint la couche stable de la tropopause, il s’aplatit en une célèbre <b>enclume</b>.</p>
<ol class="checks">
<li><b>Taille :</b> bien plus haut que les autres nuages, il occupe souvent une grande partie du ciel.</li>
<li><b>Sommet :</b> lisse, fibreux ou en enclume, pas net comme celui d’un cumulus en croissance.</li>
<li><b>Base :</b> sombre, souvent avec des rideaux de pluie, un nuage en arcus ou une zone abaissée.</li>
<li><b>Tonnerre ou éclairs :</b> si vous entendez le tonnerre, un cumulonimbus est tout proche.</li>
</ol>
<h2>Espèces et particularités</h2>
<p>Le <b>cumulonimbus calvus</b> a un sommet qui commence tout juste à perdre sa forme nette en chou-fleur. Le <b>cumulonimbus capillatus</b> a un sommet nettement fibreux et glacé, souvent en enclume (<b>incus</b>). De nombreuses particularités sont liées au cumulonimbus : <b>mamma</b> (poches sous l’enclume), <b>arcus</b> (nuage en rouleau ou en plateau), <b>pileus</b> (chapeau), <b>praecipitatio</b> (rideaux de pluie), <b>virga</b>, <b>murus</b> (nuage-mur) et <b>tuba</b> (nuage en entonnoir).</p>
<h2>Le cumulonimbus et la météo</h2>
<p>Un cumulonimbus peut produire, souvent en peu de temps :</p>
<ul>
<li>Des éclairs et du tonnerre</li>
<li>Des pluies très intenses et des crues soudaines</li>
<li>De la grêle, parfois grosse</li>
<li>De violentes rafales soudaines (front de rafales et rafales descendantes), qui arrivent souvent avant la pluie</li>
<li>Dans certaines régions et conditions, des tornades</li>
</ul>
<p>Un orage unicellulaire peut durer moins d’une heure au même endroit, tandis que les orages multicellulaires organisés, les lignes de grains et les supercellules durent bien plus longtemps et couvrent de vastes zones. Le temps devient généralement plus frais et venteux à l’arrivée de l’orage.</p>
<h2>Sécurité</h2>
<p>Si vous voyez un cumulonimbus approcher ou entendez le tonnerre, <b>rentrez dans un bâtiment ou dans un véhicule à toit rigide</b>. La foudre peut frapper à plusieurs kilomètres en avant de la pluie. Éloignez-vous des champs dégagés, des sommets, de l’eau et des arbres isolés, et attendez un moment après le dernier coup de tonnerre avant de ressortir. Suivez toujours votre service météorologique national et les vigilances officielles ; une photo de nuage ne les remplace jamais.</p>
<h2>Les sosies</h2>
<ul>
<li>Le <b>cumulus congestus</b> a des sommets durs et nets en chou-fleur. Dès que le sommet devient lisse ou fibreux, c’est un cumulonimbus.</li>
<li>Le <b>nimbostratus</b> donne aussi de la pluie, mais sous forme de couche plate avec des précipitations régulières, et généralement sans tonnerre.</li>
</ul>
<h2>Quand et où l’observer</h2>
<p>Le cumulonimbus est le plus fréquent les après-midi chauds et humides d’été au-dessus des terres, toute l’année sous les tropiques, et le long des fronts froids en toute saison. On l’admire le mieux à une distance de 30 à 100 km, d’où l’on voit toute la tour et l’enclume.</p>
<h2>Conseils photo</h2>
<p>Photographiez les orages à distance de sécurité, idéalement quand l’orage s’éloigne de vous. Un grand-angle capture l’enclume ; un time-lapse montre sa croissance explosive. Ne vous mettez jamais en danger pour une photo. Ensuite, Cloud Identifier peut confirmer si votre photo montre un cumulonimbus ou un grand cumulus, et vous pouvez l’interroger sur les particularités que vous avez saisies.</p>""",
     faq=[("Quel temps apporte un cumulonimbus ?", "Des orages : éclairs, fortes pluies, rafales et parfois grêle. Les orages violents peuvent provoquer des vents destructeurs, de gros grêlons, des crues soudaines ou des tornades."),
          ("Pourquoi les cumulonimbus ont-ils une enclume ?", "L’air ascendant atteint une couche stable près de la tropopause et ne peut plus monter : il s’étale latéralement et forme une enclume plate et glacée."),
          ("Quelle hauteur peut atteindre un cumulonimbus ?", "Couramment 10 à 15 km, et jusqu’à 18 km environ ou plus dans les orages tropicaux puissants."),
          ("À quelle distance d’un orage la foudre peut-elle frapper ?", "La foudre peut frapper à bien plus de 10 km de l’orage. Si vous entendez le tonnerre, vous êtes assez près pour être touché : mettez-vous à l’abri.")],
     related=["storm-clouds", "shelf-cloud", "mammatus"]),
]

# ---------------------------------------------------------------- k2 : nuages rares et particuliers
PAGES += [
dict(key="mammatus", kind="k2", lang="fr", path="/fr/nuages-rares/mammatus/",
     title="Nuages mammatus : signification, formation et dangers",
     desc="Les mammatus sont des poches arrondies suspendues sous un nuage, souvent une enclume d’orage. Leur signification, leur formation et s’ils annoncent un danger.",
     h1="Les nuages mammatus",
     intro="Les mammatus sont des poches arrondies suspendues sous un nuage, comme une boîte à œufs à l’envers. Ils ont l’air menaçants et apparaissent souvent près des orages, mais ils ne sont pas dangereux en eux-mêmes.",
     facts=[("Nom officiel", "Mamma (une particularité supplémentaire)"), ("Présents sous", "Surtout les enclumes de cumulonimbus ; aussi altocumulus, altostratus, cirrus, stratocumulus"),
            ("Aspect", "Poches lisses et arrondies pendant sous la base d’un nuage"),
            ("Durée", "En général 10 à 30 minutes pour un champ de poches"), ("Météo", "Souvent près des orages ou juste après")],
     body="""<h2>Ce que sont les mammatus</h2>
<p>Les mammatus (officiellement <b>mamma</b>, du latin « mamelle ») ne sont pas un genre de nuage à part entière. Ils constituent une <b>particularité supplémentaire</b> dans la classification de l’OMM : un motif qui apparaît sous un autre nuage. Les poches peuvent être lisses ou bosselées, mesurer de quelques centaines de mètres à plus d’un kilomètre, et couvrir une grande partie du ciel.</p>
<h2>Comment les reconnaître</h2>
<ul>
<li>Des renflements arrondis et affaissés qui pendent <b>vers le bas</b> depuis la base d’un nuage</li>
<li>Souvent sous l’<b>enclume</b> étalée d’un cumulonimbus, en avant ou à l’arrière du cœur de l’orage</li>
<li>Plus spectaculaires quand un soleil bas les éclaire de côté, en orange ou en rose</li>
</ul>
<h2>Comment se forment les mammatus</h2>
<p>La plupart des nuages se forment dans de l’air qui monte. Les mammatus, eux, se forment là où l’air nuageux <b>descend</b>. Sous une enclume d’orage, l’air chargé de cristaux de glace et de gouttelettes se refroidit à mesure que les particules s’évaporent et se subliment dans l’air plus sec situé en dessous. Cet air refroidi et lourd descend par poches, entraînant le nuage vers le bas et créant les renflements. Les scientifiques discutent encore du mélange exact des processus (refroidissement par évaporation, descente d’air plus lourd, ondes), mais l’air qui descend en se refroidissant en est le cœur.</p>
<h2>Que signifient les nuages mammatus ?</h2>
<p>Les mammatus ne sont pas des orages et ne produisent ni tornades, ni grêle, ni éclairs. Mais comme ils se forment le plus souvent sous les enclumes d’orages puissants, ils indiquent qu’<b>un gros orage est ou était tout proche</b>. Ils peuvent apparaître avant l’arrivée de l’orage, quand l’enclume s’étend en avant, ou après son passage. Si des mammatus apparaissent et que vous voyez aussi le ciel s’assombrir à l’ouest, entendez le tonnerre ou sentez des rafales, considérez qu’il s’agit d’un orage et mettez-vous à l’abri. Si l’orage s’est clairement éloigné, ce n’est qu’un spectacle magnifique.</p>
<p>Des mammatus peuvent aussi pendre sous un altostratus, un altocumulus, un stratocumulus ou un cirrus, et parfois sous un nuage de cendres volcaniques. Ils sont alors généralement moins marqués et sans lien avec un orage.</p>
<h2>Les mammatus sont-ils dangereux ?</h2>
<p>Les poches elles-mêmes sont inoffensives. Pour les avions, la zone qui les entoure peut être turbulente, l’une des raisons pour lesquelles les pilotes évitent les enclumes d’orage. Pour les personnes au sol, le risque vient de l’orage qui les a produits. Suivez les vigilances officielles.</p>
<h2>Les sosies</h2>
<ul>
<li>L’<b>asperitas</b> présente des ondulations chaotiques sur la base du nuage, pas des poches suspendues séparées.</li>
<li>Le <b>cumulus fractus ou les diablotins</b> sont des lambeaux déchiquetés qui dérivent sous un nuage, pas des renflements lisses qui y sont attachés.</li>
</ul>
<h2>Conseils photo</h2>
<p>Les plus belles photos de mammatus se prennent près du coucher du soleil, quand le soleil bas passe sous l’enclume et éclaire les poches de côté. Utilisez un grand-angle et incluez le paysage pour l’échelle. Prenez une photo dans Cloud Identifier pour savoir sous quel nuage pendent les mammatus, et demandez dans le chat ce que cela dit de l’orage.</p>""",
     faq=[("Que signifient les nuages mammatus ?", "Ils indiquent généralement qu’un orage puissant est ou était à proximité, car ils se forment le plus souvent sous les enclumes de cumulonimbus. Ils ne sont pas un orage en eux-mêmes."),
          ("Les mammatus annoncent-ils une tornade ?", "Non. Ils peuvent apparaître près d’orages violents qui produisent des tornades, mais ils n’en provoquent pas et n’en prédisent pas."),
          ("Combien de temps durent les mammatus ?", "Chaque poche change en quelques minutes ; un champ de mammatus dure en général 10 à 30 minutes.")],
     related=["cumulonimbus", "storm-clouds", "asperitas"]),

dict(key="lenticular", kind="k2", lang="fr", path="/fr/nuages-rares/nuage-lenticulaire/",
     title="Nuage lenticulaire : signification et formation",
     desc="Les nuages lenticulaires sont des nuages lisses en lentille ou en soucoupe, près des montagnes. Ce qu’ils signifient, comment les ondes de relief les forment.",
     h1="Les nuages lenticulaires",
     intro="Les nuages lenticulaires sont des nuages lisses en forme de lentille ou de soucoupe, presque immobiles, souvent près des montagnes. On les prend parfois pour des OVNI, et ils révèlent des ondes invisibles dans le vent.",
     facts=[("Nom officiel", "Espèce lenticularis (Altocumulus, Cirrocumulus, Stratocumulus)"), ("Altitude", "Surtout l’étage moyen ; aussi bas ou élevé"),
            ("Aspect", "Formes lisses en lentille, en amande ou en soucoupe, parfois empilées"),
            ("Se forment dans", "Les ondes de relief sous le vent des collines et des chaînes"), ("Météo", "Vents forts en altitude ; turbulences ; parfois humidité croissante")],
     body="""<h2>Ce que sont les nuages lenticulaires</h2>
<p>Dans la classification de l’OMM, lenticulaire désigne une <b>espèce</b>, appelée lenticularis. On la rencontre surtout sous la forme d’<b>altocumulus lenticularis</b> (la « soucoupe volante » classique de l’étage moyen), mais aussi de stratocumulus ou de cirrocumulus lenticularis. Leur nom vient du latin <i>lenticula</i>, la lentille, en raison de leur forme.</p>
<h2>Comment les reconnaître</h2>
<ul>
<li>Des <b>contours très lisses</b>, souvent aux bords nets</li>
<li>Des formes de lentille, d’amande, de cigare ou de soucoupe, parfois <b>empilées</b> comme des assiettes</li>
<li>Ils <b>restent sur place</b> pendant que le vent les traverse</li>
<li>Souvent en rangées sous le vent d’une chaîne de montagnes, ou coiffant un sommet</li>
<li>Des irisations sur les bords sont fréquentes</li>
</ul>
<h2>Comment se forment les nuages lenticulaires</h2>
<p>Quand un vent fort et régulier souffle sur une montagne ou une colline, l’air est poussé vers le haut puis redescend de l’autre côté, créant une série d’ondes sous le vent, comme les rides derrière un rocher dans un torrent. On parle d’<b>ondes de relief</b> ou d’ondes sous le vent. Là où l’air humide monte dans la crête d’une onde, il se refroidit et se condense en nuage ; là où il redescend, le nuage s’évapore. L’air continue d’avancer, mais le motif des ondes reste fixé au relief : le nuage semble donc immobile. Plusieurs couches humides à différentes altitudes donnent une pile de lentilles.</p>
<p>Un nuage posé directement sur un sommet s’appelle un <b>nuage chapeau</b> (ou nuage de chapeau) ; les nuages du train d’ondes sous le vent sont des nuages d’onde. Sous des ondes puissantes, un nuage de <b>rotor</b> turbulent peut se former plus bas.</p>
<h2>Que signifient les nuages lenticulaires ?</h2>
<p>Les nuages lenticulaires indiquent que des <b>vents forts</b> soufflent sur les reliefs à leur altitude, et que l’air est stable avec une couche humide. Pour les personnes au fond de la vallée, ils sont généralement sans danger, mais ils peuvent signifier :</p>
<ul>
<li>Des <b>turbulences</b> pour les avions, surtout sous les ondes, dans la zone de rotor. Les vélivoles utilisent ces mêmes ondes pour prendre de l’altitude.</li>
<li>Un <b>vent fort</b> sur les sommets et les crêtes, à prendre en compte par les randonneurs et les alpinistes.</li>
<li>Dans certaines régions de montagne, une humidité croissante avant une perturbation. Des lenticulaires qui s’épaississent et s’abaissent peuvent annoncer une dégradation, mais cela varie selon les régions.</li>
</ul>
<h2>Où les observer</h2>
<p>Les nuages lenticulaires sont fréquents près des grands massifs et des chaînes de montagnes : les Rocheuses et la Sierra Nevada, les Andes, les Alpes, les Alpes du Sud en Nouvelle-Zélande, des volcans comme le mont Fuji et le mont Rainier, et aussi sous le vent de collines plus modestes quand le vent est fort. Ils peuvent apparaître à tout moment de l’année.</p>
<h2>Les sosies</h2>
<ul>
<li>L’<b>altocumulus ordinaire</b> est fait de nombreux petits éléments et dérive avec le vent.</li>
<li>Le <b>pileus</b> est un chapeau lisse au sommet d’un cumulus en croissance, sans lien avec une montagne.</li>
<li>Les <b>traînées de condensation</b> sont de longues lignes droites.</li>
</ul>
<h2>Conseils photo</h2>
<p>La lumière rasante du lever et du coucher du soleil fait ressortir les surfaces lisses et les couleurs. Incluez la montagne pour montrer que le nuage est lié au relief. Un time-lapse montre le nuage immobile pendant que les autres filent. Cloud Identifier peut confirmer un nuage lenticulaire et vous dire à quel genre il appartient.</p>""",
     faq=[("Que signifient les nuages lenticulaires ?", "Ils montrent des vents forts soufflant sur des collines ou des montagnes dans une couche stable et humide. Ils signalent souvent des turbulences en altitude et un vent fort sur les hauteurs."),
          ("Pourquoi les nuages lenticulaires ne bougent-ils pas ?", "L’air les traverse, mais l’onde de relief qui les crée est fixée au terrain : le nuage se forme sans cesse côté vent et s’évapore côté sous le vent."),
          ("Les nuages lenticulaires sont-ils dangereux ?", "Pas au sol, mais ils signalent des turbulences pour les avions et des vents forts pour les alpinistes et randonneurs sur les crêtes et les sommets.")],
     related=["altocumulus", "pileus", "kelvin-helmholtz"]),

dict(key="shelf-cloud", kind="k2", lang="fr", path="/fr/nuages-rares/nuage-arcus/",
     title="Nuage arcus : ce qu’il signifie et que faire quand il arrive",
     desc="L’arcus (nuage en plateau) est un nuage bas en forme de coin à l’avant d’un orage. Ce qu’il signifie, sa différence avec le nuage-mur, et les bons réflexes.",
     h1="Le nuage arcus",
     intro="Un nuage arcus en plateau est un nuage long, bas et en forme de coin le long du bord avant d’un orage ou d’une ligne de grains. Il marque le front de rafales : vents violents et fortes pluies suivent généralement en quelques minutes.",
     facts=[("Nom officiel", "Arcus (une particularité supplémentaire)"), ("Présent sur", "Cumulonimbus, parfois gros cumulus"),
            ("Altitude", "Basse, attaché à la base de l’orage"), ("Aspect", "Bande sombre et étagée en coin ou en plateau"),
            ("Météo", "Rafales soudaines, chute de température, fortes pluies, éclairs")],
     body="""<h2>Ce qu’est un nuage arcus</h2>
<p>Dans la classification de l’OMM, le nuage en plateau (en anglais <i>shelf cloud</i>) est une forme d’<b>arcus</b>, une particularité supplémentaire du cumulonimbus (et parfois du cumulus). Il se forme le long du <b>front de rafales</b>, la limite où l’air froid qui s’échappe d’un orage s’engouffre sous l’air chaud et humide situé devant. L’air chaud est soulevé et se condense en un long plateau bas qui semble foncer vers vous.</p>
<h2>Comment le reconnaître</h2>
<ol class="checks">
<li><b>Position :</b> sur le bord avant de l’orage, en avant des fortes pluies.</li>
<li><b>Forme :</b> un coin ou un plateau, lisse ou étagé sur le dessus, souvent déchiqueté et turbulent en dessous.</li>
<li><b>Longueur :</b> il peut barrer tout l’horizon le long d’une ligne de grains.</li>
<li><b>Couleur :</b> du gris foncé au bleu-noir, parfois avec une face supérieure plus claire et étagée.</li>
</ol>
<h2>Ce qu’il signifie</h2>
<p>Un arcus signifie que l’air froid sortant d’un orage va vous atteindre. À son passage, attendez-vous à <b>une rafale soudaine</b>, parfois assez forte pour causer des dégâts, à une <b>chute de température</b> sensible, puis à de <b>fortes pluies</b>, souvent avec des éclairs et parfois de la grêle. Des vigilances orages sont souvent émises pour les lignes de grains accompagnées d’arcus spectaculaires, car leurs vents peuvent être destructeurs.</p>
<h2>Sécurité</h2>
<p>Si vous voyez un arcus approcher, <b>rentrez immédiatement</b> dans un bâtiment ou dans un véhicule à toit rigide. Rangez les objets qui pourraient s’envoler et éloignez-vous des arbres et de l’eau. N’attendez pas que la pluie commence : les rafales les plus fortes arrivent souvent pile avec le front de rafales, et la foudre peut frapper avant la pluie. Suivez votre service météorologique national et les vigilances officielles.</p>
<h2>Arcus ou nuage-mur</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Arcus en plateau</th><th>Nuage-mur</th></tr>
<tr><td>Position</td><td>Bord avant de l’orage</td><td>Sous le courant ascendant principal, généralement vers l’arrière de la zone de pluie</td></tr>
<tr><td>Mouvement de l’air</td><td>Sortant : l’air s’échappe de l’orage</td><td>Entrant : l’air est aspiré dans l’orage</td></tr>
<tr><td>Forme</td><td>Long, en coin, incliné</td><td>Bloc isolé et abaissé sous la base</td></tr>
<tr><td>Rotation</td><td>En général pas de rotation durable</td><td>Peut tourner ; peut précéder une tornade</td></tr>
</table></div>
<p>Un nuage-mur en rotation est le signe d’une supercellule pouvant produire une tornade ; un arcus ne l’est généralement pas, mais les deux appartiennent à des orages dangereux.</p>
<h2>Quand et où l’observer</h2>
<p>Les arcus sont le plus fréquents lors des orages et des lignes de grains de la saison chaude, souvent le long des fronts froids, mais ils peuvent se former partout où un orage produit un fort courant sortant. Les paysages plats et les côtes offrent les vues les plus dégagées.</p>
<h2>Autres sosies</h2>
<ul>
<li>Le <b>nuage en rouleau</b> (volutus) est un tube de nuage séparé, détaché de la base de l’orage, qui semble rouler horizontalement.</li>
<li>Un <b>stratocumulus bas</b> peut paraître sombre, mais il n’est pas attaché à un orage et ne s’accompagne pas de tonnerre.</li>
</ul>
<h2>Conseils photo</h2>
<p>L’arcus est l’un des phénomènes orageux les plus photographiés, mais il avance vite. Photographiez depuis un abri ou une position sûre avec une issue de repli, utilisez un grand-angle et partez avant l’arrivée du front de rafales. Ensuite, une photo dans Cloud Identifier vous aide à confirmer ce que vous avez vu et à en apprendre plus dans le chat.</p>""",
     faq=[("Que signifie un nuage arcus ?", "Il signifie que le front de rafales d’un orage approche : vents violents soudains, chute de température et fortes pluies suivent généralement en quelques minutes."),
          ("Un arcus est-il une tornade ?", "Non. L’arcus marque l’air sortant de l’orage, pas une rotation. Il peut tout de même s’accompagner de vents rectilignes destructeurs : mettez-vous à l’abri."),
          ("Quelle différence entre un arcus et un nuage-mur ?", "L’arcus est un long coin sur le bord avant d’un orage ; le nuage-mur est un bloc abaissé, parfois en rotation, sous le courant ascendant de l’orage.")],
     related=["cumulonimbus", "storm-clouds", "mammatus"]),

dict(key="contrails", kind="k2", lang="fr", path="/fr/nuages-rares/trainees-de-condensation/",
     title="Traînées de condensation : pourquoi les avions laissent une trace",
     desc="Les traînées de condensation sont des nuages formés par les avions dans l’air froid et humide. Pourquoi certaines disparaissent et ce qu’elles annoncent.",
     h1="Les traînées de condensation",
     intro="Les traînées de condensation, ou traînées d’avion, sont des nuages linéaires qui se forment derrière les avions. Qu’elles disparaissent en quelques secondes ou s’étalent dans le ciel renseigne sur l’humidité de l’air en altitude.",
     facts=[("Nom officiel", "Cirrus homogenitus (nuage d’origine aéronautique)"), ("Altitude", "Niveau de croisière, en général vers 8–12 km (26 000–40 000 ft)"),
            ("Composition", "Cristaux de glace"), ("Aspect", "Lignes blanches droites, parfois étalées en voiles"),
            ("Météo", "Des traînées persistantes qui s’étalent signalent un air humide en altitude")],
     body="""<h2>Ce que sont les traînées de condensation</h2>
<p>Les moteurs d’avion brûlent du carburant et rejettent des gaz chauds et humides contenant de la vapeur d’eau et de minuscules particules. À l’altitude de croisière, l’air est extrêmement froid, souvent en dessous de −40 °C environ : la vapeur d’eau se condense et gèle très vite sur les particules, formant une traînée de cristaux de glace. L’édition 2017 de l’Atlas international des nuages de l’OMM les classe parmi les nuages <b>homogenitus</b>, créés par l’activité humaine ; une traînée persistante est un cirrus homogenitus.</p>
<h2>Pourquoi certaines disparaissent et d’autres restent</h2>
<ul>
<li>Les <b>traînées éphémères</b> disparaissent en quelques secondes ou une minute. L’air autour est sec, si bien que les cristaux de glace se subliment rapidement.</li>
<li>Les <b>traînées persistantes</b> durent de longues minutes, voire des heures. L’air est proche de la saturation par rapport à la glace : les cristaux survivent.</li>
<li>Les <b>traînées qui s’étalent</b> s’élargissent en voiles semblables à des cirrus. L’air en altitude est assez humide pour que la glace grossisse, et le cisaillement du vent les étire. Quand elles deviennent des cirrus qui ne ressemblent plus à une traînée, l’Atlas les appelle cirrus homomutatus.</li>
</ul>
<h2>Ce que les traînées disent de la météo</h2>
<p>Les traînées de condensation donnent un aperçu utile de l’humidité en altitude. Si les avions laissent des traînées durables qui s’étalent, la haute atmosphère est humide, ce qui peut arriver à l’approche d’une perturbation. Si elles disparaissent vite, l’air en altitude est sec, ce qui va souvent de pair avec un temps stable. Ce n’est qu’un indice : le moment et l’arrivée éventuelle de la pluie dépendent de bien plus qu’une seule observation.</p>
<h2>Comment reconnaître une traînée de condensation</h2>
<ol class="checks">
<li><b>Des lignes droites,</b> qui se croisent souvent en quadrillage près des couloirs aériens fréquentés.</li>
<li><b>Un avion</b> à l’extrémité avant, ou une traînée qui commence de nulle part et s’arrête net.</li>
<li><b>Un espace</b> juste derrière les moteurs, où les gaz ne sont pas encore assez refroidis pour se condenser.</li>
<li><b>Aux stades ultérieurs,</b> de petits grumeaux ou « boucles » peuvent apparaître le long de la traînée quand elle se disloque.</li>
</ol>
<h2>Traînées de dissipation et autres effets</h2>
<p>Parfois, un avion qui traverse une fine couche nuageuse laisse au contraire un <b>chenal dégagé</b>, appelé traînée de dissipation. Un avion qui monte ou descend à travers un nuage surfondu peut aussi y percer un trou, ce qui peut créer un « trou de virga » (ou nuage à trou, cavum).</p>
<h2>Traînées et climat</h2>
<p>Les traînées persistantes et les cirrus qui en dérivent retiennent une partie de la chaleur émise par la Terre, surtout la nuit, et les chercheurs les étudient dans le cadre de l’impact climatique de l’aviation. Certaines compagnies et certains projets de contrôle aérien testent des routes qui évitent les couches humides où se forment les traînées persistantes.</p>
<h2>Les sosies</h2>
<ul>
<li>Le <b>cirrus naturel</b> forme des traînées et des crochets, pas des lignes parfaitement droites, et ne suit pas les couloirs aériens.</li>
<li>Le <b>cirrostratus</b> est un voile uniforme ; de vieilles traînées étalées peuvent s’y fondre.</li>
</ul>
<h2>Conseils photo</h2>
<p>Éclairées par le soleil couchant, les traînées virent à l’or et au rose alors que le sol est déjà dans l’ombre. Un téléobjectif peut saisir l’avion lui-même. Vous ne savez pas si une traînée est d’origine aéronautique ou un cirrus naturel ? Demandez à Cloud Identifier avec une photo.</p>""",
     faq=[("Pourquoi certains avions laissent-ils des traînées et d’autres non ?", "Tout dépend de l’air que l’avion traverse. Dans un air très froid et humide, les gaz forment des nuages de glace durables ; dans un air sec, la traînée s’évapore en quelques secondes."),
          ("Les traînées de condensation annoncent-elles la pluie ?", "Des traînées durables qui s’étalent montrent que l’air en altitude est humide, ce qui peut arriver avant un front. C’est un indice faible, pas une prévision."),
          ("Les traînées de condensation sont-elles des nuages ?", "Oui. Ce sont des nuages de glace formés par les avions. L’OMM les classe parmi les homogenitus, les nuages dus à l’activité humaine.")],
     related=["cirrus", "cirrostratus", "clouds-and-weather-forecast"]),

dict(key="fog", kind="k2", lang="fr", path="/fr/nuages-rares/brouillard/",
     title="Brouillard : types, formation et quand il se lève",
     desc="Le brouillard est un nuage au ras du sol. Brouillard de rayonnement, d’advection, de pente ou d’évaporation : leur formation, quand ils se lèvent, la conduite.",
     h1="Le brouillard",
     intro="Le brouillard est un nuage qui touche le sol : de minuscules gouttelettes d’eau en suspension qui réduisent la visibilité à moins de 1 km. Il se forme quand l’air près de la surface se refroidit jusqu’à son point de rosée ou reçoit assez d’humidité.",
     facts=[("Définition officielle", "Visibilité inférieure à 1 km due à des gouttelettes en suspension"), ("Type de nuage", "Stratus au niveau du sol"),
            ("Brume", "Même phénomène, mais visibilité de 1 km ou plus"), ("Moments fréquents", "Nuits claires et calmes, petits matins ; mers froides"),
            ("Météo", "Calme et humide ; se lève souvent en fin de matinée")],
     body="""<h2>Ce qu’est le brouillard</h2>
<p>Le brouillard est fait des mêmes minuscules gouttelettes qu’un stratus. La seule différence est que sa base touche le sol. Les météorologues parlent de <b>brouillard</b> quand la visibilité est inférieure à 1 km, et de <b>brume</b> quand l’air est voilé de gouttelettes mais que la visibilité atteint 1 km ou plus. Le brouillard se forme quand l’air se refroidit jusqu’à son point de rosée, ou quand il reçoit de l’humidité jusqu’à saturation.</p>
<h2>Les types de brouillard</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>Formation</th><th>Lieu et moment typiques</th></tr>
<tr><td>Brouillard de rayonnement</td><td>Le sol perd sa chaleur par nuit claire et calme et refroidit l’air au-dessus</td><td>Vallées et terrains bas, matins d’automne et d’hiver</td></tr>
<tr><td>Brouillard d’advection</td><td>De l’air chaud et humide circule au-dessus d’une surface froide</td><td>Côtes à courants froids, mers froides, sols enneigés</td></tr>
<tr><td>Brouillard de pente</td><td>De l’air humide est poussé le long d’une pente et se refroidit en montant</td><td>Piémonts et versants montagneux</td></tr>
<tr><td>Brouillard d’évaporation</td><td>De l’air froid passe au-dessus d’une eau bien plus chaude</td><td>Lacs et rivières par matins froids, « fumée de mer »</td></tr>
<tr><td>Brouillard frontal</td><td>La pluie tombe dans de l’air froid et le sature</td><td>En avant des fronts chauds</td></tr>
<tr><td>Brouillard givrant</td><td>Des gouttelettes sous 0 °C gèlent au contact</td><td>Hiver ; dépose du givre sur les arbres et les surfaces</td></tr>
</table></div>
<h2>Quand le brouillard se lève-t-il ?</h2>
<p>Le brouillard de rayonnement <b>se dissipe généralement dans la matinée</b> quand le soleil réchauffe le sol : il s’amincit par les bords, se soulève en une couche de stratus bas, puis se fragmente en stratocumulus ou en cumulus. En hiver, avec un soleil faible et une forte inversion, le brouillard peut persister toute la journée. Le brouillard d’advection dépend du vent et de la température de la mer : le brouillard côtier peut rester des jours ou aller et venir au gré de la brise de mer.</p>
<h2>Ce que le brouillard dit de la météo</h2>
<p>Le brouillard de rayonnement se forme sous un ciel clair et par vent faible, ce qui signifie généralement un anticyclone ; une fois dissipé, la journée est souvent belle. Le dicton « brouillard en été, beau temps assuré » va dans ce sens. Un brouillard accompagné de pluie ou de bruine est en revanche plus probablement lié à un front. Ce sont des indices, pas des prévisions.</p>
<h2>Sécurité</h2>
<p>Le brouillard est un vrai danger sur la route, en mer et dans les airs. Au volant dans le brouillard, ralentissez, utilisez les feux de croisement et les feux de brouillard là où c’est autorisé, augmentez la distance de sécurité et évitez les freinages brusques. Le brouillard givrant peut rendre les routes glissantes. Consultez les vigilances brouillard officielles et les informations routières.</p>
<h2>Les sosies</h2>
<ul>
<li>La <b>brume sèche</b> est due à des particules sèches comme la poussière ou la pollution ; l’air n’est pas humide et le ciel paraît brunâtre ou bleuté.</li>
<li>Le <b>stratus bas</b> est le même nuage, avec sa base au-dessus du sol.</li>
<li>La <b>fumée</b> a une odeur et souvent une teinte jaunâtre ou brune.</li>
</ul>
<h2>Conseils photo</h2>
<p>Le brouillard offre certaines des photos les plus atmosphériques. Sortez tôt, au-dessus d’une vallée pour saisir une « mer de brouillard », ou en plein dedans pour capter les rayons de soleil entre les arbres. Exposez un peu plus clair que ce que suggère l’appareil pour garder le brouillard blanc. Une photo dans Cloud Identifier distingue le brouillard d’un stratus bas et explique comment il s’est formé.</p>""",
     faq=[("Quelle différence entre brouillard et brume ?", "Dans les deux cas, ce sont des gouttelettes d’eau en suspension. On parle de brouillard quand la visibilité est inférieure à 1 km, et de brume quand elle atteint 1 km ou plus."),
          ("Le brouillard est-il un nuage ?", "Oui. Le brouillard est un nuage de type stratus dont la base repose sur le sol."),
          ("Pourquoi le brouillard se forme-t-il la nuit ?", "Par nuit claire et calme, le sol perd sa chaleur et refroidit l’air juste au-dessus. Quand l’air atteint son point de rosée, des gouttelettes se condensent et le brouillard se forme."),
          ("Quand le brouillard du matin se lève-t-il ?", "En général en fin de matinée, quand le soleil réchauffe le sol. En hiver, sous une forte inversion, il peut durer toute la journée.")],
     related=["stratus", "stratocumulus", "clouds-and-weather-forecast"]),
]

PAGES += [
dict(key="noctilucent", kind="k2", lang="fr", path="/fr/nuages-rares/nuages-noctulescents/",
     title="Nuages noctulescents : quand et où les observer",
     desc="Les nuages noctulescents, les plus hauts de la Terre, brillent en bleu les nuits d’été. Ce qu’ils sont, quand et où les voir, comment les photographier.",
     h1="Les nuages noctulescents",
     intro="Les nuages noctulescents, ou nuages lumineux nocturnes, sont les nuages les plus hauts de l’atmosphère terrestre, vers 80 km d’altitude. Ils brillent d’un bleu argenté dans le ciel crépusculaire des nuits d’été, longtemps après le coucher du soleil.",
     facts=[("Aussi appelés", "Nuages mésosphériques polaires"), ("Altitude", "Environ 76–85 km, dans la mésosphère"),
            ("Composition", "Minuscules cristaux de glace"), ("Aspect", "Voiles, bandes et ondulations bleu électrique ou argentés au crépuscule"),
            ("Saison", "Environ fin mai à début août (nord) ; fin novembre à février (sud)"), ("Latitude", "Surtout vers 50–70°")],
     body="""<h2>Ce que sont les nuages noctulescents</h2>
<p>Tous les nuages des dix genres principaux se forment dans la troposphère, la couche la plus basse de l’atmosphère, sous 12 à 18 km environ. Les nuages noctulescents sont différents : ils se forment dans la <b>mésosphère</b>, vers 80 km au-dessus du sol, aux portes de l’espace. Ils sont faits de cristaux de glace extrêmement petits qui se forment sur des poussières, peut-être en partie des débris de météores, dans la partie la plus froide de l’atmosphère, où la température estivale peut descendre sous −130 °C environ. Vus de l’espace, on les appelle nuages mésosphériques polaires.</p>
<h2>Pourquoi ils brillent la nuit</h2>
<p>Les nuages noctulescents sont trop ténus pour être vus en plein jour. Après le coucher du soleil, quand celui-ci se trouve à environ 6 à 16 degrés sous l’horizon, la basse atmosphère est dans l’ombre, mais ces nuages très élevés sont encore éclairés. Ils brillent alors sur le fond plus sombre du crépuscule. C’est pourquoi on les voit dans la partie nord du ciel (hémisphère nord) ou sud (hémisphère sud), dans les heures qui suivent le coucher du soleil ou précèdent son lever.</p>
<h2>Comment les reconnaître</h2>
<ol class="checks">
<li><b>Moment :</b> crépuscule profond, souvent 1 à 2 heures après le coucher ou avant le lever du soleil.</li>
<li><b>Direction :</b> bas sur l’horizon côté pôle, là où le soleil se trouve sous l’horizon.</li>
<li><b>Couleur :</b> bleu électrique, argent ou blanc, parfois bordés d’or près de l’horizon.</li>
<li><b>Structure :</b> fines bandes, motifs en arête de poisson, rides et tourbillons.</li>
<li><b>Éclairage :</b> ils restent lumineux alors que les nuages plus bas apparaissent en silhouette sombre.</li>
</ol>
<h2>Quand et où les observer</h2>
<p>Dans l’hémisphère nord, la saison va de fin mai à début août environ, avec un pic autour du solstice d’été. Dans l’hémisphère sud, elle va de fin novembre à février environ. Les meilleures latitudes se situent vers 50° à 70° : une grande partie du Canada, le nord des États-Unis, le Royaume-Uni, la Scandinavie, le nord de l’Europe et la Russie, ainsi que l’extrême sud de l’Amérique du Sud. Certaines années, des apparitions ont été signalées à des latitudes plus basses. Plus près des pôles, le ciel d’été est trop clair pour qu’ils ressortent.</p>
<h2>Influencent-ils la météo ?</h2>
<p>Non. Les nuages noctulescents se trouvent bien au-dessus de la météo et ne disent rien de la pluie ou des orages. Les scientifiques les étudient parce qu’ils sont sensibles à la température et à la vapeur d’eau de la haute atmosphère. Les observations suggèrent qu’ils sont devenus plus fréquents et plus lumineux depuis leur première description en 1885, ce qui pourrait être lié à des changements dans la haute atmosphère, un domaine de recherche actif.</p>
<h2>Les sosies</h2>
<ul>
<li>Les <b>cirrus au coucher du soleil</b> ne sont éclairés que peu après le coucher et deviennent vite gris ; les nuages noctulescents brillent bien plus tard et sont bleutés.</li>
<li>Les <b>aurores polaires</b> sont produites par le gaz lui-même, généralement vertes ou rouges, et se déplacent en rideaux ; les nuages noctulescents renvoient la lumière du soleil avec une texture fine et fixe.</li>
<li>Les <b>panaches de fusées</b> peuvent aussi briller au crépuscule, mais ils sont généralement éphémères et souvent en spirale.</li>
</ul>
<h2>Conseils photo</h2>
<p>Utilisez un trépied et des poses de quelques secondes ; le mode nuit d’un téléphone fonctionne souvent bien. Faites la mise au point à l’infini, incluez un premier plan en silhouette et visez l’horizon côté pôle. Si vous photographiez des nuages et ne savez pas ce que c’est, Cloud Identifier peut vous aider à distinguer des cirrus crépusculaires d’autres nuages et répondre à vos questions dans le chat.</p>""",
     faq=[("Quand peut-on voir des nuages noctulescents ?", "Dans l’hémisphère nord de fin mai à début août environ, et dans l’hémisphère sud de fin novembre à février environ, au crépuscule profond après le coucher ou avant le lever du soleil."),
          ("À quelle altitude se trouvent les nuages noctulescents ?", "Vers 76 à 85 km, dans la mésosphère, bien plus haut que n’importe quel nuage ordinaire."),
          ("Pourquoi les nuages noctulescents sont-ils bleus ?", "Ils sont éclairés par une lumière solaire qui a traversé la haute atmosphère, où l’ozone absorbe une partie du rouge, et les minuscules cristaux de glace diffusent efficacement la lumière.")],
     related=["cirrus", "cloud-photography-tips", "cloud-altitude-levels"]),

dict(key="kelvin-helmholtz", kind="k2", lang="fr", path="/fr/nuages-rares/kelvin-helmholtz/",
     title="Nuages de Kelvin-Helmholtz : des vagues déferlantes dans le ciel",
     desc="Les nuages de Kelvin-Helmholtz ressemblent à des vagues déferlant dans le ciel. Comment le cisaillement du vent les crée, leur rareté, leur sens.",
     h1="Les nuages de Kelvin-Helmholtz",
     intro="Les nuages de Kelvin-Helmholtz ressemblent à une rangée de vagues qui déferlent en s’enroulant au sommet d’une couche nuageuse. Éphémères, ils révèlent un fort cisaillement du vent entre deux couches d’air.",
     facts=[("Nom officiel", "Fluctus (une particularité supplémentaire)"), ("Présents sur", "Cirrus, altocumulus, stratocumulus, stratus, parfois cumulus"),
            ("Aspect", "Vagues ou crêtes régulièrement espacées qui s’enroulent le long d’un bord de nuage"),
            ("Durée", "En général quelques minutes seulement"), ("Météo", "Fort cisaillement du vent ; turbulences possibles en altitude")],
     body="""<h2>Ce que sont les nuages de Kelvin-Helmholtz</h2>
<p>L’OMM appelle ce motif <b>fluctus</b>, une particularité supplémentaire ajoutée dans l’Atlas international des nuages de 2017. Il doit son nom à Lord Kelvin et Hermann von Helmholtz, qui ont étudié la physique de l’instabilité qui le produit. Il peut apparaître sur plusieurs genres de nuages, le plus souvent cirrus, altocumulus et stratocumulus.</p>
<h2>Comment ils se forment</h2>
<p>Quand deux couches d’air superposées se déplacent à des vitesses ou dans des directions différentes, leur limite peut devenir instable. La couche supérieure, plus rapide, entraîne le sommet de la couche inférieure, qui s’enroule en une série de vagues. C’est le même processus qui crée les rides du vent sur l’eau et fait déferler les vagues. Si la couche inférieure est assez humide pour contenir un nuage, les vagues deviennent visibles sous forme de rouleaux de Kelvin-Helmholtz. L’instabilité exige un <b>fort cisaillement vertical du vent</b> et une couche pas trop stable.</p>
<h2>Comment les reconnaître</h2>
<ul>
<li>Une rangée de <b>crêtes régulièrement espacées</b>, qui s’enroulent toutes dans le même sens</li>
<li>On dirait des vagues déferlantes vues de profil, ou une rangée de crochets</li>
<li>Généralement au sommet ou sur le bord d’une couche nuageuse</li>
<li>Elles changent et s’effacent en quelques minutes : il faut être rapide</li>
</ul>
<h2>Que signifient-ils ?</h2>
<p>Les nuages de Kelvin-Helmholtz indiquent un <b>fort cisaillement du vent</b> à ce niveau. Pour les avions, cela peut signifier des turbulences, et le même processus se produit en air clair, où il provoque une turbulence en ciel clair invisible pour les pilotes. Au sol, les nuages eux-mêmes sont inoffensifs et ne constituent pas un signe de prévision fiable. Ils apparaissent souvent par jour de vent, parfois près des fronts ou en relief montagneux.</p>
<h2>Sont-ils rares ?</h2>
<p>L’instabilité est fréquente dans l’atmosphère, mais elle n’est visible que si la bonne couche nuageuse se trouve exactement au bon niveau, et les vagues ne durent que quelques minutes. C’est pourquoi des vagues de Kelvin-Helmholtz bien nettes sont considérées comme peu courantes et sont très prisées des observateurs du ciel. Des versions moins parfaites, quelques rides le long d’un bord de nuage, se voient plus souvent quand on les cherche.</p>
<h2>Où les observer</h2>
<p>Regardez par jour de vent quand une couche nuageuse se trouve près du niveau où le vent change, par exemple près des fronts, au-dessus des montagnes ou au sommet d’une couche de brume. Ils peuvent apparaître en toute saison et partout dans le monde.</p>
<h2>Les sosies</h2>
<ul>
<li>Les nuages <b>undulatus</b> montrent des ondulations ou des rides parallèles, mais elles ne s’enroulent pas.</li>
<li>Les <b>nuages lenticulaires</b> sont des lentilles lisses qui restent sur place.</li>
<li>L’<b>asperitas</b> est une face inférieure chaotique et ondulée d’une couche nuageuse.</li>
</ul>
<h2>Conseils photo</h2>
<p>Gardez votre appareil à portée de main par jour de vent avec des nuages en couches, et déclenchez en rafale ou filmez une courte vidéo dès que des crêtes se forment. L’éclairage latéral d’un soleil bas donne du relief aux vagues. Une photo dans Cloud Identifier vous dit à quel nuage appartiennent les vagues ; vous pouvez demander dans le chat ce que signifie fluctus.</p>""",
     faq=[("Qu’est-ce qui cause les nuages de Kelvin-Helmholtz ?", "Un fort cisaillement du vent : une couche d’air plus rapide qui glisse sur une couche plus lente enroule le sommet de la couche nuageuse inférieure en vagues."),
          ("Les nuages de Kelvin-Helmholtz sont-ils dangereux ?", "Pas au sol. Ils signalent un cisaillement du vent et de possibles turbulences pour les avions."),
          ("Combien de temps durent les vagues de Kelvin-Helmholtz ?", "En général quelques minutes seulement, avant de se disloquer ou de s’aplanir.")],
     related=["lenticular", "asperitas", "altocumulus"]),

dict(key="virga", kind="k2", lang="fr", path="/fr/nuages-rares/virga/",
     title="Virga : la pluie qui n’atteint jamais le sol",
     desc="La virga : pluie ou neige qui tombe d’un nuage et s’évapore avant le sol. À quoi elle ressemble, pourquoi elle se forme, ce qu’elle signifie, ses risques.",
     h1="La virga",
     intro="La virga, ce sont des traînées de pluie ou de neige suspendues sous un nuage, qui s’évaporent avant d’atteindre le sol. On dirait des tentacules de méduse gris ou blancs qui pendent de la base du nuage.",
     facts=[("Nom officiel", "Virga (une particularité supplémentaire)"), ("Présente sous", "Altocumulus, altostratus, cirrocumulus, stratocumulus, cumulus, cumulonimbus, nimbostratus"),
            ("Aspect", "Traînées ou rideaux pendant sous la base, qui s’estompent avant le sol"),
            ("Fréquente", "Climats secs, après-midi chauds, en avant des fronts"), ("Météo", "Air sec sous le nuage ; rafales possibles")],
     body="""<h2>Ce qu’est la virga</h2>
<p>La virga (du latin « baguette » ou « traînée ») est une <b>particularité supplémentaire</b> dans la classification de l’OMM : des traînées de précipitations pendant sous la base d’un nuage, qui n’atteignent pas la surface. Les précipitations sont bien réelles, mais l’air sous le nuage est si sec que les gouttes ou les flocons s’évaporent ou se subliment en chemin. Quand les précipitations atteignent le sol, on parle alors de praecipitatio.</p>
<h2>Comment la reconnaître</h2>
<ol class="checks">
<li><b>Des traînées</b> qui pendent verticalement ou en biais sous la base d’un nuage.</li>
<li><b>Des extrémités qui s’effacent :</b> les traînées s’amincissent et disparaissent avant le sol.</li>
<li><b>Une forme courbe :</b> elles s’incurvent souvent, car le vent change avec l’altitude et les particules ne tombent pas toutes à la même vitesse.</li>
<li><b>Texture :</b> la virga de pluie paraît grise et lisse ; la virga de neige est souvent plus blanche et plus fibreuse.</li>
</ol>
<p>Les traînées qui pendent sous les cirrus ou les cirrocumulus sont de la virga de glace tombant de nuages élevés. Un « trou de virga » (cavum) est une trouée dans une couche nuageuse surfondue où la glace s’est formée puis est tombée, souvent déclenchée par un avion.</p>
<h2>Pourquoi la virga se produit</h2>
<p>La virga est fréquente là où l’air entre la base du nuage et le sol est chaud et sec : dans les déserts et les régions semi-arides, les après-midi d’été chauds avec des bases nuageuses élevées, et en avant des fronts chauds, quand les premières précipitations tombent dans un air qui n’a pas encore été humidifié. En s’évaporant, la pluie humidifie l’air en dessous : la virga est donc souvent la première étape d’une pluie qui finit par atteindre le sol.</p>
<h2>Ce que signifie la virga</h2>
<p>La virga signifie que l’air sous le nuage est sec. Elle peut aussi annoncer :</p>
<ul>
<li><b>Des rafales :</b> l’évaporation refroidit l’air, qui peut alors descendre rapidement. Sous la virga des nuages convectifs, cela peut créer de forts courants descendants et des rafales soudaines, appelés microrafales sèches, un danger bien connu en aviation.</li>
<li><b>De la pluie bientôt :</b> si la virga descend au fil du temps, la pluie peut commencer à atteindre le sol à mesure que l’air s’humidifie.</li>
<li><b>Un risque d’incendie :</b> dans les régions sèches, des orages avec virga peuvent produire foudre et rafales avec peu de pluie, ce qui peut déclencher et propager des feux de forêt.</li>
</ul>
<p>Si vous voyez de la virga sous des nuages bourgeonnants, surveillez les changements brusques de vent et suivez les vigilances officielles.</p>
<h2>Quand et où l’observer</h2>
<p>La virga s’observe partout dans le monde, mais elle est la plus fréquente dans les déserts, sur les hauts plateaux et à l’intérieur des terres sèches, ainsi que les après-midi d’été chauds aux bases nuageuses élevées. Sous les climats plus frais, elle tombe souvent d’altocumulus et d’altostratus en avant d’un front.</p>
<h2>Les sosies</h2>
<ul>
<li>Les <b>rideaux de pluie</b> (praecipitatio) atteignent le sol ; on les voit souvent assombrir le paysage.</li>
<li>Les <b>mammatus</b> sont des poches arrondies, pas des traînées.</li>
<li>Les <b>nuages en entonnoir</b> sont des cônes effilés en rotation, pas des rideaux souples. En cas de doute, mettez-vous à l’abri.</li>
</ul>
<h2>Conseils photo</h2>
<p>La virga est la plus visible éclairée de côté ou à contre-jour, surtout au coucher du soleil, quand les traînées s’embrasent d’orange. Un téléobjectif isole les traînées sur le ciel. Cloud Identifier peut vous dire de quel nuage tombe la virga.</p>""",
     faq=[("Qu’est-ce que la virga ?", "De la pluie ou de la neige qui tombe d’un nuage mais s’évapore avant d’atteindre le sol, visible sous forme de traînées sous le nuage."),
          ("La virga annonce-t-elle la pluie ?", "Pas forcément. Elle montre un air sec sous le nuage. Si les traînées descendent au fil du temps, la pluie peut commencer à atteindre le sol."),
          ("La virga est-elle dangereuse ?", "Elle peut l’être. La pluie qui s’évapore refroidit l’air et peut créer de forts courants descendants et des rafales soudaines, surtout sous les nuages convectifs.")],
     related=["altocumulus", "rain-clouds", "mammatus"]),

dict(key="pileus", kind="k2", lang="fr", path="/fr/nuages-rares/pileus/",
     title="Pileus : le nuage chapeau au sommet d’un cumulus",
     desc="Le pileus est un chapeau lisse au-dessus d’un cumulus ou d’un cumulonimbus en croissance. Sa formation, ce qu’il annonce, comment le distinguer.",
     h1="Le pileus",
     intro="Le pileus est un petit chapeau ou capuchon lisse qui se forme juste au-dessus du sommet d’un cumulus ou d’un cumulonimbus en croissance rapide. C’est le signe d’un puissant courant ascendant, et il ne dure souvent que quelques minutes.",
     facts=[("Nom officiel", "Pileus (un nuage annexe)"), ("Présent sur", "Cumulus (surtout congestus) et cumulonimbus"),
            ("Aspect", "Chapeau ou capuchon lisse et mince au-dessus d’un sommet de nuage"), ("Durée", "Quelques minutes ; le nuage en croissance le perce souvent"),
            ("Météo", "Forte croissance verticale ; averses ou orages possibles")],
     body="""<h2>Ce qu’est un pileus</h2>
<p>Pileus (latin pour « bonnet de feutre ») est un <b>nuage annexe</b> dans la classification de l’OMM : un petit nuage qui se forme en lien avec un nuage « mère » plus grand. Il apparaît comme un chapeau ou un capuchon mince et lisse au-dessus du sommet d’un cumulus ou d’un cumulonimbus, ou accolé à celui-ci ; on parle parfois d’écharpe ou de nuage chapeau.</p>
<h2>Comment il se forme</h2>
<p>Un pileus se forme quand une tour de cumulus grandit très vite. Le nuage qui monte pousse aussi vers le haut l’air situé au-dessus. Si cette couche est humide et proche de la saturation, le soulèvement la refroidit assez pour qu’elle se condense en un nuage mince et lisse, drapé sur le dôme en dessous. Souvent, le cumulus continue de monter et <b>perce</b> le pileus, qui ressemble alors à un col ou une jupe autour de la tour. Plusieurs pileus peuvent se superposer.</p>
<h2>Comment le reconnaître</h2>
<ul>
<li>Lisse et soyeux, contrairement à la texture bosselée en chou-fleur du cumulus en dessous</li>
<li>Mince, souvent blanc ou irisé de couleurs pastel</li>
<li>Posé directement sur le sommet d’un nuage en croissance ou juste au-dessus</li>
<li>Change vite : observez-le quelques minutes, il peut être englouti</li>
</ul>
<h2>Ce que signifie un pileus</h2>
<p>Un pileus indique qu’un cumulus grandit <b>vigoureusement</b> et qu’il y a de l’air humide au-dessus. C’est le signe d’une atmosphère instable. Le nuage en dessous est souvent un cumulus congestus en passe de devenir cumulonimbus : averses, tonnerre et éclairs peuvent suivre dans l’heure environ. Si vous êtes dehors et que les nuages continuent de grossir, prévoyez où vous abriter et rentrez dès que vous entendez le tonnerre.</p>
<h2>Pileus ou lenticulaire</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Pileus</th><th>Lenticulaire</th></tr>
<tr><td>Cause</td><td>Courant ascendant d’un cumulus en croissance</td><td>Vent qui franchit le relief (ondes de relief)</td></tr>
<tr><td>Position</td><td>Au sommet d’un nuage convectif</td><td>Au-dessus des montagnes ou sous le vent</td></tr>
<tr><td>Durée de vie</td><td>Quelques minutes</td><td>Peut persister des heures</td></tr>
</table></div>
<p>Un nuage chapeau posé sur un sommet montagneux est un autre phénomène, lié au relief et non à un cumulus en croissance. Des chapeaux semblables se forment aussi au-dessus des colonnes d’éruption volcanique et des grands panaches d’incendie (pyrocumulus).</p>
<h2>Quand et où l’observer</h2>
<p>Le pileus est le plus fréquent les jours chauds et humides du printemps et de l’été, quand les cumulus grandissent vite. Il est aussi courant sous les tropiques.</p>
<h2>Autres particularités voisines</h2>
<p>Le <b>velum</b> est un voile large et mince dans lequel un cumulus pénètre en grandissant ; il dure plus longtemps qu’un pileus. Le <b>pannus</b> désigne des lambeaux déchiquetés sous la base d’un nuage. Avec le pileus, ce sont les nuages annexes de l’Atlas international des nuages.</p>
<h2>Conseils photo</h2>
<p>Le pileus est fugace : quand des tours de cumulus grandissent vite un après-midi d’été, surveillez les sommets. Un zoom et un time-lapse ou une rafale saisissent le chapeau qui se forme puis se fait percer. L’irisation est fréquente : photographiez même quand le chapeau est proche du soleil, sans le regarder directement. Cloud Identifier peut confirmer le nuage en dessous, et vous pouvez poser des questions sur le chapeau dans le chat.</p>""",
     faq=[("Que signifie un nuage pileus ?", "Il signifie que le cumulus en dessous grandit rapidement dans une atmosphère instable. Des averses ou des orages peuvent suivre."),
          ("Combien de temps dure un pileus ?", "En général quelques minutes seulement, jusqu’à ce que le nuage en croissance le perce ou qu’il s’évapore."),
          ("Pourquoi les pileus sont-ils souvent colorés ?", "Ils sont minces et faits de petites gouttelettes uniformes qui diffractent la lumière du soleil, produisant des couleurs pastel irisées.")],
     related=["cumulus", "cumulonimbus", "lenticular"]),

dict(key="asperitas", kind="k2", lang="fr", path="/fr/nuages-rares/asperitas/",
     title="Asperitas : le nuage ondulé à l’allure orageuse expliqué",
     desc="L’asperitas a une base ondulée spectaculaire, comme une mer agitée vue d’en dessous. Ce que c’est, son entrée dans l’Atlas et ce qu’il signifie.",
     h1="Les nuages asperitas",
     intro="L’asperitas est une particularité nuageuse spectaculaire à la face inférieure ondulée et chaotique, comme une mer agitée vue d’en dessous. Elle a été officiellement reconnue dans l’Atlas international des nuages de l’OMM en 2017.",
     facts=[("Nom officiel", "Asperitas (une particularité supplémentaire)"), ("Présent sur", "Surtout stratocumulus et altocumulus"),
            ("Aspect", "Ondulations chaotiques sur la base du nuage"), ("Ajout à l’Atlas", "Édition 2017 de l’Atlas international des nuages"),
            ("Météo", "Souvent près d’un temps convectif ; en général pas de temps violent en soi")],
     body="""<h2>Ce qu’est l’asperitas</h2>
<p>Asperitas (latin pour « rugosité ») est une <b>particularité supplémentaire</b> visible à la base d’une couche nuageuse, surtout de stratocumulus et d’altocumulus. La face inférieure présente des <b>structures ondulées</b> bien marquées, plus chaotiques et moins régulières que les ondulations parallèles de la variété undulatus. Vue d’en dessous, elle peut ressembler à la surface d’une mer agitée vue sous l’eau.</p>
<h2>Son entrée dans l’Atlas des nuages</h2>
<p>L’asperitas est un rare exemple de particularité nuageuse proposée par des observateurs amateurs. Des photos partagées par des membres de la Cloud Appreciation Society de nombreux pays ont abouti à une proposition, d’abord publiée sous le nom « undulatus asperatus ». Après examen, l’Organisation météorologique mondiale l’a intégrée comme particularité supplémentaire asperitas dans l’édition 2017 de l’Atlas international des nuages, la première nouvelle classification de nuage depuis des décennies.</p>
<h2>Comment le reconnaître</h2>
<ul>
<li>Une <b>base nuageuse rugueuse et ondulée</b>, avec des creux et des bosses dans différentes directions</li>
<li>Un fort contraste et des ombres sombres : il paraît souvent orageux</li>
<li>En général une couche continue, pas des poches arrondies séparées</li>
<li>Plus visible sous l’éclairage latéral d’un soleil bas</li>
</ul>
<h2>Comment il se forme</h2>
<p>La physique de l’asperitas est encore à l’étude. Les principales hypothèses font intervenir des ondes à la base d’une couche nuageuse, peut-être créées par le cisaillement du vent, par des ondes de gravité ou par de l’air plus frais qui descend du nuage, comme pour les mammatus. On l’observe souvent à proximité d’un temps convectif, par exemple après la dissipation d’orages matinaux.</p>
<h2>Ce qu’il signifie</h2>
<p>L’asperitas a l’air menaçant, mais il n’apporte généralement pas de temps violent à lui seul. Sa présence suggère une atmosphère turbulente, peut-être instable, parfois près d’une activité convective. Si d’autres signes d’orage sont présents, comme des nuages bourgeonnants, du tonnerre, des rafales ou un arcus, considérez qu’il s’agit d’un orage et suivez les vigilances officielles. Sinon, profitez du spectacle.</p>
<h2>Les sosies</h2>
<div class="table-scroll"><table>
<tr><th>Particularité</th><th>Différence</th></tr>
<tr><td>Mammatus</td><td>Poches arrondies séparées qui pendent, pas des ondulations continues</td></tr>
<tr><td>Undulatus</td><td>Ondulations ou rides régulières et parallèles</td></tr>
<tr><td>Kelvin-Helmholtz (fluctus)</td><td>Vagues qui s’enroulent et déferlent le long d’un bord de nuage</td></tr>
</table></div>
<h2>Asperitas et sécurité</h2>
<p>Comme l’asperitas apparaît souvent près d’orages qui se dissipent ou se développent, surveillez l’ensemble du ciel. Si la base des nuages s’abaisse, si le tonnerre se fait entendre ou si le vent souffle soudain en rafales, rentrez à l’intérieur. Si l’air est calme et le reste du ciel tranquille, ce n’est généralement qu’une couche nuageuse spectaculaire, mais consultez les prévisions officielles si vous partez longtemps dehors.</p>
<h2>Où et quand l’observer</h2>
<p>L’asperitas a été photographié sur tous les continents. Il est peu courant, et comme on le voit souvent au-dessus de terrains plats à grand ciel, les plaines et la campagne dégagée sont de bons endroits pour le chercher, surtout les jours d’été instables.</p>
<h2>Conseils photo</h2>
<p>Un grand-angle pointé droit vers le haut montre le mieux la structure. Exposez pour les nuages et pensez au noir et blanc pour accentuer la texture. Si vous saisissez ce qui vous semble être un asperitas, Cloud Identifier peut nommer la couche nuageuse à laquelle il appartient, et vous pouvez poser d’autres questions sur cette particularité dans le chat.</p>""",
     faq=[("Que signifie un nuage asperitas ?", "Il montre une couche nuageuse turbulente, souvent près d’un temps convectif. À lui seul, il n’apporte généralement pas de temps violent, même s’il a l’air orageux."),
          ("Quand l’asperitas a-t-il été reconnu ?", "Il a été ajouté à l’Atlas international des nuages de l’OMM comme particularité supplémentaire en 2017, après une proposition portée par des photos d’observateurs amateurs."),
          ("Quelle différence entre asperitas et mammatus ?", "Les mammatus sont des poches arrondies séparées qui pendent sous un nuage, alors que l’asperitas est une base nuageuse continue, ondulée et chaotique.")],
     related=["mammatus", "kelvin-helmholtz", "stratocumulus"]),
]

# ---------------------------------------------------------------- k3 : guides
PAGES += [
dict(key="how-to-identify-clouds", kind="k3", lang="fr", path="/fr/guides/reconnaitre-les-nuages/",
     title="Reconnaître les nuages : une méthode simple, étape par étape",
     desc="Reconnaître les nuages en quatre étapes : altitude, forme, épaisseur, précipitations. Une méthode simple pour nommer les 10 genres, et les erreurs à éviter.",
     h1="Comment reconnaître les nuages",
     intro="Reconnaître les nuages est plus facile qu’il n’y paraît dès que l’on sait quels indices comptent. Cette méthode pas à pas vous aide à nommer n’importe lequel des dix genres principaux en moins d’une minute.",
     facts=[],
     body="""<h2>Les quatre questions</h2>
<p>Chaque nom de nuage de l’Atlas international des nuages de l’OMM décrit deux choses : <b>à quelle altitude</b> se trouve le nuage et <b>quelle forme</b> il a. Ajoutez son épaisseur et la présence éventuelle de précipitations, et vous pouvez identifier presque n’importe quel nuage.</p>
<ol class="checks">
<li><b>À quelle altitude est-il ?</b> Étage supérieur (cirro-), moyen (alto-) ou inférieur.</li>
<li><b>Quelle forme a-t-il ?</b> Des amas (cumulus), des nappes (stratus) ou des filaments (cirrus).</li>
<li><b>Quelle est son épaisseur ?</b> Le soleil brille-t-il au travers, est-il voilé ou caché ?</li>
<li><b>Quelque chose tombe-t-il ?</b> Rien, de la bruine, une pluie continue ou de fortes averses.</li>
</ol>
<h2>Étape 1 : estimer l’altitude</h2>
<p>L’altitude est l’indice le plus difficile à juger à l’œil. Aidez-vous de ces repères :</p>
<ul>
<li>Les <b>nuages élevés</b> (environ 5–13 km aux latitudes moyennes) sont minces, blancs et faits de glace. Ils paraissent fibreux ou soyeux, jamais gris foncé.</li>
<li>Les <b>nuages moyens</b> (environ 2–7 km) sont gris ou blancs et semblent plus lointains que le sommet des collines.</li>
<li>Les <b>nuages bas</b> (sous 2 km environ) paraissent proches, peuvent masquer le sommet des collines ou des grands immeubles et se déplacent souvent vite.</li>
</ul>
<p>Le <b>test du bras tendu</b> aide pour les nuages en bancs : tendez le bras et comparez un élément avec vos doigts. Plus petit qu’un petit doigt, c’est généralement du cirrocumulus (élevé) ; environ un à trois doigts, de l’altocumulus (moyen) ; plus gros, du stratocumulus (bas).</p>
<h2>Étape 2 : observer la forme</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Amas</th><th>Nappes</th><th>Filaments/plaques</th></tr>
<tr><td>Étage supérieur</td><td>Cirrocumulus (grains minuscules)</td><td>Cirrostratus</td><td>Cirrus</td></tr>
<tr><td>Étage moyen</td><td>Altocumulus</td><td>Altostratus</td><td></td></tr>
<tr><td>Étage inférieur</td><td>Stratocumulus</td><td>Stratus, nimbostratus</td><td></td></tr>
<tr><td>Développement vertical</td><td>Cumulus, cumulonimbus</td><td></td><td></td></tr>
</table></div>
<h2>Étape 3 : regarder le soleil</h2>
<ul>
<li>Soleil net, ombres visibles, parfois un halo : <b>cirrostratus</b>.</li>
<li>Soleil flou, comme derrière un verre dépoli : <b>altostratus</b>.</li>
<li>Soleil totalement caché, ciel gris sombre : <b>nimbostratus</b> ou stratus épais.</li>
</ul>
<h2>Étape 4 : noter les précipitations</h2>
<ul>
<li>Bruine : <b>stratus</b>.</li>
<li>Pluie ou neige continue pendant des heures : <b>nimbostratus</b>.</li>
<li>Averses fortes et brèves, grêle, tonnerre : <b>cumulonimbus</b>.</li>
<li>Traînées qui disparaissent avant le sol : <b>virga</b> d’un nuage moyen ou élevé.</li>
</ul>
<h2>Les erreurs fréquentes</h2>
<ul>
<li><b>Appeler cumulus tout nuage bourgeonnant.</b> Si les masses sont soudées en couche, c’est probablement du stratocumulus ou de l’altocumulus.</li>
<li><b>Confondre traînées d’avion et cirrus.</b> Les traînées sont rectilignes et suivent les couloirs aériens.</li>
<li><b>Ignorer l’évolution.</b> Les nuages changent. Regardez de nouveau 15 minutes plus tard : un cumulus a pu devenir un congestus imposant.</li>
<li><b>Se fier à un seul indice.</b> Combinez altitude, forme et épaisseur pour une réponse fiable.</li>
</ul>
<h2>Apprendre un étage à la fois</h2>
<p>Pour vous entraîner, commencez par les trois nuages élevés, les plus faciles à reconnaître car minces, blancs et glacés. Ajoutez ensuite les nuages moyens, puis les nuages bas. En quelques semaines à lever régulièrement les yeux, la plupart des ciels deviennent faciles à lire.</p>
<h2>Utilisez les outils</h2>
<p>Essayez l’identificateur de nuages pour un quiz rapide en cinq questions, ou prenez une photo avec Cloud Identifier : l’app nomme le type de nuage, explique le temps qu’il annonce, son altitude et ses caractéristiques, et vous pouvez poser d’autres questions dans le chat. S’exercer avec les deux est le moyen le plus rapide d’entraîner votre œil.</p>""",
     faq=[("Quel est le moyen le plus simple de reconnaître les nuages ?", "Posez-vous quatre questions : à quelle altitude est-il, quelle forme a-t-il (amas, nappe ou filaments), voit-on le soleil au travers, et quelque chose en tombe-t-il ?"),
          ("Comment savoir à quelle altitude se trouve un nuage ?", "Fiez-vous à la texture et à la taille. Les nuages élevés sont minces, blancs et fibreux. Pour les nuages en bancs, comparez un élément avec vos doigts à bout de bras : plus les éléments sont petits, plus le nuage est généralement haut."),
          ("Une app peut-elle reconnaître les nuages sur une photo ?", "Oui. Cloud Identifier nomme le type de nuage à partir d’une photo et explique sa météo, son altitude et ses caractéristiques. Associez-la à votre propre observation pour un meilleur résultat.")],
     related=["cloud-types-chart", "cumulus", "cloud-altitude-levels"]),

dict(key="cloud-types-chart", kind="k3", lang="fr", path="/fr/guides/tableau-des-nuages/",
     title="Tableau des types de nuages : les 10 genres en un coup d’œil",
     desc="Un tableau des 10 genres de nuages : altitude, abréviation, aspect, précipitations et temps que chacun annonce, avec les racines latines de leurs noms.",
     h1="Tableau des types de nuages",
     intro="Ce tableau met côte à côte les dix genres principaux de nuages : à quelle altitude ils se forment, à quoi ils ressemblent et quel temps ils apportent généralement. Gardez-le comme aide-mémoire quand vous levez les yeux.",
     facts=[],
     body="""<h2>Les dix genres de nuages</h2>
<p>L’Atlas international des nuages de l’Organisation météorologique mondiale classe les nuages en dix genres. Les altitudes ci-dessous sont typiques des latitudes moyennes ; les nuages se forment plus haut sous les tropiques et plus bas près des pôles.</p>
<div class="table-scroll"><table>
<tr><th>Nuage</th><th>Abr.</th><th>Étage</th><th>Base typique</th><th>Aspect</th><th>Précipitations</th></tr>
<tr><td>Cirrus</td><td>Ci</td><td>Supérieur</td><td>5–13 km</td><td>Filaments blancs fibreux, crochets</td><td>Aucune au sol</td></tr>
<tr><td>Cirrocumulus</td><td>Cc</td><td>Supérieur</td><td>5–12 km</td><td>Minuscules grains ou rides blancs</td><td>Aucune</td></tr>
<tr><td>Cirrostratus</td><td>Cs</td><td>Supérieur</td><td>5–12 km</td><td>Voile mince et laiteux, halo</td><td>Aucune</td></tr>
<tr><td>Altocumulus</td><td>Ac</td><td>Moyen</td><td>2–7 km</td><td>Bancs arrondis blanc-gris, rouleaux</td><td>Rares ; virga</td></tr>
<tr><td>Altostratus</td><td>As</td><td>Moyen</td><td>2–7 km</td><td>Nappe grise, soleil voilé</td><td>Pluie ou neige faible</td></tr>
<tr><td>Nimbostratus</td><td>Ns</td><td>Moyen/inférieur</td><td>Généralement sous 2 km</td><td>Couche épaisse gris sombre</td><td>Pluie ou neige continue</td></tr>
<tr><td>Stratocumulus</td><td>Sc</td><td>Inférieur</td><td>0,5–2 km</td><td>Masses ou rouleaux gris-blanc en couche</td><td>Parfois faible bruine ou pluie</td></tr>
<tr><td>Stratus</td><td>St</td><td>Inférieur</td><td>Sol–0,5 km</td><td>Couche grise plate, masque les collines</td><td>Bruine</td></tr>
<tr><td>Cumulus</td><td>Cu</td><td>Base basse, croît vers le haut</td><td>0,5–2 km</td><td>Amas bourgeonnants à base plate</td><td>Aucune à averses</td></tr>
<tr><td>Cumulonimbus</td><td>Cb</td><td>Base basse, très haut</td><td>0,5–2 km</td><td>Tour immense, sommet en enclume</td><td>Fortes averses, grêle, tonnerre</td></tr>
</table></div>
<h2>Ce que chaque nuage annonce</h2>
<div class="table-scroll"><table>
<tr><th>Nuage</th><th>Indice météo</th></tr>
<tr><td>Cirrus épars</td><td>Beau pour l’instant ; surveillez s’il s’épaissit</td></tr>
<tr><td>Cirrostratus avec halo</td><td>Front chaud possible dans la journée qui suit</td></tr>
<tr><td>Altostratus</td><td>Pluie ou neige souvent dans les heures qui suivent</td></tr>
<tr><td>Nimbostratus</td><td>Précipitations continues pendant des heures</td></tr>
<tr><td>Altocumulus castellanus (le matin)</td><td>Orages possibles plus tard</td></tr>
<tr><td>Petits cumulus</td><td>Beau temps</td></tr>
<tr><td>Cumulus bourgeonnants</td><td>Averses possibles</td></tr>
<tr><td>Cumulonimbus</td><td>Orage : mettez-vous à l’abri</td></tr>
<tr><td>Stratus, stratocumulus</td><td>Gris, surtout sec ou avec bruine</td></tr>
</table></div>
<p>Ce sont des tendances générales, pas des prévisions. Le relief local et la saison comptent, et votre service météorologique national a une vue d’ensemble.</p>
<h2>Le latin derrière les noms</h2>
<ul>
<li><b>Cirrus</b> : boucle ou mèche de cheveux (nuage de glace élevé et fibreux)</li>
<li><b>Cumulus</b> : amas ou tas</li>
<li><b>Stratus</b> : couche, étalé</li>
<li><b>Nimbus</b> : nuage de pluie</li>
<li><b>Alto</b> : de <i>altum</i>, haut ; utilisé pour l’étage moyen</li>
</ul>
<p>Combinés, ces mots décrivent le nuage : nimbostratus est une couche de pluie, stratocumulus une couche d’amas, cirrostratus une nappe élevée.</p>
<h2>Au-delà des dix genres</h2>
<p>Chaque genre peut être précisé par des <b>espèces</b> (la forme, comme lenticularis ou castellanus), des <b>variétés</b> (la disposition et la transparence, comme undulatus ou translucidus), des <b>particularités supplémentaires</b> et des <b>nuages annexes</b> (comme mamma, virga, arcus et pileus). Les nuages particuliers comme les mammatus, les lenticulaires et les arcus sont décrits de cette façon.</p>
<h2>Les nuages qui se transforment</h2>
<p>Les nuages se transforment souvent en d’autres genres, et la classification sait le dire avec un suffixe de « nuage mère ». Par exemple, un stratocumulus né de l’étalement de cumulus s’appelle stratocumulus cumulogenitus, et un cirrus issu de l’enclume d’un cumulonimbus, cirrus cumulonimbogenitus.</p>
<h2>Utiliser le tableau dehors</h2>
<p>Commencez par l’étage, puis la forme, puis regardez le soleil. Si deux lignes semblent convenir, comparez les photos de chaque fiche. Ou prenez une photo avec Cloud Identifier, qui répond avec le type de nuage, le temps qu’il annonce, son altitude et une description.</p>""",
     faq=[("Combien y a-t-il de types de nuages ?", "La classification de l’OMM compte dix genres principaux, subdivisés en espèces, variétés et particularités, ce qui donne de nombreuses combinaisons nommées."),
          ("Quels nuages apportent la pluie ?", "Surtout le nimbostratus (pluie ou neige continue) et le cumulonimbus (fortes averses et orages). L’altostratus, le stratocumulus, le stratus et le cumulus congestus peuvent donner des précipitations plus faibles."),
          ("Quels sont les nuages les plus hauts ?", "Le cirrus, le cirrocumulus et le cirrostratus sont les nuages de l’étage supérieur. Le sommet des cumulonimbus peut monter encore plus haut, et les nuages noctulescents se forment bien au-dessus de tous, vers 80 km.")],
     related=["how-to-identify-clouds", "cloud-altitude-levels", "cirrus"]),

dict(key="clouds-and-weather-forecast", kind="k3", lang="fr", path="/fr/guides/nuages-et-meteo/",
     title="Lire la météo dans les nuages : ce que le ciel annonce",
     desc="Lire le temps dans les nuages : séquence du front chaud, signes d’orage, nuages de beau temps, dictons météo et limites de l’observation du ciel.",
     h1="Lire la météo dans les nuages",
     intro="Bien avant les satellites météo, on lisait le ciel pour deviner le temps des heures à venir. Les nuages donnent encore aujourd’hui des indices utiles, à condition de les considérer comme des indices et non comme une prévision.",
     facts=[],
     body="""<h2>Observez la tendance, pas un seul nuage</h2>
<p>Un nuage isolé en dit peu. Ce qui compte, c’est <b>l’évolution du ciel</b> sur une heure ou plusieurs heures : les nuages s’épaississent-ils et s’abaissent-ils, ou s’amincissent-ils et remontent-ils ? Les cumulus grandissent-ils ou restent-ils plats ? Regardez le ciel le matin, à midi et l’après-midi, et comparez.</p>
<h2>La séquence du front chaud</h2>
<p>Aux latitudes moyennes, beaucoup d’épisodes pluvieux arrivent avec un front chaud, et la séquence nuageuse qui le précède est l’un des signes les plus fiables du ciel :</p>
<ol>
<li>Des <b>cirrus</b> envahissent un ciel bleu, souvent 12 à 24 heures avant.</li>
<li>Ils s’épaississent en <b>cirrostratus</b>, un voile laiteux, souvent avec un halo autour du soleil ou de la lune.</li>
<li>Le voile s’épaissit en <b>altostratus</b> gris ; le soleil semble derrière un verre dépoli.</li>
<li>Un <b>nimbostratus</b> bas et sombre arrive, avec une pluie ou une neige continue qui peut durer des heures.</li>
</ol>
<p>Pendant cette séquence, le vent tourne souvent dans le sens inverse des aiguilles d’une montre (dans l’hémisphère nord) et la pression baisse. Tous les halos ne mènent pas à la pluie ; parfois le voile s’amincit de nouveau.</p>
<h2>Les signes d’averses et d’orages</h2>
<ul>
<li><b>Altocumulus castellanus ou floccus</b> par une matinée chaude et humide : l’air en altitude est instable, et des orages peuvent éclater l’après-midi.</li>
<li><b>Des cumulus plus hauts que larges</b> avant midi, avec des sommets durs en chou-fleur : des averses sont possibles.</li>
<li><b>Des sommets qui deviennent fibreux ou s’étalent en enclume</b> : le nuage est désormais un cumulonimbus. Tonnerre, éclairs, fortes pluies ou grêle peuvent suivre.</li>
<li><b>Un arcus</b> qui approche : fortes rafales et grosses pluies dans les minutes qui suivent. Rentrez à l’intérieur.</li>
</ul>
<h2>Les signes de temps stable</h2>
<ul>
<li>De petits <b>cumulus humilis</b> plats qui apparaissent en fin de matinée et se dissolvent le soir.</li>
<li>Du <b>brouillard</b> ou du stratus matinal dans les vallées, qui se lève vers midi, typique d’un anticyclone.</li>
<li>Des <b>traînées d’avion</b> qui disparaissent vite, signe que l’air en altitude est sec.</li>
</ul>
<h2>Les dictons : vrai ou faux ?</h2>
<div class="table-scroll"><table>
<tr><th>Dicton</th><th>Verdict</th></tr>
<tr><td>Ciel rouge le soir, espoir ; ciel rouge le matin, chagrin</td><td>En partie vrai aux latitudes moyennes, où le temps se déplace généralement d’ouest en est : un horizon ouest dégagé au coucher laisse passer la lumière rouge ; un ciel rouge à l’est le matin peut signifier des nuages arrivant par l’ouest.</td></tr>
<tr><td>Ciel pommelé et queues de cheval, grands navires ont les voiles basses</td><td>Souvent vrai : cirrus et cirrocumulus/altocumulus peuvent précéder un front.</td></tr>
<tr><td>Cercle autour de la lune, pluie pour bientôt</td><td>Parfois vrai : un halo signale un cirrostratus, qui arrive souvent avant un front chaud.</td></tr>
<tr><td>Plus les nuages sont hauts, plus le temps est beau</td><td>À peu près vrai : des bases élevées signifient un air plus sec près du sol.</td></tr>
</table></div>
<h2>Les limites de la lecture du ciel</h2>
<p>Les nuages montrent le temps dans votre champ de vision, quelques dizaines de kilomètres au plus. Ils ne disent rien d’une perturbation au-delà de l’horizon, de la quantité de pluie qui tombera ni du moment exact. Les montagnes, les côtes et les lacs créent des nuages locaux qui ne suivent pas les règles classiques. Et sous les tropiques, beaucoup de séquences des latitudes moyennes ne s’appliquent pas. Pour tout ce qui compte, d’une randonnée à un épisode de temps violent, consultez votre service météorologique national et suivez les vigilances officielles.</p>
<h2>Entraînez-vous</h2>
<p>Tenez un petit carnet du ciel : notez les nuages du matin et ce qui s’est passé ensuite. Cloud Identifier peut vous aider : prenez une photo, découvrez le type de nuage et le temps qu’il annonce, enregistrez-la dans votre historique, et vous apprendrez peu à peu à lire votre ciel local.</p>""",
     faq=[("Peut-on prévoir le temps en regardant les nuages ?", "On peut obtenir des indices utiles pour les heures à venir, comme un front qui approche ou des orages qui se développent, mais les nuages ne remplacent pas une prévision officielle."),
          ("Quels nuages annoncent la pluie ?", "Un cirrostratus qui s’épaissit puis un altostratus annoncent souvent la pluie dans les heures qui suivent. Des cumulus qui grandissent vite en hautes tours peuvent apporter averses et orages."),
          ("« Ciel rouge le soir, espoir » : est-ce vrai ?", "En partie, aux latitudes moyennes où le temps se déplace généralement d’ouest en est. C’est un indice plutôt qu’une règle.")],
     related=["cirrostratus", "rain-clouds", "storm-clouds"]),
]

PAGES += [
dict(key="rain-clouds", kind="k3", lang="fr", path="/fr/guides/nuages-de-pluie/",
     title="Nuages de pluie : quels nuages apportent la pluie ?",
     desc="Quels nuages donnent de la pluie ? Nimbostratus pour la pluie continue, cumulonimbus pour les averses, plus bruine et virga. Savoir quand la pluie arrive.",
     h1="Les nuages de pluie",
     intro="Tous les nuages gris n’apportent pas la pluie, et certains blancs, si. Ce guide explique quels nuages donnent de la pluie, à quel type de pluie s’attendre avec chacun et comment savoir qu’elle va commencer.",
     facts=[],
     body="""<h2>Pourquoi seuls certains nuages donnent de la pluie</h2>
<p>Les gouttelettes nuageuses sont minuscules, environ un centième de millimètre, et flottent dans l’air. Pour tomber en pluie, elles doivent grossir d’environ un million de fois en volume. Cela se produit de deux façons principales : des gouttelettes qui se heurtent et fusionnent dans des nuages épais et humides, ou des cristaux de glace qui grossissent aux dépens des gouttelettes surfondues puis tombent en fondant en pluie. Dans les deux cas, il faut un <b>nuage épais</b>, beaucoup d’humidité et du temps. C’est pourquoi les nuages minces comme les cirrus ou les petits cumulus ne donnent pas de pluie, contrairement aux nuages épais.</p>
<h2>Les principaux nuages de pluie</h2>
<div class="table-scroll"><table>
<tr><th>Nuage</th><th>Type de pluie</th><th>Durée</th></tr>
<tr><td>Nimbostratus</td><td>Pluie ou neige régulière et modérée</td><td>Des heures</td></tr>
<tr><td>Cumulonimbus</td><td>Fortes averses, grêle, tonnerre</td><td>De quelques minutes à une heure environ au même endroit</td></tr>
<tr><td>Cumulus congestus</td><td>Averses</td><td>Brève</td></tr>
<tr><td>Altostratus</td><td>Pluie ou neige faible, souvent de la virga</td><td>Variable</td></tr>
<tr><td>Stratocumulus</td><td>Parfois faible pluie ou bruine</td><td>Brefs épisodes</td></tr>
<tr><td>Stratus</td><td>Bruine</td><td>Peut durer longtemps</td></tr>
</table></div>
<h2>Pluie continue ou averses</h2>
<p>La <b>pluie continue</b> vient des nuages en couche, surtout le nimbostratus, formés là où l’air monte lentement sur une vaste zone, comme le long d’un front chaud. Le ciel est uniformément gris, la pluie commence progressivement et dure.</p>
<p>Les <b>averses</b> viennent des nuages convectifs, cumulus congestus et cumulonimbus, formés par de forts courants ascendants locaux. Elles commencent brusquement, sont souvent intenses et cessent vite, avec des éclaircies entre elles. Une journée « d’averses et d’éclaircies » suit souvent le passage d’un front froid.</p>
<h2>Les signes que la pluie va commencer</h2>
<ol class="checks">
<li><b>La base des nuages s’abaisse et s’assombrit</b>, et le soleil disparaît complètement.</li>
<li><b>Des rideaux de pluie</b> sont visibles au loin et se dirigent vers vous.</li>
<li><b>Le vent change</b> : une rafale fraîche soudaine précède souvent une averse.</li>
<li><b>La virga descend</b> jusqu’à ce que les traînées touchent le sol.</li>
<li><b>Des diablotins déchiquetés</b> (stratus fractus) apparaissent sous le nuage principal.</li>
</ol>
<h2>Pourquoi les nuages de pluie sont sombres</h2>
<p>Les nuages épais chargés de grosses gouttelettes diffusent et absorbent une grande partie de la lumière du soleil avant qu’elle ne les traverse : leur base paraît donc gris foncé vue d’en dessous. Le même nuage vu d’en haut, ou de côté au soleil, est d’un blanc éclatant. Une base sombre est un bon indice d’un nuage épais et humide.</p>
<h2>Bruine, pluie et virga</h2>
<ul>
<li><b>Bruine</b> : gouttes très fines, de moins de 0,5 mm environ, généralement issues d’un stratus.</li>
<li><b>Pluie</b> : gouttes plus grosses, issues d’un nimbostratus ou de nuages convectifs.</li>
<li><b>Virga</b> : précipitations qui s’évaporent avant d’atteindre le sol.</li>
</ul>
<h2>Sécurité en cas de fortes pluies</h2>
<p>Des averses intenses et des orages lents peuvent provoquer des crues soudaines en quelques minutes. Ne traversez jamais une zone inondée à pied ou en voiture, et suivez les vigilances officielles de votre service météorologique national.</p>
<h2>Regardez votre ciel</h2>
<p>Vous vous demandez si les nuages au-dessus de vous vont apporter la pluie ? Prenez une photo dans Cloud Identifier. L’app nomme le type de nuage et le temps qu’il apporte habituellement, et vous pouvez demander dans le chat s’il donne généralement de la pluie ou des averses.</p>""",
     faq=[("Quels nuages apportent la pluie ?", "Surtout le nimbostratus (pluie continue) et le cumulonimbus (fortes averses et orages). Le cumulus congestus, l’altostratus, le stratocumulus et le stratus peuvent donner une pluie plus faible ou de la bruine."),
          ("Pourquoi les nuages de pluie sont-ils gris ?", "Ils sont épais et chargés de grosses gouttelettes qui diffusent et absorbent la lumière du soleil : leur base paraît donc sombre vue d’en dessous."),
          ("Comment savoir si un nuage va donner de la pluie ?", "Repérez une base sombre, basse et qui s’épaissit, des rideaux de pluie au loin, des rafales fraîches soudaines et une virga qui descend de plus en plus bas.")],
     related=["nimbostratus", "cumulonimbus", "virga"]),

dict(key="storm-clouds", kind="k3", lang="fr", path="/fr/guides/nuages-d-orage/",
     title="Nuages d’orage : reconnaître un orage qui arrive",
     desc="Reconnaître les nuages d’orage : cumulus bourgeonnants, enclumes, arcus, nuages-murs, ciel verdâtre. Ce que signifie chaque signe, comment se protéger.",
     h1="Les nuages d’orage",
     intro="Les orages naissent de cumulus ordinaires, souvent en moins d’une heure. Connaître les signes d’un orage en formation vous laisse le temps de vous mettre à l’abri.",
     facts=[],
     body="""<h2>Comment se développe un orage</h2>
<p>Un orage a besoin de trois ingrédients : de l’<b>humidité</b>, une <b>atmosphère instable</b> (de l’air chaud et humide près du sol, de l’air plus froid au-dessus) et quelque chose pour <b>soulever</b> l’air, comme le réchauffement diurne, un front froid, une brise de mer ou des collines. Un orage typique passe par trois stades :</p>
<ol>
<li><b>Stade cumulus</b> : le cumulus grandit en un haut cumulus congestus aux sommets nets en chou-fleur.</li>
<li><b>Stade de maturité</b> : le sommet gèle et s’étale en enclume ; le nuage est devenu un cumulonimbus. Fortes pluies, éclairs, rafales et parfois grêle se produisent.</li>
<li><b>Stade de dissipation</b> : les courants descendants dominent, la pluie faiblit et l’enclume s’éloigne, parfois avec des mammatus en dessous.</li>
</ol>
<h2>Les signes d’alerte dans le ciel</h2>
<div class="table-scroll"><table>
<tr><th>Ce que vous voyez</th><th>Ce que cela signifie</th></tr>
<tr><td>Altocumulus castellanus le matin</td><td>Air instable en altitude ; orages possibles plus tard</td></tr>
<tr><td>Cumulus qui grandissent rapidement, chapeaux de pileus</td><td>Forts courants ascendants ; un orage peut se former bientôt</td></tr>
<tr><td>Enclume qui s’étale au-dessus de vous</td><td>Un cumulonimbus est proche, peut-être en amont</td></tr>
<tr><td>Arcus à l’horizon</td><td>Front de rafales : vents forts et fortes pluies dans les minutes qui suivent</td></tr>
<tr><td>Nuage-mur abaissé et en rotation</td><td>Supercellule possible ; risque de tornade dans certaines régions</td></tr>
<tr><td>Teinte sombre et verdâtre sous l’orage</td><td>Souvent observée avec des orages très développés, parfois avec de la grêle</td></tr>
<tr><td>Mammatus sous une enclume</td><td>Un orage puissant est ou était tout proche</td></tr>
</table></div>
<h2>Tonnerre et éclairs</h2>
<p>Si vous entendez le tonnerre, vous êtes assez près pour être frappé par la foudre, qui peut tomber à bien plus de 10 km de l’orage. Comptez les secondes entre l’éclair et le tonnerre et divisez par 3 pour obtenir la distance en kilomètres (par 5 pour des miles). Un écart court et qui diminue signifie que l’orage est proche et se rapproche.</p>
<h2>Que faire</h2>
<ol class="checks">
<li><b>Rentrez</b> dans un bâtiment en dur, ou dans un véhicule à toit rigide, vitres fermées.</li>
<li><b>Évitez</b> les champs dégagés, les sommets, l’eau, les arbres isolés, les clôtures métalliques et les petits abris.</li>
<li><b>Restez à l’intérieur</b> un moment après le dernier coup de tonnerre ; de nombreux services météo recommandent environ 30 minutes.</li>
<li><b>Ne roulez jamais</b> sur une route inondée.</li>
<li><b>Suivez les vigilances officielles</b> de votre service météorologique national, qui s’appuie sur des radars et des observations qu’aucune photo ne peut remplacer.</li>
</ol>
<h2>Où et quand se forment les orages</h2>
<p>Les orages sont les plus fréquents pendant les saisons chaudes et humides, l’après-midi et le soir au-dessus des terres, quand le réchauffement diurne culmine. Au-dessus de la mer, ils culminent souvent la nuit. Les montagnes et les côtes peuvent déclencher des orages aux mêmes endroits jour après jour.</p>
<h2>Les orages violents</h2>
<p>Certains orages deviennent violents, avec de gros grêlons, des vents destructeurs, des crues soudaines ou des tornades. Les supercellules, des orages durables au courant ascendant en rotation, sont les plus dangereuses. Les vigilances météo sont émises par les services officiels ; ce guide sert à reconnaître les nuages, pas à décider quand on est en sécurité.</p>
<h2>Observer les orages en sécurité</h2>
<p>Les plus belles vues d’orage se prennent de loin, à 30 km ou plus, d’où l’on voit toute la tour et l’enclume. Photographiez depuis un abri, gardez une issue de repli et partez avant l’arrivée de l’orage. Une fois en sécurité, Cloud Identifier peut vous aider à comprendre ce que vous avez photographié, d’un arcus à des mammatus, et répondre à vos questions dans le chat.</p>""",
     faq=[("Comment savoir si un orage arrive ?", "Surveillez les cumulus qui grandissent vite en hautes tours, une enclume qui s’étale au-dessus de vous, un ciel qui s’assombrit, un arcus, des rafales fraîches soudaines et le tonnerre. Consultez les vigilances officielles."),
          ("Quels nuages sont des nuages d’orage ?", "Les cumulonimbus. Les orages naissent de cumulus congestus, et des particularités comme les enclumes, les arcus, les nuages-murs et les mammatus les accompagnent."),
          ("À quelle distance se trouve un orage ?", "Comptez les secondes entre l’éclair et le tonnerre et divisez par 3 pour obtenir des kilomètres (ou par 5 pour des miles). Si vous entendez le tonnerre, mettez-vous à l’abri.")],
     related=["cumulonimbus", "shelf-cloud", "mammatus"]),

dict(key="cloud-altitude-levels", kind="k3", lang="fr", path="/fr/guides/altitude-des-nuages/",
     title="Altitude des nuages : nuages bas, moyens et élevés expliqués",
     desc="À quelle altitude sont les nuages ? Les trois étages et leurs altitudes en régions polaires, tempérées et tropicales, et comment estimer la hauteur.",
     h1="L’altitude des nuages",
     intro="Les météorologues répartissent les nuages en trois étages selon la hauteur de leur base : supérieur, moyen et inférieur. Certains nuages, comme le cumulonimbus, traversent les trois.",
     facts=[],
     body="""<h2>Les trois étages</h2>
<p>L’Atlas international des nuages de l’OMM divise la basse atmosphère en trois étages qui se chevauchent. Leur altitude dépend de la latitude, car la troposphère est plus épaisse au-dessus des tropiques chauds et plus mince au-dessus des pôles froids.</p>
<div class="table-scroll"><table>
<tr><th>Étage</th><th>Régions polaires</th><th>Régions tempérées</th><th>Régions tropicales</th></tr>
<tr><td>Supérieur</td><td>3–8 km</td><td>5–13 km</td><td>6–18 km</td></tr>
<tr><td>Moyen</td><td>2–4 km</td><td>2–7 km</td><td>2–8 km</td></tr>
<tr><td>Inférieur</td><td>Sol–2 km</td><td>Sol–2 km</td><td>Sol–2 km</td></tr>
</table></div>
<p>Les fourchettes se chevauchent, et les vrais nuages ne les respectent pas toujours. Voyez-y des valeurs typiques, pas des limites strictes.</p>
<h2>Quels nuages à quel étage</h2>
<ul>
<li><b>Nuages élevés :</b> cirrus, cirrocumulus, cirrostratus. Faits de glace, minces et blancs.</li>
<li><b>Nuages moyens :</b> altocumulus, altostratus et nimbostratus (dont la base descend généralement dans l’étage inférieur).</li>
<li><b>Nuages bas :</b> stratocumulus, stratus.</li>
<li><b>Nuages à développement vertical :</b> le cumulus et le cumulonimbus ont une base basse mais peuvent grandir à travers les étages moyen et supérieur. Le sommet d’un cumulonimbus peut atteindre 12 à 18 km.</li>
</ul>
<h2>Au-dessus de la météo</h2>
<p>Quelques types de nuages se forment bien au-dessus de la troposphère. Les <b>nuages nacrés (nuages stratosphériques polaires)</b> se forment vers 15 à 30 km d’altitude pendant les hivers polaires et brillent de couleurs de nacre. Les <b>nuages noctulescents</b> se forment vers 80 km dans la mésosphère et brillent les nuits d’été.</p>
<h2>Comment estimer la hauteur d’un nuage</h2>
<ol class="checks">
<li><b>Texture :</b> les nuages fibreux, soyeux ou d’aspect glacé sont élevés ; ceux aux bords nets et bosselés sont plus bas.</li>
<li><b>Test du bras tendu :</b> pour les nuages en bancs, comparez un élément avec vos doigts. Plus petit qu’un petit doigt, il est généralement élevé ; un à trois doigts, moyen ; plus gros, bas.</li>
<li><b>Repères :</b> les nuages qui masquent le sommet des collines, des tours ou des grands immeubles sont bas.</li>
<li><b>Vitesse :</b> les nuages bas semblent se déplacer plus vite que les nuages élevés, même à vent comparable.</li>
<li><b>Lumière du couchant :</b> les nuages élevés restent éclairés plus longtemps après le coucher du soleil que les nuages bas.</li>
<li><b>Calcul :</b> pour les cumulus, le calcul de la base des nuages estime la base à partir de la température et du point de rosée, à raison d’environ 125 m par °C d’écart.</li>
</ol>
<h2>La hauteur varie avec la saison</h2>
<p>L’altitude des nuages varie aussi au fil de l’année. Les jours d’été chauds, la base des cumulus est souvent plus haute qu’au printemps, car l’air près du sol est plus sec par rapport à sa température. En hiver, toute la troposphère est moins épaisse et les nuages élevés se forment plus bas.</p>
<h2>Pourquoi l’altitude compte</h2>
<p>L’altitude indique de quoi est fait un nuage et comment il s’est formé. Les nuages élevés sont de glace et ne donnent généralement pas de pluie au sol ; les nuages bas et épais sont d’eau et en donnent souvent. En aviation, la hauteur de la plus basse couche nuageuse significative, appelée plafond, est une valeur clé pour la sécurité, mesurée dans les aéroports par des instruments appelés télémètres de nuages (céilomètres).</p>
<h2>L’altitude dans l’app</h2>
<p>Quand vous photographiez le ciel avec Cloud Identifier, la réponse indique l’altitude typique du type de nuage identifié, avec le temps qu’il annonce et une description. Il s’agit d’une fourchette typique pour ce type, pas d’une mesure du nuage de votre photo.</p>""",
     faq=[("À quelle altitude sont les nuages ?", "En régions tempérées, les nuages bas ont leur base sous 2 km environ, les nuages moyens vers 2 à 7 km et les nuages élevés vers 5 à 13 km. Le cumulonimbus peut s’étendre du voisinage du sol jusqu’à 12 km ou plus."),
          ("Quels sont les nuages les plus hauts ?", "Parmi les nuages ordinaires, le cirrus, le cirrocumulus et le cirrostratus, ainsi que le sommet des cumulonimbus. Au-dessus se trouvent les nuages nacrés dans la stratosphère et les nuages noctulescents vers 80 km."),
          ("Comment estimer la hauteur d’un nuage ?", "Servez-vous de la texture, de la taille à bout de bras, des repères et de l’éclairage. Pour les cumulus, multipliez l’écart entre température et point de rosée par environ 125 m par °C.")],
     related=["cloud-types-chart", "how-to-identify-clouds", "noctilucent"]),

dict(key="cloud-photography-tips", kind="k3", lang="fr", path="/fr/guides/photographier-les-nuages/",
     title="Photographier les nuages : conseils pour de belles photos du ciel",
     desc="Photographier les nuages au téléphone ou à l’appareil : lumière, exposition, polarisant, composition, time-lapse, sécurité et photos faciles à identifier.",
     h1="Photographier les nuages",
     intro="Les nuages sont gratuits, toujours changeants et visibles de partout. Ces conseils vous aident à réussir de plus belles photos du ciel au téléphone ou à l’appareil, et des photos plus faciles à identifier ensuite.",
     facts=[],
     body="""<h2>La lumière fait tout</h2>
<ul>
<li>L’<b>heure dorée</b>, l’heure qui suit le lever et celle qui précède le coucher du soleil, offre des couleurs chaudes et une lumière latérale qui révèle la forme et la texture des nuages.</li>
<li>L’<b>heure bleue et le crépuscule</b> sont idéaux pour les nuages élevés qui brillent après le coucher du soleil, et pour les nuages noctulescents en été.</li>
<li>Le <b>milieu de journée</b> est plus dur, mais parfait pour des cumulus d’un blanc net sur un bleu profond.</li>
<li>La <b>lumière latérale</b> révèle le relief ; le <b>contre-jour</b> crée des liserés argentés et des rayons à travers les trouées.</li>
</ul>
<h2>L’exposition</h2>
<p>Les ciels lumineux trompent les appareils. Touchez les nuages sur l’écran du téléphone pour régler la mise au point et l’exposition, puis baissez légèrement l’exposition pour garder du détail dans les zones claires. Sur un appareil photo, utilisez la correction d’exposition ou vérifiez l’histogramme. Au coucher du soleil, exposez pour le ciel et laissez le paysage en silhouette. Photographiez en RAW si votre appareil le permet, pour récupérer les hautes lumières ensuite.</p>
<h2>Polarisants et filtres</h2>
<p>Un <b>filtre polarisant circulaire</b> fonce le bleu du ciel et fait ressortir les nuages blancs, avec un effet maximal à environ 90° du soleil. Utilisez-le avec prudence sur les grands-angles, car il peut rendre le ciel inégal. Certains polarisants à clipser pour téléphone fonctionnent bien.</p>
<h2>La composition</h2>
<ol class="checks">
<li><b>Incluez l’horizon ou un repère</b> pour l’échelle : un arbre, un bâtiment ou une montagne montre la taille et la hauteur du nuage.</li>
<li><b>Placez l’horizon bas</b> pour que le ciel occupe l’essentiel du cadre.</li>
<li><b>Cherchez des lignes directrices</b> : rues de nuages, traînées d’avion et rangées d’altocumulus guident le regard.</li>
<li><b>Passez au grand-angle</b> pour les grands ciels et la structure des orages ; utilisez le <b>zoom</b> pour des détails comme un pileus ou des vagues de Kelvin-Helmholtz.</li>
<li><b>Visez droit vers le haut</b> pour des motifs comme l’asperitas ou les ciels pommelés.</li>
</ol>
<h2>Le time-lapse</h2>
<p>Les nuages révèlent leur comportement dans la durée : cumulus qui grandissent, lenticulaires immobiles, brouillard qui coule sur les collines. La plupart des téléphones ont un mode time-lapse. Utilisez un trépied ou calez le téléphone sur un support stable, et enregistrez au moins 10 à 20 minutes.</p>
<h2>Des photos faciles à identifier</h2>
<p>Si vous voulez identifier le nuage plus tard, quelques habitudes aident beaucoup :</p>
<ul>
<li>Cadrez une <b>grande portion de ciel</b>, pas un minuscule recadrage.</li>
<li>Incluez un peu d’<b>horizon</b> pour pouvoir juger de la taille et de la hauteur.</li>
<li>Évitez d’avoir le <b>soleil directement dans le cadre</b>, ce qui crée des reflets et assombrit les nuages.</li>
<li>Prenez une <b>deuxième photo quelques minutes plus tard</b> pour montrer l’évolution du nuage.</li>
<li>Notez l’<b>heure et le temps</b> : pluie, vent, tonnerre.</li>
</ul>
<p>Prenez ou importez ensuite la photo dans Cloud Identifier pour découvrir le type de nuage, le temps qu’il annonce, son altitude et une description, puis enregistrez-la dans votre galerie personnelle pour constituer votre propre collection de nuages.</p>
<h2>Sécurité</h2>
<p>Ne regardez jamais le soleil en face, surtout à travers un zoom ou un viseur. Ne chassez pas les orages sans formation ; photographiez depuis un abri ou de loin, avec une issue de repli. La foudre peut frapper bien avant la pluie. Si vous entendez le tonnerre, rentrez.</p>""",
     faq=[("Quel est le meilleur moment pour photographier les nuages ?", "L’heure qui suit le lever et celle qui précède le coucher du soleil, quand le soleil bas éclaire les nuages de côté et ajoute de la couleur. Le crépuscule est idéal pour les nuages élevés lumineux."),
          ("Comment faire ressortir les nuages sur une photo ?", "Baissez légèrement l’exposition, utilisez un filtre polarisant à environ 90° du soleil, et incluez un premier plan sombre ou l’horizon pour le contraste."),
          ("Comment photographier un nuage pour l’identifier ?", "Cadrez une large portion de ciel avec un peu d’horizon, gardez le soleil hors du cadre et prenez une deuxième photo quelques minutes plus tard.")],
     related=["how-to-identify-clouds", "noctilucent", "cumulus"]),

dict(key="cloud-classification-history", kind="k3", lang="fr", path="/fr/guides/histoire-classification-nuages/",
     title="Histoire de la classification des nuages : de Howard à l’OMM",
     desc="Comment les nuages ont reçu leurs noms : la classification latine de Luke Howard (1803), le premier Atlas international des nuages (1896) et l’OMM en 2017.",
     h1="L’histoire de la classification des nuages",
     intro="Les nuages n’ont reçu de noms scientifiques qu’au début du XIXe siècle. Le système utilisé aujourd’hui est parti des noms latins d’un amateur pour devenir un atlas international tenu par l’Organisation météorologique mondiale.",
     facts=[],
     body="""<h2>Avant les noms</h2>
<p>On a toujours observé les nuages pour juger du temps, et de nombreuses cultures avaient leurs propres mots pour les désigner. Mais pendant l’essentiel de l’histoire, les nuages ont été jugés trop changeants pour être classés. Vers 1802, le naturaliste français Jean-Baptiste Lamarck proposa une série de noms de nuages en français, qui ne s’imposèrent pas.</p>
<h2>Luke Howard, 1803</h2>
<p>En 1802 et 1803, <b>Luke Howard</b>, chimiste anglais et météorologue amateur, présenta un essai sur les modifications des nuages. Son idée clé : bien qu’ils changent sans cesse, les nuages prennent quelques formes de base que l’on peut nommer, comme les plantes et les animaux dans le système de Linné. Il choisit le <b>latin</b>, langue internationale de la science à l’époque, pour que les noms puissent être utilisés partout.</p>
<ul>
<li><b>Cirrus</b> : fibres ou boucles de cheveux</li>
<li><b>Cumulus</b> : amas</li>
<li><b>Stratus</b> : couches</li>
<li><b>Nimbus</b> : nuage de pluie</li>
</ul>
<p>Il les combina pour décrire des formes de transition, comme cirrocumulus, cirrostratus et cumulostratus. Ses noms devinrent vite populaires, et l’écrivain allemand Goethe compta parmi les admirateurs de son travail.</p>
<h2>Vers un système international</h2>
<p>Au XIXe siècle, les réseaux d’observation météorologique se développèrent, et les météorologues avaient besoin que les observateurs de différents pays décrivent les nuages de la même façon. Le météorologue suédois <b>Hugo Hildebrandsson</b> et le météorologue anglais <b>Ralph Abercromby</b> travaillèrent à une classification qui ajoutait des étages d’altitude et de nouveaux genres comme l’altocumulus et l’altostratus. Leurs travaux menèrent au premier <b>Atlas international des nuages</b>, publié en 1896 pour le Comité météorologique international, avec des photographies en couleurs et des illustrations.</p>
<h2>L’Atlas international des nuages de l’OMM</h2>
<p>De nouvelles éditions suivirent au XXe siècle, notamment en 1932, 1956 et 1975 (avec un volume II de photographies en 1987). Fondée en 1950, l’Organisation météorologique mondiale en prit la responsabilité. Le système qu’elle a codifié est toujours en usage :</p>
<div class="table-scroll"><table>
<tr><th>Niveau</th><th>Exemples</th></tr>
<tr><td>Genres (10)</td><td>Cirrus, altocumulus, cumulonimbus…</td></tr>
<tr><td>Espèces</td><td>Lenticularis, castellanus, congestus…</td></tr>
<tr><td>Variétés</td><td>Undulatus, radiatus, translucidus…</td></tr>
<tr><td>Particularités supplémentaires et nuages annexes</td><td>Mamma, virga, arcus, pileus…</td></tr>
<tr><td>Nuages mères</td><td>Nuage né d’un autre, par ex. stratocumulus cumulogenitus</td></tr>
</table></div>
<h2>L’édition en ligne de 2017</h2>
<p>En 2017, l’OMM a publié un nouvel Atlas international des nuages entièrement en ligne. Il a ajouté plusieurs termes nouveaux, dont :</p>
<ul>
<li><b>Asperitas</b>, une particularité supplémentaire proposée à partir de photos d’observateurs amateurs</li>
<li><b>Fluctus</b>, pour les vagues de Kelvin-Helmholtz</li>
<li><b>Murus</b> (nuage-mur) et <b>cauda</b> (nuage en queue)</li>
<li><b>Cavum</b>, le trou de virga ou nuage à trou</li>
<li><b>Volutus</b>, une espèce de nuage en rouleau</li>
<li><b>Homogenitus</b> et d’autres « nuages spéciaux », comme les traînées de condensation et les nuages issus de l’industrie, des incendies (flammagenitus) et des cascades</li>
</ul>
<p>Cette mise à jour a montré combien la photographie, et tous ceux qui photographient le ciel, font désormais partie de la science des nuages.</p>
<h2>Nommer les nuages aujourd’hui</h2>
<p>Grâce aux racines latines de Howard, un nom de nuage est une courte description : altostratus undulatus est une nappe ondulée de l’étage moyen. Connaître quelques racines aide à comprendre n’importe quel nom. Cloud Identifier utilise cette classification standard : quand vous photographiez le ciel, le type indiqué correspond à celui qu’utilisent les météorologues du monde entier.</p>""",
     faq=[("Qui a donné leurs noms aux nuages ?", "Luke Howard, chimiste anglais et météorologue amateur, a donné aux nuages leurs noms latins (cirrus, cumulus, stratus, nimbus) en 1802–1803."),
          ("Qu’est-ce que l’Atlas international des nuages ?", "L’ouvrage de référence qui définit les noms et la classification des nuages. La première édition date de 1896 ; il est aujourd’hui tenu par l’Organisation météorologique mondiale, avec une édition entièrement en ligne depuis 2017."),
          ("Quand de nouveaux types de nuages ont-ils été ajoutés ?", "Dans l’édition 2017, qui a ajouté des termes comme asperitas, fluctus, murus, cauda, cavum et volutus, ainsi que des nuages spéciaux comme les homogenitus.")],
     related=["cloud-types-chart", "asperitas", "how-to-identify-clouds"]),
]
