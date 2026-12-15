# Conteúdo em português (Brasil) para cloudidentifier.com. Meteorologia geral (nível do Atlas Internacional de Nuvens
# da OMM) com faixas aproximadas; afirmações sobre o app limitadas às lojas e às capturas de tela reais.

PAGES = []

# ---------------------------------------------------------------- k1: os 10 tipos de nuvens
PAGES += [
dict(key="cirrus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/cirrus/",
     title="Nuvem cirrus: rabo de égua, significado e tempo",
     desc="Cirrus são nuvens finas de gelo, em fios, bem altas no céu. Saiba identificar cirrus e o rabo de égua, o que indicam sobre o tempo e com o que se confundem.",
     h1="Nuvens cirrus",
     intro="Cirrus são os fios brancos e finos, parecidos com cabelo, que aparecem bem alto no céu, muitas vezes em dias bonitos. São feitas só de cristais de gelo e podem ser o primeiro sinal de que o tempo vai mudar.",
     facts=[("Abreviatura", "Ci"), ("Altitude", "Alta: cerca de 5–13 km (16.500–43.000 pés) em latitudes médias"),
            ("Composição", "Cristais de gelo"), ("Aparência", "Filamentos brancos, riscos, ganchos ou tufos como penas"),
            ("Precipitação", "Nenhuma que chegue ao solo"), ("Tempo", "Bom no momento; cirrus que se espalham podem anteceder uma frente em 12–24 horas")],
     body="""<h2>Como reconhecer cirrus</h2>
<p>Cirrus (do latim “cacho de cabelo”) é o mais alto dos tipos comuns de nuvem. Forma-se onde o ar está muito abaixo de zero, por isso é feita de cristais de gelo, e não de gotículas de água. Isso dá ao cirrus seu aspecto típico: <b>fios finos, sedosos e fibrosos</b> de bordas suaves, geralmente branco-brilhantes, sem sombra por baixo. No fim da tarde, o cirrus costuma ser a primeira nuvem a ficar amarela e vermelha e a última a apagar, porque está alto o bastante para receber a luz do sol depois que ele já se pôs para você.</p>
<ul>
<li>Filamentos brancos soltos, faixas estreitas ou manchas</li>
<li>Brilho sedoso, parecido com cabelo</li>
<li>Elementos tão finos que o sol brilha através deles sem perder força</li>
<li>Riscos que ficam quase parados enquanto nuvens mais baixas passam</li>
</ul>
<h2>Espécies e variedades</h2>
<p>O Atlas Internacional de Nuvens descreve várias espécies. <b>Cirrus uncinus</b> tem pontas em gancho ou em forma de vírgula; é o clássico “rabo de égua”, em que cristais de gelo caem de uma pequena cabeça e são arrastados para o lado por ventos que mudam com a altura. <b>Cirrus fibratus</b> é formado por filamentos quase retos ou levemente curvos, sem ganchos. <b>Cirrus spissatus</b> é denso o bastante para parecer cinza contra o sol e muitas vezes vem da bigorna de uma tempestade. <b>Cirrus castellanus</b> e <b>floccus</b> mostram pequenas torres ou tufos. Variedades como <b>radiatus</b> descrevem faixas que parecem convergir no horizonte.</p>
<h2>Cirrus e o tempo</h2>
<p>Alguns cirrus espalhados num céu azul costumam indicar tempo bom. O que vale observar é a <b>mudança ao longo do tempo</b>. Se o cirrus aumenta, engrossa e é seguido por um véu leitoso de cirrostratus e depois por um altostratus cinza, provavelmente uma frente quente se aproxima, e chuva ou neve podem vir em cerca de 12 a 24 horas. O antigo ditado dos marinheiros sobre “rabos de égua e escamas de cavala” fala justamente dessa sequência. É uma pista, não uma garantia: muitos céus de cirrus passam sem uma gota de chuva.</p>
<p>Cirrus densos vindos de tempestades distantes mostram que existe convecção profunda em algum lugar de onde sopra o vento, mesmo que o seu céu continue limpo.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Rastros de condensação</b> são retos, começam atrás de um avião e podem se espalhar em lâminas parecidas com cirrus. Rastros antigos e espalhados podem ser difíceis de distinguir do cirrus natural.</li>
<li><b>Cirrostratus</b> é um véu contínuo, e não riscos separados; procure um halo em volta do sol.</li>
<li><b>Cirrocumulus</b> mostra grãos ou ondulações minúsculas, não fibras.</li>
<li><b>Altostratus</b> é mais cinza e mais baixo, e escurece o sol em vez de deixá-lo brilhar com nitidez.</li>
</ul>
<h2>Quando e onde ver</h2>
<p>O cirrus aparece em todas as estações e climas, dos trópicos às regiões polares, onde pode se formar mais baixo porque o ar é mais frio. É comum à frente de sistemas meteorológicos e na direção para onde o vento leva o topo de tempestades.</p>
<h2>Dicas de foto</h2>
<p>O cirrus é tênue, então exponha para o céu, não para o chão, e use um filtro polarizador ou a borda de um céu azul para aumentar o contraste. O nascer e o pôr do sol dão as cores mais bonitas. Se você não tem certeza se está vendo cirrus, cirrostratus ou um rastro de avião antigo, tire uma foto no Cloud Identifier: o app diz o tipo e explica o tempo que ele costuma trazer.</p>""",
     faq=[("O que as nuvens cirrus indicam sobre o tempo?", "Cirrus espalhados costumam indicar tempo bom por enquanto. Cirrus que aumentam e engrossam até virar um véu podem anunciar uma frente quente e chuva ou neve em cerca de um dia."),
          ("Qual a altura das nuvens cirrus?", "Normalmente cerca de 5 a 13 km (16.500 a 43.000 pés) em latitudes médias, mais alto nos trópicos e mais baixo perto dos polos."),
          ("Por que as nuvens cirrus parecem fios?", "São feitas de cristais de gelo que caem devagar e são esticados por ventos que mudam de velocidade e direção com a altura, o que forma riscos e ganchos."),
          ("Rabo de égua é a mesma coisa que cirrus?", "Sim. Rabo de égua é o nome popular do cirrus uncinus, a espécie com pontas em gancho ou em forma de vírgula.")],
     related=["cirrostratus", "contrails", "clouds-and-weather-forecast"]),

dict(key="cirrocumulus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/cirrocumulus/",
     title="Nuvem cirrocumulus: céu encarneirado, significado e como identificar",
     desc="Cirrocumulus forma um céu de escamas com ondulações brancas minúsculas lá no alto. Como identificar, diferenciar do altocumulus e o que significa para o tempo.",
     h1="Nuvens cirrocumulus",
     intro="Cirrocumulus é uma camada alta e fina de nuvenzinhas brancas minúsculas, organizadas em ondulações ou grãos: o clássico céu de escamas de peixe. É um dos tipos menos comuns e raramente dura muito.",
     facts=[("Abreviatura", "Cc"), ("Altitude", "Alta: cerca de 5–12 km (16.500–40.000 pés)"),
            ("Composição", "Principalmente cristais de gelo, às vezes gotículas super-resfriadas"),
            ("Aparência", "Grãos ou ondulações brancas minúsculas, sem sombra"),
            ("Precipitação", "Nenhuma"), ("Tempo", "Bom; pode indicar aumento de umidade em altitude")],
     body="""<h2>Como reconhecer cirrocumulus</h2>
<p>Cirrocumulus junta “cirrus” (alto, de gelo) e “cumulus” (amontoado). Aparece como uma lâmina fina ou uma mancha feita de <b>nuvenzinhas muito pequenas</b>: grãos, ondulações ou tufos arredondados minúsculos, muitas vezes em fileiras regulares. O que importa é o tamanho e a sombra. Cada elemento é minúsculo, e o cirrocumulus <b>não tem sombreado cinza</b> na parte de baixo; é branco ou claro por igual.</p>
<ol class="checks">
<li><b>Teste do tamanho:</b> estique o braço. Cada nuvenzinha deve ser mais estreita que o seu dedo mindinho. Se os elementos têm de um a três dedos de largura, provavelmente é altocumulus.</li>
<li><b>Sombra:</b> o cirrocumulus é todo branco. O altocumulus geralmente tem partes mais escuras.</li>
<li><b>Textura:</b> muitas vezes lembra escamas de peixe, ondulações na areia ou um favo de mel fino.</li>
</ol>
<h2>Espécies e variedades</h2>
<p>Entre as espécies comuns estão <b>stratiformis</b> (uma lâmina extensa), <b>lenticularis</b> (formas lisas de lente, geralmente perto de montanhas), <b>castellanus</b> (pequenas torres) e <b>floccus</b> (pequenos tufos irregulares). A variedade <b>undulatus</b> mostra ondas paralelas, e <b>lacunosus</b> é uma rede de pequenos buracos redondos. Às vezes aparece iridescência, cores pastel perto do sol, porque as nuvenzinhas podem conter gotículas pequenas e de tamanho parecido.</p>
<h2>Por que dura pouco</h2>
<p>O cirrocumulus costuma se formar quando uma camada fina de ar alto e úmido fica levemente instável e se revira em células minúsculas. As gotículas super-resfriadas tendem a congelar rápido, e a nuvem então vira cirrus ou cirrostratus. Por isso o céu de escamas às vezes dura pouco antes de se desfazer num véu ou em riscos.</p>
<h2>Cirrocumulus e o tempo</h2>
<p>Sozinho, o cirrocumulus não produz chuva. Ele mostra que há umidade e alguma instabilidade lá no alto. Quando aparece junto com cirrus e cirrostratus que se espalham, pode fazer parte do escudo de nuvens altas à frente de uma frente quente, e o tempo pode ficar instável em um dia. O “céu de escamas” dos ditados populares pode ser cirrocumulus ou altocumulus; trate como uma pista e confira a previsão.</p>
<h2>Nuvens parecidas</h2>
<div class="table-scroll"><table>
<tr><th>Nuvem</th><th>Tamanho do elemento</th><th>Sombra</th><th>Altura</th></tr>
<tr><td>Cirrocumulus</td><td>Menor que o dedo mindinho</td><td>Nenhuma</td><td>Alta</td></tr>
<tr><td>Altocumulus</td><td>Cerca de 1–3 dedos</td><td>Geralmente algum cinza</td><td>Média</td></tr>
<tr><td>Stratocumulus</td><td>Maior que um punho</td><td>Cinza, muitas vezes escuro</td><td>Baixa</td></tr>
</table></div>
<p>O cirrus tem fios fibrosos em vez de grãos, e o cirrostratus é um véu liso sem elementos visíveis.</p>
<h2>Quando e onde ver</h2>
<p>O cirrocumulus ocorre no mundo todo e em todas as estações, mas é menos comum que o cirrus ou o altocumulus e geralmente cobre só parte do céu. Procure nas bordas de lâminas de nuvens altas, muitas vezes misturado com cirrus ou cirrostratus, e olhe de novo depois de alguns minutos, porque o desenho muda rápido.</p>
<h2>Dicas de foto</h2>
<p>Use zoom ou recorte para mostrar o desenho fino e inclua uma borda iluminada pelo sol ou uma nuvem mais baixa como escala. O sol baixo do amanhecer e do entardecer realça a textura. Se estiver em dúvida entre cirrocumulus e altocumulus, uma foto no Cloud Identifier mostra o tipo, a altitude típica e o que ele sugere.</p>""",
     faq=[("O que é céu encarneirado ou de escamas?", "Um céu cheio de nuvenzinhas pequenas e organizadas que lembram escamas de peixe ou lã de carneiro. Geralmente é cirrocumulus ou altocumulus."),
          ("Cirrocumulus significa que vai chover?", "Não sozinho. Ele pode fazer parte da sequência de nuvens à frente de uma frente quente, então vale observar se as nuvens altas continuam engrossando."),
          ("Como diferenciar cirrocumulus de altocumulus?", "Os elementos do cirrocumulus são minúsculos (mais estreitos que um dedo com o braço esticado) e não têm sombra. Os do altocumulus são maiores e geralmente em parte cinza.")],
     related=["altocumulus", "cirrus", "how-to-identify-clouds"]),

dict(key="cirrostratus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/cirrostratus/",
     title="Nuvem cirrostratus: halo em volta do sol e o que significa",
     desc="Cirrostratus é um véu fino e leitoso de nuvem de gelo que forma halos em volta do sol e da lua. Como identificar e por que muitas vezes vem antes de chuva.",
     h1="Nuvens cirrostratus",
     intro="Cirrostratus é um véu transparente e esbranquiçado de nuvem de gelo que pode cobrir o céu inteiro. Seu sinal mais conhecido é um anel de luz em volta do sol ou da lua, o halo de 22°.",
     facts=[("Abreviatura", "Cs"), ("Altitude", "Alta: cerca de 5–12 km (16.500–40.000 pés)"),
            ("Composição", "Cristais de gelo"), ("Aparência", "Véu fino, branco-leitoso, liso ou levemente fibroso"),
            ("Precipitação", "Nenhuma"), ("Tempo", "Muitas vezes 12–24 horas antes de uma frente quente")],
     body="""<h2>Como reconhecer cirrostratus</h2>
<p>O cirrostratus é tão fino que passa despercebido com facilidade. O céu só parece mais pálido e leitoso que um azul limpo, e o sol ainda projeta sombras. Procure estes sinais:</p>
<ul>
<li>Um <b>véu esbranquiçado</b> sobre parte do céu ou o céu inteiro, sem elementos individuais claros</li>
<li>O sol ou a lua bem visíveis, com contorno nítido</li>
<li>Um <b>halo</b>: anel de luz a cerca de 22° do sol ou da lua (mais ou menos a largura de uma mão aberta com o braço esticado)</li>
<li>Às vezes, fibras ou riscos finos dentro do véu</li>
</ul>
<p>O halo se forma quando a luz do sol é refratada por cristais de gelo hexagonais. Ver um é uma pista forte de que a nuvem é cirrostratus. Também podem aparecer parélios (pontos brilhantes dos dois lados do sol) e arcos, que vêm dos mesmos cristais.</p>
<h2>Espécies</h2>
<p><b>Cirrostratus fibratus</b> mostra um véu fibroso com estrias finas. <b>Cirrostratus nebulosus</b> é um véu liso e sem detalhes, às vezes tão tênue que só o halo o denuncia. As variedades <b>duplicatus</b> e <b>undulatus</b> descrevem lâminas em camadas ou onduladas.</p>
<h2>Cirrostratus e o tempo</h2>
<p>O cirrostratus é a etapa intermediária clássica da sequência de nuvens à frente de uma frente quente. Primeiro vêm cirrus espalhados, depois um véu de cirrostratus que se estende, depois um altostratus cinza que escurece o sol e, por fim, um nimbostratus baixo e espesso com chuva ou neve contínua. A sabedoria popular que liga o anel em volta do sol ou da lua à chuva vem daí: nesse padrão, o halo muitas vezes aparece cerca de 12 a 24 horas antes da precipitação. Mas muitos halos não são seguidos de chuva, principalmente se o véu não engrossa. Observe a tendência e confira a previsão oficial.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Altostratus</b> é mais cinza e mais espesso; o sol parece atrás de um vidro fosco, sem contorno nítido, e não há halo.</li>
<li><b>Cirrus</b> é feito de fios separados com céu azul entre eles.</li>
<li><b>Névoa seca ou fumaça</b> também deixam o céu esbranquiçado, mas não formam halo e muitas vezes parecem amarronzadas ou amareladas perto do horizonte.</li>
</ul>
<h2>Como procurar um halo</h2>
<p>Fique na sombra de um prédio para esconder o sol e olhe em volta dele. Um anel tênue mais ou menos à distância de uma mão aberta, avermelhado por dentro, confirma nuvem de gelo. À noite, um halo em volta de uma lua brilhante funciona do mesmo jeito.</p>
<h2>Quando e onde ver</h2>
<p>O cirrostratus ocorre no mundo todo em todas as estações. Em latitudes médias, é visto com mais frequência à frente de sistemas frontais. Também pode se espalhar a partir das bigornas de grandes tempestades.</p>
<h2>Dicas de foto</h2>
<p>Para fotografar um halo, tape o sol com um prédio, uma árvore ou a mão e use uma lente grande-angular; um halo de 22° é maior do que a maioria das pessoas imagina. Não olhe diretamente para o sol. Uma foto do véu no Cloud Identifier diz se é cirrostratus ou o altostratus mais espesso, e você pode fazer perguntas sobre o halo no chat.</p>""",
     faq=[("O que significa um halo em volta do sol?", "Significa que há uma nuvem fina de gelo, geralmente cirrostratus. Ele costuma aparecer à frente de uma frente quente, então chuva ou neve podem vir em até um dia, mas nem sempre."),
          ("Como diferenciar cirrostratus de altostratus?", "Através do cirrostratus o sol fica nítido e projeta sombras, muitas vezes com halo. Através do altostratus o sol fica fraco e borrado, sem halo."),
          ("Cirrostratus produz chuva?", "Não. É fino e alto demais. Qualquer chuva vem depois, de nuvens mais baixas e espessas, se uma frente chegar.")],
     related=["cirrus", "altostratus", "clouds-and-weather-forecast"]),

dict(key="altocumulus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/altocumulus/",
     title="Nuvem altocumulus: como identificar e o que significa",
     desc="Altocumulus são nuvens médias em manchas de nuvenzinhas arredondadas, brancas e cinza. Aprenda a identificar o altocumulus, suas espécies e o que indica do tempo.",
     h1="Nuvens altocumulus",
     intro="Altocumulus é uma nuvem de nível médio formada por manchas arredondadas, rolos ou ondulações, brancas com sombreado cinza. É uma das nuvens mais comuns e mais fotogênicas, principalmente no nascer e no pôr do sol.",
     facts=[("Abreviatura", "Ac"), ("Altitude", "Média: cerca de 2–7 km (6.500–23.000 pés)"),
            ("Composição", "Principalmente gotículas de água, muitas vezes super-resfriadas"),
            ("Aparência", "Nuvenzinhas arredondadas, rolos ou ondas em manchas ou lâminas"),
            ("Precipitação", "Raramente; às vezes virga"), ("Tempo", "Geralmente bom; castellanus pode anunciar trovoadas mais tarde")],
     body="""<h2>Como reconhecer altocumulus</h2>
<p>O altocumulus (“amontoado alto”, embora seja uma nuvem média) forma camadas ou manchas feitas de muitos elementos distintos: massas arredondadas, rolos, flocos ou ondas. Geralmente são brancos com algum <b>sombreado cinza</b> e muitas vezes alinhados em fileiras ou faixas.</p>
<ol class="checks">
<li><b>Tamanho:</b> com o braço esticado, a maioria dos elementos tem de um a três dedos de largura. Menor indica cirrocumulus; maior indica stratocumulus.</li>
<li><b>Sombra:</b> parte de cada nuvenzinha é cinza, ao contrário do cirrocumulus, todo branco.</li>
<li><b>Espaços:</b> céu azul ou nuvens mais altas costumam aparecer entre os elementos.</li>
<li><b>Cor no crepúsculo:</b> o altocumulus fica laranja e rosa de forma espetacular no nascer e no pôr do sol.</li>
</ol>
<h2>Espécies e variedades</h2>
<ul>
<li><b>Altocumulus stratiformis:</b> uma lâmina ampla de nuvenzinhas, a forma mais comum.</li>
<li><b>Altocumulus lenticularis:</b> formas lisas de lente ou amêndoa, criadas por ondas no ar sobre montanhas. Veja nuvens lenticulares.</li>
<li><b>Altocumulus castellanus:</b> pequenas torres que sobem de uma base comum. Numa manhã quente e úmida, mostra ar instável em níveis médios e pode ser um primeiro sinal de trovoadas à tarde.</li>
<li><b>Altocumulus floccus:</b> tufos irregulares, muitas vezes com virga pendurada embaixo.</li>
<li>As variedades incluem <b>undulatus</b> (ondas), <b>radiatus</b> (fileiras), <b>lacunosus</b> (buracos) e <b>translucidus</b>/<b>opacus</b> (fino ou espesso).</li>
</ul>
<p>Uma <b>coroa</b>, anéis coloridos bem perto do sol ou da lua, e a <b>iridescência</b> são comuns no altocumulus fino, porque suas gotículas são pequenas e de tamanho parecido.</p>
<h2>Altocumulus e o tempo</h2>
<p>A maioria dos céus de altocumulus vem com tempo estável, ou variável mas seco. Alguns padrões merecem atenção. Altocumulus que engrossa e se funde numa camada cinza pode fazer parte de uma frente que se aproxima. Castellanus ou floccus numa manhã quente de verão sugerem atmosfera instável, e trovoadas podem se formar mais tarde. Altocumulus lenticular indica ventos fortes em altitude sobre morros ou montanhas. Como sempre, são pistas, não previsão.</p>
<h2>Nuvens parecidas</h2>
<div class="table-scroll"><table>
<tr><th>Nuvem</th><th>Altura</th><th>Tamanho do elemento com o braço esticado</th></tr>
<tr><td>Cirrocumulus</td><td>Alta</td><td>Menor que o dedo mindinho, sem sombra</td></tr>
<tr><td>Altocumulus</td><td>Média</td><td>Cerca de 1–3 dedos, com alguma sombra</td></tr>
<tr><td>Stratocumulus</td><td>Baixa</td><td>Do tamanho de um punho ou maior, cinza</td></tr>
</table></div>
<p>Os exemplos deste site incluem um resultado real de Altocumulus fotografado no pôr do sol, com a descrição do app sobre tipo, tempo e altitude.</p>
<h2>Quando e onde ver</h2>
<p>O altocumulus é comum em todas as estações e climas. Em latitudes médias, aparece muito no tempo variável entre frentes, em manhãs de verão antes de trovoadas e a sotavento de montanhas, como nuvens lenticulares. Pode ocorrer junto com quase qualquer outro tipo de nuvem, então procure a camada de manchas arredondadas em altura média, acima de cumulus ou stratocumulus baixos e abaixo dos fios de cirrus. Como é feito de gotículas pequenas, muitas vezes produz as cores mais intensas de todas as nuvens no nascer e no pôr do sol.</p>
<h2>Dicas de foto</h2>
<p>As melhores fotos de altocumulus são feitas nos 20 minutos em volta do nascer e do pôr do sol, quando a parte de baixo está iluminada. Use grande-angular para mostrar o desenho pelo céu e inclua o horizonte como escala. O Cloud Identifier separa o altocumulus das nuvens parecidas com uma única foto.</p>""",
     faq=[("Que tempo as nuvens altocumulus trazem?", "Geralmente tempo bom ou variável. Altocumulus que engrossa pode vir antes de uma frente, e o castellanus em torres numa manhã quente pode significar trovoadas mais tarde."),
          ("Qual a altura das nuvens altocumulus?", "Cerca de 2 a 7 km (6.500 a 23.000 pés), conforme a latitude e a estação."),
          ("Qual a diferença entre altocumulus e cirrocumulus?", "O altocumulus é mais baixo e suas nuvenzinhas são maiores (um a três dedos com o braço esticado) e em parte cinza. O cirrocumulus é mais alto, com grãos brancos minúsculos.")],
     related=["cirrocumulus", "stratocumulus", "lenticular"]),

dict(key="altostratus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/altostratus/",
     title="Nuvem altostratus: céu cinza, sol apagado e chuva a caminho",
     desc="Altostratus é uma lâmina cinza de nível médio que deixa o sol como se estivesse atrás de vidro fosco. Como identificar e por que muitas vezes vem antes da chuva.",
     h1="Nuvens altostratus",
     intro="Altostratus é uma lâmina de nuvem cinza ou azulada que cobre boa parte do céu ou ele todo, e através dela o sol parece estar atrás de um vidro fosco. Geralmente é sinal de que um sistema meteorológico está chegando.",
     facts=[("Abreviatura", "As"), ("Altitude", "Média: base a cerca de 2–7 km (6.500–23.000 pés), muitas vezes com vários km de espessura"),
            ("Composição", "Gotículas de água e cristais de gelo"), ("Aparência", "Lâmina cinza ou azulada uniforme; sol apagado"),
            ("Precipitação", "Chuva ou neve fraca possível, muitas vezes virga"), ("Tempo", "Frequentemente antecede chuva ou neve contínua")],
     body="""<h2>Como reconhecer altostratus</h2>
<p>O altostratus é uma das nuvens menos dramáticas, mas uma das mais úteis para ler o tempo. É uma <b>camada cinza ou cinza-azulada sem detalhes</b> que pode se estender até o horizonte. O teste principal é o sol:</p>
<ul>
<li>O sol ou a lua aparecem só como um <b>disco fraco e borrado</b>, como se vistos através de vidro fosco.</li>
<li>Os objetos no chão <b>não projetam sombras nítidas</b>.</li>
<li><b>Não há halo</b>; o halo precisa do véu de gelo mais fino do cirrostratus.</li>
<li>As partes mais espessas podem esconder o sol por completo.</li>
</ul>
<h2>Variedades</h2>
<p>O altostratus não tem espécies, só variedades: <b>translucidus</b> (fino o bastante para mostrar o sol), <b>opacus</b> (espesso o bastante para escondê-lo), <b>duplicatus</b> (mais de uma camada), <b>undulatus</b> (ondulado) e <b>radiatus</b> (em faixas). Muitas vezes apresenta <b>virga</b> (precipitação que evapora antes de chegar ao solo) ou <b>mamma</b> na parte de baixo.</p>
<h2>Como se forma</h2>
<p>O altostratus se forma quando uma grande massa de ar sobe devagar sobre uma área extensa, normalmente ao longo de uma frente quente, onde o ar quente e úmido desliza por cima do ar mais frio. Como a subida é suave e ampla, a nuvem forma uma lâmina, e não montes. Muitas vezes nasce de um cirrostratus que engrossa e pode engrossar e baixar ainda mais até virar nimbostratus.</p>
<h2>Altostratus e o tempo</h2>
<p>De todas as nuvens médias, o altostratus é a mais ligada à chegada de precipitação. Na sequência clássica de frente quente, o céu passa de cirrus a cirrostratus (halo), depois a altostratus (sol apagado) e então a nimbostratus com chuva ou neve contínua, às vezes em poucas horas. Chuva ou neve fraca podem cair do próprio altostratus. Se você nota o sol sumindo atrás de um véu cinza que engrossa e a base da nuvem baixando, é uma boa hora para conferir a previsão. O altostratus também pode se formar da bigorna de uma tempestade que se espalha ou ficar para trás depois de uma frente sem produzir muita coisa.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Cirrostratus:</b> mais fino e mais branco, o sol fica nítido, há sombras, muitas vezes halo.</li>
<li><b>Nimbostratus:</b> mais escuro e mais baixo, com base irregular e precipitação contínua; o sol fica totalmente escondido.</li>
<li><b>Stratus:</b> mais baixo, muitas vezes esconde topos de morros e dá garoa em vez de chuva. Num dia de stratus baixo, a nuvem parece perto; o altostratus parece distante e uniforme.</li>
</ul>
<h2>Quando e onde ver</h2>
<p>Em latitudes médias, o altostratus é mais comum no outono, no inverno e na primavera, quando os sistemas frontais passam com mais frequência. Pode cobrir milhares de quilômetros quadrados, então, se o céu inteiro fica uniformemente cinza em poucas horas, o altostratus é um bom candidato.</p>
<h2>Dicas de foto</h2>
<p>Sozinho, o altostratus é difícil de deixar interessante. Inclua o sol apagado (com cuidado, sem olhar fixo para ele) e algo no chão que mostre a luz fraca. Um time-lapse de um céu passando de cirrostratus a altostratus é ótimo para registrar uma frente chegando. Uma foto no Cloud Identifier diz se você está sob altostratus ou nimbostratus e o que esperar em seguida.</p>""",
     faq=[("Altostratus significa chuva?", "Muitas vezes, sim. Ele costuma vir algumas horas antes da chuva ou neve contínua de uma frente que se aproxima, e pode cair precipitação fraca dele mesmo."),
          ("Por que o sol parece borrado através do altostratus?", "A nuvem é espessa o bastante para espalhar a maior parte da luz, então o sol aparece como um disco fraco sem borda nítida, como atrás de vidro fosco."),
          ("Qual a diferença entre altostratus e nimbostratus?", "O nimbostratus é mais baixo, mais escuro e mais espesso, esconde o sol por completo e traz precipitação contínua. O altostratus ainda deixa o sol aparecer fracamente.")],
     related=["cirrostratus", "nimbostratus", "rain-clouds"]),
]

PAGES += [
dict(key="nimbostratus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/nimbostratus/",
     title="Nuvem nimbostratus: a nuvem cinza de chuva explicada",
     desc="Nimbostratus é a nuvem cinza-escura e espessa por trás de longos períodos de chuva ou neve. Como identificar, como difere do cumulonimbus e quanto tempo dura.",
     h1="Nuvens nimbostratus",
     intro="Nimbostratus é a camada cinza-escura e espessa que traz horas de chuva ou neve contínua. Quando ela está sobre você, o céu inteiro fica opaco e o sol some por completo.",
     facts=[("Abreviatura", "Ns"), ("Altitude", "Base geralmente baixa (abaixo de cerca de 2 km), topo muitas vezes a 3–6 km ou mais"),
            ("Composição", "Gotículas de água, gotas de chuva, flocos de neve e cristais de gelo"),
            ("Aparência", "Camada cinza-escura sem detalhes, com base irregular e difusa"),
            ("Precipitação", "Chuva ou neve contínua"), ("Tempo", "Longos períodos de precipitação constante")],
     body="""<h2>Como reconhecer nimbostratus</h2>
<p>O nimbostratus (“camada de chuva”) é a nuvem de livro dos dias chuvosos. Cobre o céu inteiro com uma camada <b>cinza-escura e uniforme</b>, espessa o bastante para esconder o sol por completo. Sua base é difusa, muitas vezes borrada pela chuva ou neve que cai, e fragmentos irregulares de nuvem baixa (chamados pannus, ou scud) costumam passar por baixo dela.</p>
<ol class="checks">
<li><b>Nada de sol:</b> não dá para saber onde o sol está.</li>
<li><b>Precipitação contínua:</b> chuva ou neve que cai sem parar, não em pancadas curtas.</li>
<li><b>Sem estrutura:</b> nada de torres, rolos ou manchas, só um cinza uniforme.</li>
<li><b>Luz fraca:</b> o dia parece sombrio, mesmo ao meio-dia.</li>
</ol>
<h2>Como se forma</h2>
<p>O nimbostratus se forma onde uma camada profunda de ar úmido sobe devagar sobre uma área grande, normalmente ao longo de uma frente quente ou no centro de um sistema de baixa pressão de latitudes médias. Em geral nasce de um altostratus que engrossa e baixa. Embora seja classificado como nuvem baixa ou média conforme a convenção, é espesso na vertical: pode se estender por vários quilômetros para cima, e por isso consegue produzir tanta precipitação.</p>
<h2>Nimbostratus e o tempo</h2>
<p>Sob o nimbostratus, espere <b>chuva ou neve constante e moderada</b>, que pode durar várias horas, às vezes quase o dia inteiro. Normalmente não vem acompanhada de raios, trovões ou granizo. Quando a frente passa, a chuva tende a parar, o céu pode abrir e o vento muitas vezes muda de direção. No inverno de regiões frias, o nimbostratus é responsável por muitas nevascas longas e, quando há uma camada quente em altitude, também pode trazer chuva congelante, então siga os avisos oficiais.</p>
<h2>Nimbostratus x cumulonimbus</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nimbostratus</th><th>Cumulonimbus</th></tr>
<tr><td>Forma</td><td>Camada plana, sem detalhes</td><td>Torre enorme, muitas vezes com bigorna</td></tr>
<tr><td>Precipitação</td><td>Constante, moderada, duradoura</td><td>Pancadas fortes e curtas</td></tr>
<tr><td>Trovão e granizo</td><td>Não é típico</td><td>Comuns</td></tr>
<tr><td>Duração</td><td>Horas</td><td>Geralmente menos de uma hora no mesmo lugar</td></tr>
</table></div>
<p>Às vezes há tempestades embutidas numa camada de nimbostratus, escondidas da vista. Se você ouvir trovão sob um céu cinza, trate como tempestade e procure abrigo.</p>
<h2>Outras nuvens parecidas</h2>
<ul>
<li><b>Altostratus</b> é mais fino e mais alto; o sol aparece fracamente através dele.</li>
<li><b>Stratus</b> também é cinza e baixo, mas mais fino, muitas vezes cinza-claro, e dá garoa em vez de chuva.</li>
<li><b>Stratocumulus</b> tem saliências e espaços visíveis.</li>
</ul>
<h2>Quando e onde ver</h2>
<p>O nimbostratus é mais comum em latitudes médias e altas, principalmente na metade mais fria do ano, quando os sistemas frontais são frequentes. Cobre áreas enormes de uma vez, muitas vezes centenas de quilômetros, e por isso um dia de chuva pode estar cinza em todo lugar por onde você passa.</p>
<h2>Dicas de foto</h2>
<p>No nimbostratus o que conta é o clima da cena, não a forma. Procure riscos de chuva contra um fundo mais escuro, nuvens baixas passando rápido ou reflexos em ruas molhadas. Proteja o celular da chuva. Se não tiver certeza se o céu cinza é nimbostratus ou altostratus, o Cloud Identifier diz com uma foto e explica o que esperar.</p>""",
     faq=[("Que tempo as nuvens nimbostratus trazem?", "Chuva ou neve contínua e constante, muitas vezes por várias horas, geralmente sem trovão nem granizo."),
          ("Nimbostratus é nuvem baixa ou média?", "A base costuma ser baixa, mas é uma nuvem espessa que atravessa os níveis médios. Algumas fontes a classificam como baixa, outras como média; a OMM a trata como gênero de nível médio com base que muitas vezes chega aos níveis baixos."),
          ("Nimbostratus pode produzir tempestades?", "Sozinho não, mas pode haver tempestades escondidas dentro de uma camada de nimbostratus. Se ouvir trovão, procure abrigo.")],
     related=["altostratus", "rain-clouds", "stratus"]),

dict(key="stratocumulus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/stratocumulus/",
     title="Nuvem stratocumulus: como identificar e o que significa",
     desc="Stratocumulus é a nuvem mais comum da Terra: saliências e rolos baixos, cinza ou brancos, com espaços. Como identificar, diferenciar do altocumulus e o que indica.",
     h1="Nuvens stratocumulus",
     intro="Stratocumulus é uma camada baixa de saliências, rolos ou manchas cinza e brancos, muitas vezes com céu azul entre eles. É o tipo de nuvem mais difundido da Terra, principalmente sobre os oceanos.",
     facts=[("Abreviatura", "Sc"), ("Altitude", "Baixa: base a cerca de 0,5–2 km (1.500–6.500 pés)"),
            ("Composição", "Gotículas de água"), ("Aparência", "Saliências, rolos ou manchas cinza-claros numa camada"),
            ("Precipitação", "Geralmente nenhuma; às vezes garoa, chuva fraca ou neve fraca"), ("Tempo", "Quase sempre seco, muitas vezes nublado; comum em tempo estável")],
     body="""<h2>Como reconhecer stratocumulus</h2>
<p>O stratocumulus (“amontoado em camada”) fica entre o stratus plano e o cumulus fofo. Forma uma camada ou manchas de <b>massas grandes e arredondadas ou rolos</b>, do branco ao cinza-escuro, geralmente unidos ou separados por espaços estreitos.</p>
<ul>
<li><b>Elementos grandes:</b> com o braço esticado, cada saliência é maior que três dedos, muitas vezes do tamanho de um punho ou mais.</li>
<li><b>Sombreado cinza:</b> partes da nuvem são cinza mais escuro, principalmente no meio de cada saliência.</li>
<li><b>Camada de topo plano:</b> ao contrário do cumulus, os elementos não crescem em torres; os topos ficam todos mais ou menos na mesma altura.</li>
<li><b>Espaços:</b> céu azul ou raios de sol podem aparecer entre os rolos.</li>
</ul>
<h2>Espécies e variedades</h2>
<p><b>Stratocumulus stratiformis</b> é uma lâmina extensa. <b>Lenticularis</b> forma lentes lisas em ar ondulado perto de morros. <b>Castellanus</b> mostra pequenas torres e pode crescer até virar cumulus. <b>Volutus</b> é uma nuvem em rolo, longa, baixa e horizontal. Entre as variedades estão <b>opacus</b> (espesso, esconde o sol), <b>translucidus</b> (fino), <b>perlucidus</b> (com espaços), <b>undulatus</b> e <b>radiatus</b>. Os exemplos deste site incluem um resultado real de Stratocumulus do app.</p>
<h2>Como se forma</h2>
<p>O stratocumulus costuma se formar quando uma camada de ar úmido fica presa sob uma inversão térmica, uma camada em que a temperatura aumenta com a altura e impede o ar de continuar subindo. Uma mistura suave abaixo da inversão cria o desenho em saliências. Também se forma quando cumulus se espalham no fim da tarde ou quando um stratus sobe e se desfaz durante o dia. Enormes lâminas de stratocumulus cobrem partes dos oceanos subtropicais, onde refletem a luz do sol e ajudam a resfriar o planeta.</p>
<h2>Stratocumulus e o tempo</h2>
<p>O stratocumulus geralmente significa tempo <b>seco, mas cinzento</b>. Sob alta pressão no outono e no inverno, pode durar dias. Se for espesso, pode dar garoa, chuva fraca ou neve fraca. Num dia de verão, stratocumulus que se quebra em cumulus separados sugere que o ar está esquentando e se misturando. Sozinho, não é uma nuvem de tempestade.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Altocumulus</b> parece semelhante, mas é mais alto e tem elementos menores (cerca de um a três dedos).</li>
<li>Os <b>cumulus</b> são separados, com topos em cúpula que crescem e bases planas.</li>
<li><b>Stratus</b> é uma camada cinza uniforme, sem saliências.</li>
<li><b>Nimbostratus</b> é mais escuro, sem detalhes, e traz chuva contínua.</li>
</ul>
<h2>Quando e onde ver</h2>
<p>O stratocumulus aparece em quase todo lugar e em todas as estações. É especialmente comum sobre oceanos e litorais, no inverno sob alta pressão e no fim da tarde, quando os cumulus do dia se espalham e achatam.</p>
<h2>Dicas de foto</h2>
<p>O stratocumulus fica mais bonito quando o sol rompe a camada e cria raios crepusculares, os feixes de luz que se abrem pelos espaços da nuvem. O sol baixo realça o relevo dos rolos. Em dúvida se é stratocumulus ou altocumulus? Tire uma foto no Cloud Identifier e pergunte no chat qual é a diferença.</p>""",
     faq=[("Nuvens stratocumulus trazem chuva?", "Geralmente não. Stratocumulus espesso pode dar garoa, chuva fraca ou neve fraca, mas não precipitação forte."),
          ("Por que o stratocumulus é tão comum?", "Ele se forma com facilidade sob inversões térmicas, que são muito comuns sobre os oceanos e sob alta pressão, por isso cobre grandes áreas do planeta."),
          ("Como diferenciar stratocumulus de altocumulus?", "O stratocumulus é mais baixo e suas saliências parecem maiores: mais de três dedos de largura com o braço esticado. Os elementos do altocumulus são menores.")],
     related=["altocumulus", "stratus", "cumulus"]),

dict(key="stratus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/stratus/",
     title="Nuvem stratus: camada cinza baixa, garoa e neblina",
     desc="Stratus é uma camada de nuvem cinza, baixa e uniforme, que pode esconder topos de morros e trazer garoa. Como identificar, a relação com a neblina e o que significa.",
     h1="Nuvens stratus",
     intro="Stratus é uma camada de nuvem plana, cinza e sem detalhes, perto do chão: a nuvem que esconde topos de morros e prédios altos numa manhã nublada. O nevoeiro é simplesmente um stratus que toca o solo.",
     facts=[("Abreviatura", "St"), ("Altitude", "Baixa: base desde perto da superfície até cerca de 0,5 km (1.500 pés)"),
            ("Composição", "Gotículas de água"), ("Aparência", "Camada cinza uniforme, às vezes fragmentos irregulares"),
            ("Precipitação", "Garoa, grãos de neve leves"), ("Tempo", "Nublado e úmido; muitas vezes abre quando o dia esquenta")],
     body="""<h2>Como reconhecer stratus</h2>
<p>O stratus (“camada”) é o mais baixo dos principais tipos de nuvem. Forma uma <b>lâmina cinza uniforme</b> com base bem regular, muito perto do chão. Procure:</p>
<ol class="checks">
<li><b>Base baixa:</b> prédios altos, torres ou topos de morros somem dentro da nuvem.</li>
<li><b>Sem estrutura:</b> nada de saliências, rolos ou espaços, só uma camada cinza plana.</li>
<li><b>Contorno do sol:</b> quando o stratus é fino, o contorno do sol aparece com nitidez através dele, mas sem halo.</li>
<li><b>Garoa:</b> gotinhas finas e minúsculas, em vez de gotas de chuva.</li>
</ol>
<h2>Espécies e variedades</h2>
<p><b>Stratus nebulosus</b> é a camada lisa e sem detalhes. <b>Stratus fractus</b> é formado por farrapos irregulares; quando passam sob nuvens de chuva, muitas vezes são chamados de scud. As variedades são <b>opacus</b>, <b>translucidus</b> e <b>undulatus</b>.</p>
<h2>Como se forma</h2>
<p>O stratus se forma quando o ar perto da superfície esfria até o ponto de orvalho sem muito movimento vertical. Causas comuns:</p>
<ul>
<li><b>Nevoeiro que sobe:</b> numa manhã calma, o nevoeiro esquenta por baixo e sobe, virando uma camada de stratus.</li>
<li><b>Advecção:</b> ar úmido passando sobre mar frio ou terra fria, como em muitos litorais.</li>
<li><b>Ar subindo a encosta:</b> ar úmido empurrado suavemente encosta acima.</li>
<li><b>Resfriamento pela chuva:</b> stratus fractus se formando no ar úmido sob o nimbostratus.</li>
</ul>
<h2>Stratus e o tempo</h2>
<p>Stratus significa tempo <b>cinzento, úmido e muitas vezes fresco</b>, mas não chuva forte. Garoa, grãos de neve leves ou nada são o típico. O stratus da manhã costuma se dissipar entre o fim da manhã e o começo da tarde, quando o sol esquenta o chão, quebrando-se primeiro em stratocumulus ou cumulus. No litoral, o stratus pode durar o dia todo, principalmente no fim da primavera e no começo do verão. O stratus baixo é importante para a aviação, porque pode reduzir a visibilidade e o teto de nuvens a níveis muito baixos.</p>
<h2>Stratus x nevoeiro</h2>
<p>Nevoeiro e stratus são o mesmo tipo de nuvem. A única diferença é onde fica a base: se a nuvem toca o chão e a visibilidade cai abaixo de 1 km, é nevoeiro; se a base está acima do chão, é stratus. Subindo um morro de carro para dentro de uma nuvem baixa, você passa do stratus sobre a cabeça para o nevoeiro em volta.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Nimbostratus</b> é mais escuro, mais espesso e traz chuva ou neve contínua.</li>
<li><b>Altostratus</b> é mais alto, parece mais distante e deixa o sol borrado.</li>
<li><b>Stratocumulus</b> tem saliências e espaços visíveis.</li>
</ul>
<h2>Quando e onde ver</h2>
<p>O stratus é comum em litorais com mar frio, em vales depois de noites de nevoeiro e em regiões de serra com ar úmido. Aparece muito em manhãs de outono e inverno e na “camada marinha” de áreas costeiras no fim da primavera e no começo do verão.</p>
<h2>Dicas de foto</h2>
<p>O stratus impressiona mais quando envolve morros, pontes ou arranha-céus. Do alto de um morro acima da camada, você pode ver um “mar de nuvens”. Em dias cinza e uniformes, aposte em silhuetas e luz suave. Uma foto no Cloud Identifier separa o stratus do altostratus e do nimbostratus e diz o que esperar.</p>""",
     faq=[("Stratus significa chuva?", "O stratus dá no máximo garoa, não chuva de verdade. A chuva contínua vem do nimbostratus, mais espesso."),
          ("Nevoeiro é uma nuvem stratus?", "Sim. O nevoeiro é uma nuvem do tipo stratus com a base no chão. Quando o nevoeiro sobe, muitas vezes vira uma camada baixa de stratus."),
          ("Quando o stratus some?", "No interior, o stratus da manhã costuma se dissipar entre o fim da manhã e o começo da tarde, quando o chão esquenta. No litoral, pode durar o dia todo.")],
     related=["fog", "nimbostratus", "stratocumulus"]),

dict(key="cumulus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/cumulus/",
     title="Nuvem cúmulo (cumulus): as nuvens de algodão do tempo bom",
     desc="Cumulus são as nuvens brancas e fofas de base plana. Veja como o cúmulo se forma, suas espécies de humilis a congestus e quando ele vira tempestade.",
     h1="Nuvens cumulus (cúmulos)",
     intro="Cumulus são as clássicas nuvens brancas e fofas, de base cinza e plana e topo arredondado como uma couve-flor. As pequenas indicam tempo bom; as altas, que crescem, podem virar pancadas de chuva e trovoadas.",
     facts=[("Abreviatura", "Cu"), ("Altitude", "Base baixa, cerca de 0,5–2 km (1.500–6.500 pés); topos de 1 a mais de 6 km"),
            ("Composição", "Gotículas de água (gelo no topo das mais altas)"),
            ("Aparência", "Montes brancos separados, de base plana e topo em cúpula"),
            ("Precipitação", "Nenhuma nos cumulus pequenos; pancadas nos congestus"), ("Tempo", "Bom; crescimento vertical pode significar pancadas mais tarde")],
     body="""<h2>Como reconhecer cumulus</h2>
<p>O cumulus (“monte”) é a nuvem que as crianças desenham. É uma <b>nuvem isolada e densa, de contornos nítidos</b>, que cresce para cima em montes, cúpulas ou torres. Onde o sol bate, é branco-brilhante; sua <b>base é bem plana e mais escura</b>. Num dia típico, todas as bases ficam mais ou menos na mesma altura, como se estivessem apoiadas numa prateleira invisível.</p>
<h2>Como o cumulus se forma</h2>
<p>Quando o sol esquenta o chão, bolhas de ar quente (térmicas) sobem. Ao subir, esfriam e, a uma certa altura, o vapor d’água se condensa em gotículas, o que marca a base plana. Essa altura, o nível de condensação por levantamento, pode ser estimada pela temperatura e pelo ponto de orvalho; experimente a calculadora de base das nuvens. O cumulus costuma aparecer no fim da manhã, cresce ao longo da tarde e se desfaz à noitinha, quando o aquecimento para.</p>
<h2>Espécies: do tempo bom às pancadas</h2>
<div class="table-scroll"><table>
<tr><th>Espécie</th><th>Aparência</th><th>Tempo</th></tr>
<tr><td>Cumulus humilis</td><td>Pequeno, achatado, mais largo que alto</td><td>Tempo bom</td></tr>
<tr><td>Cumulus mediocris</td><td>Altura moderada, mais ou menos tão alto quanto largo</td><td>Geralmente bom</td></tr>
<tr><td>Cumulus congestus</td><td>Torres altas, como couve-flor</td><td>Pancadas possíveis; pode virar cumulonimbus</td></tr>
<tr><td>Cumulus fractus</td><td>Fragmentos irregulares e rasgados</td><td>Nuvem se formando ou se desfazendo, ou scud sob a chuva</td></tr>
</table></div>
<p>Entre as variedades está <b>radiatus</b> (alinhado em fileiras chamadas ruas de nuvens). Entre as características estão o <b>pileus</b> (um capuz liso sobre um topo que cresce rápido) e o <b>arcus</b> (uma prateleira na base quando o cumulus vira tempestade).</p>
<h2>Cumulus e o tempo</h2>
<p>Cumulus humilis pequenos e espalhados num dia de sol são sinal de tempo bom: o ar está se misturando, mas uma camada estável acima impede as nuvens de crescer. O segredo é observar o <b>crescimento vertical</b>. Se perto do meio-dia as nuvens estão mais altas que largas, com topos duros, nítidos, como couve-flor (congestus), podem se formar pancadas. Se os topos começam a parecer fibrosos e se espalham numa bigorna, a nuvem virou cumulonimbus, e trovões, raios, chuva forte ou granizo são possíveis. Ouviu trovão, entre em um lugar fechado.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Stratocumulus</b> forma uma camada de saliências unidas de topo plano, não cúpulas separadas.</li>
<li><b>Altocumulus</b> é mais alto, com elementos bem menores.</li>
<li><b>Cumulonimbus</b> é um cumulus que cresceu até virar uma tempestade completa, com topo fibroso ou em bigorna.</li>
</ul>
<h2>Quando e onde ver</h2>
<p>O cumulus é mais comum sobre a terra em dias quentes e ensolarados de primavera e verão, e sobre mares quentes em qualquer época. No litoral, o cumulus muitas vezes se forma no interior durante o dia enquanto a praia fica limpa, graças à brisa marítima.</p>
<h2>Dicas de foto</h2>
<p>Fotografe o cumulus com o sol às suas costas para ter topos branco-brilhantes contra um azul profundo, ou use um polarizador. Um time-lapse mostra como eles crescem e se desfazem. Os exemplos deste site incluem um resultado real de Cumulus do Cloud Identifier; tire sua própria foto e pergunte no chat se as nuvens parecem prestes a crescer.</p>""",
     faq=[("O que as nuvens cumulus significam?", "Cumulus pequenos e achatados indicam tempo bom. Cumulus altos e em crescimento (congestus) podem trazer pancadas e virar trovoadas mais tarde."),
          ("Por que as nuvens cumulus têm a base plana?", "O ar que sobe atinge o nível de condensação mais ou menos na mesma altura em toda a área, então a nuvem se forma dali para cima e as bases ficam alinhadas."),
          ("Qual a altura das nuvens cumulus?", "A base costuma ficar a cerca de 0,5 a 2 km do chão; os pequenos têm algumas centenas de metros de espessura, enquanto o congestus pode chegar a 6 km ou mais."),
          ("Nuvens cumulus produzem chuva?", "Os cumulus pequenos de tempo bom não. O cumulus congestus pode dar pancadas, e o cumulus que vira cumulonimbus traz chuva forte e trovões.")],
     related=["cumulonimbus", "stratocumulus", "pileus"]),

dict(key="cumulonimbus", kind="k1", lang="pt", path="/pt/tipos-de-nuvens/cumulonimbus/",
     title="Nuvem cumulonimbus: nuvem de tempestade, bigorna e segurança",
     desc="Cumulonimbus é a nuvem de tempestade: uma torre com topo em bigorna que traz raios, chuva forte, granizo e rajadas. Como identificar e como se proteger.",
     h1="Nuvens cumulonimbus",
     intro="O cumulonimbus é o rei das nuvens: uma massa gigantesca que pode ir de perto do chão até o topo da troposfera. É a única nuvem que produz raios e trovões e pode trazer chuva forte, granizo e ventos destrutivos.",
     facts=[("Abreviatura", "Cb"), ("Altitude", "Base baixa (muitas vezes 0,5–2 km); topo geralmente a 10–15 km ou mais"),
            ("Composição", "Gotículas de água embaixo, cristais de gelo na parte de cima"),
            ("Aparência", "Torre enorme, muitas vezes com topo plano em bigorna que se espalha"),
            ("Precipitação", "Pancadas fortes, granizo, às vezes neve ou graupel"), ("Tempo", "Trovoadas; procure abrigo")],
     body="""<h2>Como reconhecer cumulonimbus</h2>
<p>O cumulonimbus (“nuvem de chuva amontoada”) é um cumulus que cresceu tanto que o topo congelou. De longe parece uma <b>montanha de nuvem</b>, com base escura, muitas vezes irregular, e parte de cima que fica fibrosa e se espalha. Quando o topo bate na camada estável da tropopausa, achata e forma a famosa <b>bigorna</b>.</p>
<ol class="checks">
<li><b>Tamanho:</b> muito mais alto que as outras nuvens, muitas vezes ocupando boa parte do céu.</li>
<li><b>Topo:</b> liso, fibroso ou em bigorna, não nítido como um cumulus em crescimento.</li>
<li><b>Base:</b> escura e muitas vezes com cortinas de chuva, nuvem prateleira ou uma área rebaixada.</li>
<li><b>Trovão ou raio:</b> se você ouve trovão, há um cumulonimbus por perto.</li>
</ol>
<h2>Espécies e características</h2>
<p><b>Cumulonimbus calvus</b> tem o topo começando a perder a forma nítida de couve-flor. <b>Cumulonimbus capillatus</b> tem topo claramente fibroso e de gelo, muitas vezes com bigorna (<b>incus</b>). Muitas características estão ligadas ao cumulonimbus: <b>mamma</b> (bolsas sob a bigorna), <b>arcus</b> (nuvem prateleira), <b>pileus</b> (capuz), <b>praecipitatio</b> (cortinas de chuva), <b>virga</b>, <b>murus</b> (nuvem parede) e <b>tuba</b> (nuvem funil).</p>
<h2>Cumulonimbus e o tempo</h2>
<p>Um cumulonimbus pode produzir, muitas vezes em pouco tempo:</p>
<ul>
<li>Raios e trovões</li>
<li>Chuva muito forte e enxurradas repentinas</li>
<li>Granizo, às vezes grande</li>
<li>Rajadas fortes e súbitas (frente de rajada e downbursts), muitas vezes chegando antes da chuva</li>
<li>Em algumas regiões e condições, tornados</li>
</ul>
<p>Uma tempestade de célula única pode durar menos de uma hora num mesmo lugar, enquanto tempestades multicelulares organizadas, linhas de instabilidade e supercélulas podem durar muito mais e cobrir áreas grandes. O tempo costuma ficar mais fresco e com rajadas quando a tempestade chega.</p>
<h2>Segurança</h2>
<p>Se você vir um cumulonimbus se aproximando ou ouvir trovão, <b>entre em um lugar fechado ou num veículo de teto rígido</b>. Raios podem cair vários quilômetros à frente da chuva. Fique longe de campos abertos, topos de morros, água e árvores isoladas, e espere um tempo depois do último trovão antes de sair de novo. Siga sempre o serviço meteorológico do seu país e os avisos oficiais; a foto de uma nuvem nunca os substitui.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Cumulus congestus</b> tem topos duros, nítidos, como couve-flor. Quando o topo fica liso ou fibroso, virou cumulonimbus.</li>
<li><b>Nimbostratus</b> também chove, mas como camada plana com precipitação constante e geralmente sem trovão.</li>
</ul>
<h2>Quando e onde ver</h2>
<p>O cumulonimbus é mais comum em tardes quentes e úmidas de verão sobre a terra, nos trópicos o ano todo e ao longo de frentes frias em qualquer estação. A melhor vista é a uma distância de 30 a 100 km, de onde dá para ver a torre inteira e a bigorna.</p>
<h2>Dicas de foto</h2>
<p>Fotografe tempestades a uma distância segura, de preferência com a tempestade se afastando de você. Uma grande-angular pega a bigorna; um time-lapse mostra o crescimento explosivo. Nunca se coloque em perigo por uma foto. Depois, o Cloud Identifier pode confirmar se a sua foto mostra um cumulonimbus ou um cumulus alto, e você pode perguntar sobre as características que registrou.</p>""",
     faq=[("Que tempo uma nuvem cumulonimbus traz?", "Trovoadas: raios, chuva forte, rajadas de vento e às vezes granizo. Tempestades severas podem produzir ventos destrutivos, granizo grande, enxurradas ou tornados."),
          ("Por que o cumulonimbus tem bigorna?", "O ar que sobe chega a uma camada estável perto da tropopausa e não consegue mais subir, então se espalha para os lados, formando uma bigorna plana de gelo."),
          ("Qual a altura que um cumulonimbus pode atingir?", "Geralmente 10 a 15 km, e até cerca de 18 km ou mais em tempestades tropicais fortes."),
          ("A que distância de uma tempestade um raio pode cair?", "Raios podem cair a bem mais de 10 km da tempestade. Se você consegue ouvir o trovão, está perto o bastante para ser atingido; procure abrigo.")],
     related=["storm-clouds", "shelf-cloud", "mammatus"]),
]

# ---------------------------------------------------------------- k2: nuvens especiais
PAGES += [
dict(key="mammatus", kind="k2", lang="pt", path="/pt/nuvens-especiais/mammatus/",
     title="Nuvens mammatus: significado, formação e se são perigosas",
     desc="Nuvens mammatus são bolsas arredondadas penduradas sob uma nuvem, muitas vezes a bigorna de uma tempestade. O que significam, como se formam e se indicam perigo.",
     h1="Nuvens mammatus",
     intro="Mammatus são bolsas arredondadas que pendem da parte de baixo de uma nuvem, como uma caixa de ovos virada. Parecem ameaçadoras e muitas vezes aparecem perto de tempestades, mas em si não são perigosas.",
     facts=[("Nome oficial", "Mamma (uma característica suplementar)"), ("Aparece em", "Principalmente bigornas de cumulonimbus; também altocumulus, altostratus, cirrus, stratocumulus"),
            ("Aparência", "Bolsas lisas e arredondadas penduradas sob a base de uma nuvem"),
            ("Duração", "Geralmente 10–30 minutos por conjunto de bolsas"), ("Tempo", "Muitas vezes perto de tempestades ou logo depois delas")],
     body="""<h2>O que são nuvens mammatus</h2>
<p>Mammatus (oficialmente <b>mamma</b>, do latim “úbere” ou “seio”) não é um tipo de nuvem por si só. É uma <b>característica suplementar</b> na classificação da OMM: um desenho que aparece na parte de baixo de outra nuvem. As bolsas podem ser lisas ou irregulares, ter de algumas centenas de metros a mais de um quilômetro de largura e cobrir boa parte do céu.</p>
<h2>Como reconhecer</h2>
<ul>
<li>Saliências arredondadas e caídas, pendendo <b>para baixo</b> a partir da base de uma nuvem</li>
<li>Muitas vezes sob a <b>bigorna</b> que se espalha de um cumulonimbus, à frente ou atrás do núcleo da tempestade</li>
<li>Mais impressionantes quando iluminadas de lado pelo sol baixo, brilhando em laranja ou rosa</li>
</ul>
<h2>Como as mammatus se formam</h2>
<p>A maioria das nuvens se forma em ar que sobe. As mammatus se formam onde o ar com nuvem <b>desce</b>. Sob a bigorna de uma tempestade, o ar carregado de cristais de gelo e gotículas esfria à medida que as partículas evaporam e sublimam no ar mais seco abaixo. Esse ar frio e pesado afunda em bolsões, levando a nuvem para baixo e criando as bolsas. Os cientistas ainda discutem a combinação exata de processos, incluindo resfriamento por evaporação, afundamento de ar mais pesado e movimentos de onda, mas o ar que desce e esfria está no centro de tudo.</p>
<h2>O que as nuvens mammatus significam?</h2>
<p>Mammatus não são tempestades e não produzem tornados, granizo nem raios. Mas, como geralmente se formam nas bigornas de tempestades fortes, indicam que <b>uma grande tempestade está ou esteve por perto</b>. Podem aparecer antes de a tempestade chegar, quando a bigorna se espalha à frente dela, ou depois que ela passou. Se aparecerem mammatus e você também notar o céu escurecendo a oeste, ouvir trovão ou sentir rajadas de vento, trate como tempestade e procure abrigo. Se a tempestade claramente já se afastou, são só um espetáculo.</p>
<p>As mammatus também podem pender de altostratus, altocumulus, stratocumulus ou cirrus, e às vezes de nuvens de cinza vulcânica. Nesses casos costumam ser mais rasas e não têm relação com tempestades.</p>
<h2>Nuvens mammatus são perigosas?</h2>
<p>As bolsas em si são inofensivas. Para aviões, a região em volta pode ser turbulenta, um dos motivos pelos quais pilotos evitam bigornas de tempestades. Para quem está no chão, o risco vem da tempestade que as originou. Siga os avisos oficiais.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li><b>Asperitas</b> tem ondulações caóticas na base da nuvem, e não bolsas separadas penduradas.</li>
<li><b>Cumulus fractus ou scud</b> são fragmentos irregulares passando sob uma nuvem, não saliências lisas presas a ela.</li>
</ul>
<h2>Dicas de foto</h2>
<p>As melhores fotos de mammatus saem perto do pôr do sol, quando o sol baixo entra por baixo da bigorna e ilumina as bolsas de lado. Use grande-angular e inclua a paisagem como escala. Tire uma foto no Cloud Identifier para conferir de qual nuvem as mammatus estão penduradas e pergunte no chat o que isso diz sobre a tempestade.</p>""",
     faq=[("O que as nuvens mammatus significam?", "Geralmente que uma tempestade forte está ou esteve por perto, porque elas se formam quase sempre sob bigornas de cumulonimbus. Elas mesmas não são uma tempestade."),
          ("Nuvens mammatus são sinal de tornado?", "Não. Podem aparecer perto de tempestades severas que produzem tornados, mas não causam nem preveem tornados."),
          ("Quanto tempo duram as nuvens mammatus?", "Cada bolsa muda em minutos; um conjunto de mammatus costuma durar de 10 a 30 minutos.")],
     related=["cumulonimbus", "storm-clouds", "asperitas"]),

dict(key="lenticular", kind="k2", lang="pt", path="/pt/nuvens-especiais/nuvens-lenticulares/",
     title="Nuvens lenticulares: o que significam e como se formam",
     desc="Nuvens lenticulares são nuvens lisas em forma de lente ou disco voador, perto de montanhas. O que significam, como as ondas de montanha as formam e por que não se movem.",
     h1="Nuvens lenticulares",
     intro="Nuvens lenticulares são nuvens lisas, em forma de lente ou de pires, que ficam quase paradas, muitas vezes perto de montanhas. Às vezes são confundidas com óvnis e revelam ondas invisíveis no vento.",
     facts=[("Nome oficial", "Espécie lenticularis (Altocumulus, Cirrocumulus, Stratocumulus)"), ("Altitude", "Principalmente nível médio; também baixa ou alta"),
            ("Aparência", "Formas lisas de lente, amêndoa ou pires, às vezes empilhadas"),
            ("Onde se forma", "Ondas de montanha a sotavento de morros e cordilheiras"), ("Tempo", "Ventos fortes em altitude; turbulência; às vezes aumento de umidade")],
     body="""<h2>O que são nuvens lenticulares</h2>
<p>Na classificação da OMM, lenticular é uma <b>espécie</b> chamada lenticularis. Aparece principalmente como <b>altocumulus lenticularis</b> (o clássico “disco voador” de nível médio) e também como stratocumulus ou cirrocumulus lenticularis. O nome vem do latim <i>lenticula</i>, lentilha, por causa da forma de lente.</p>
<h2>Como reconhecer</h2>
<ul>
<li><b>Contornos muito lisos</b>, muitas vezes com bordas nítidas</li>
<li>Formas de lente, amêndoa, charuto ou pires, às vezes <b>empilhadas</b> como uma pilha de pratos</li>
<li>Elas <b>ficam no lugar</b> enquanto o vento passa através delas</li>
<li>Muitas vezes em fileiras a sotavento de uma cordilheira, ou cobrindo um pico</li>
<li>Cores iridescentes nas bordas são comuns</li>
</ul>
<h2>Como as nuvens lenticulares se formam</h2>
<p>Quando um vento forte e constante sopra sobre uma montanha ou um morro, o ar é empurrado para cima e depois desce do outro lado, criando uma série de ondas a sotavento, como as ondulações atrás de uma pedra num riacho. São as chamadas <b>ondas de montanha</b> ou ondas de sotavento. Onde o ar úmido sobe na crista de uma onda, ele esfria e se condensa em nuvem; onde desce de novo, a nuvem evapora. O ar continua se movendo, mas o desenho das ondas fica preso ao relevo, então a nuvem parece parada. Várias camadas úmidas em alturas diferentes formam uma pilha de lentes.</p>
<p>Uma nuvem assentada bem sobre um cume é chamada de <b>nuvem capuz</b>; as nuvens no padrão de ondas a sotavento são nuvens de onda. Sob ondas fortes, uma nuvem de <b>rotor</b> turbulenta pode se formar mais embaixo.</p>
<h2>O que as nuvens lenticulares significam?</h2>
<p>As nuvens lenticulares mostram que <b>ventos fortes</b> estão soprando sobre o relevo alto na altura delas e que o ar está estável, com uma camada úmida. Para quem está no vale, geralmente são inofensivas, mas podem significar:</p>
<ul>
<li><b>Turbulência</b> para aviões, principalmente sob as ondas, na zona do rotor. Pilotos de planador usam essas mesmas ondas para subir.</li>
<li><b>Vento forte</b> em cumes e cristas, importante para quem faz trilha ou escalada.</li>
<li>Em algumas regiões de montanha, aumento de umidade à frente de um sistema meteorológico. Lenticulares que engrossam e baixam podem indicar piora do tempo mais tarde, mas isso varia de região para região.</li>
</ul>
<h2>Onde ver</h2>
<p>Nuvens lenticulares são comuns perto de grandes montanhas e cordilheiras: as Montanhas Rochosas e a Sierra Nevada, os Andes, os Alpes, os Alpes do Sul da Nova Zelândia, vulcões como o Monte Fuji e o Monte Rainier, e também a sotavento de morros menores quando o vento está forte. Podem aparecer em qualquer época do ano.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li>O <b>altocumulus comum</b> é feito de muitas nuvenzinhas pequenas e anda com o vento.</li>
<li>O <b>pileus</b> é um capuz liso no topo de um cumulus em crescimento, sem ligação com montanha.</li>
<li><b>Rastros de condensação</b> são linhas longas e retas.</li>
</ul>
<h2>Dicas de foto</h2>
<p>A luz rasante do nascer e do pôr do sol realça as superfícies lisas e as cores. Inclua a montanha para mostrar como a nuvem está presa ao relevo. Um time-lapse mostra a nuvem parada enquanto as outras passam correndo. O Cloud Identifier pode confirmar uma nuvem lenticular e dizer a qual gênero ela pertence.</p>""",
     faq=[("O que as nuvens lenticulares significam?", "Mostram ventos fortes soprando sobre morros ou montanhas numa camada estável e úmida. Muitas vezes indicam turbulência em altitude e vento forte nas partes altas."),
          ("Por que as nuvens lenticulares não se movem?", "O ar passa através delas, mas a onda de montanha que as cria fica presa ao relevo, então a nuvem continua se formando do lado de onde vem o vento e evaporando do outro lado."),
          ("Nuvens lenticulares são perigosas?", "Não para quem está no chão, mas indicam turbulência para aviões e vento forte para quem está em cristas e cumes.")],
     related=["altocumulus", "pileus", "kelvin-helmholtz"]),

dict(key="shelf-cloud", kind="k2", lang="pt", path="/pt/nuvens-especiais/nuvem-prateleira/",
     title="Nuvem prateleira: o que significa e o que fazer ao ver uma",
     desc="A nuvem prateleira (arcus) é uma nuvem baixa em forma de cunha na dianteira de uma tempestade. O que significa, como difere da nuvem parede e dicas de segurança.",
     h1="Nuvem prateleira",
     intro="A nuvem prateleira é uma nuvem longa, baixa e em forma de cunha ao longo da borda dianteira de uma tempestade ou linha de instabilidade. Ela marca a frente de rajada, e ventos fortes e chuva pesada costumam vir em minutos.",
     facts=[("Nome oficial", "Arcus (uma característica suplementar)"), ("Aparece em", "Cumulonimbus, às vezes cumulus grandes"),
            ("Altitude", "Baixa, presa à base da tempestade"), ("Aparência", "Faixa escura, em camadas, em forma de cunha ou prateleira"),
            ("Tempo", "Rajadas súbitas, queda de temperatura, chuva forte, raios")],
     body="""<h2>O que é a nuvem prateleira</h2>
<p>Na classificação da OMM, a nuvem prateleira é um tipo de <b>arcus</b>, uma característica suplementar do cumulonimbus (e às vezes do cumulus). Ela se forma ao longo da <b>frente de rajada</b>, o limite onde o ar frio que sai de uma tempestade entra por baixo do ar quente e úmido à frente dela. O ar quente é levantado e se condensa numa prateleira longa e baixa que parece avançar na sua direção.</p>
<h2>Como reconhecer</h2>
<ol class="checks">
<li><b>Posição:</b> na borda dianteira da tempestade, à frente da chuva forte.</li>
<li><b>Forma:</b> uma cunha ou prateleira, lisa ou em camadas por cima, muitas vezes irregular e turbulenta por baixo.</li>
<li><b>Comprimento:</b> pode atravessar o horizonte inteiro ao longo de uma linha de instabilidade.</li>
<li><b>Cor:</b> de cinza-escuro a preto-azulado, às vezes com a superfície de cima mais clara e em camadas.</li>
</ol>
<h2>O que significa</h2>
<p>Uma nuvem prateleira significa que o ar frio que sai da tempestade está prestes a chegar até você. Quando ela passa por cima, espere <b>uma rajada de vento súbita</b>, às vezes forte o bastante para causar estragos, uma <b>queda de temperatura</b> perceptível e depois <b>chuva forte</b>, muitas vezes com raios e às vezes granizo. Avisos de tempestade severa costumam ser emitidos para linhas de instabilidade com nuvens prateleira impressionantes, porque seus ventos podem ser destrutivos.</p>
<h2>Segurança</h2>
<p>Se você vir uma nuvem prateleira se aproximando, <b>entre agora em um lugar fechado</b> ou num veículo de teto rígido. Prenda objetos soltos e afaste-se de árvores e da água. Não espere a chuva começar: as rajadas mais fortes muitas vezes chegam bem na frente de rajada, e raios podem cair antes da chuva. Siga o serviço meteorológico do seu país e os avisos oficiais.</p>
<h2>Nuvem prateleira x nuvem parede</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nuvem prateleira</th><th>Nuvem parede</th></tr>
<tr><td>Localização</td><td>Borda dianteira da tempestade</td><td>Sob a corrente ascendente principal, geralmente na parte de trás da área de chuva</td></tr>
<tr><td>Movimento do ar</td><td>Saída: ar fluindo para fora da tempestade</td><td>Entrada: ar fluindo para dentro da tempestade</td></tr>
<tr><td>Forma</td><td>Longa, em cunha, inclinada</td><td>Bloco isolado e rebaixado sob a base</td></tr>
<tr><td>Rotação</td><td>Geralmente sem rotação persistente</td><td>Pode girar; pode anteceder tornados</td></tr>
</table></div>
<p>Uma nuvem parede que gira é sinal de uma possível supercélula com tornado; a nuvem prateleira em geral não é, mas as duas pertencem a tempestades perigosas.</p>
<h2>Quando e onde ver</h2>
<p>Nuvens prateleira são mais comuns em tempestades e linhas de instabilidade da estação quente, muitas vezes ao longo de frentes frias, mas podem ocorrer onde quer que tempestades produzam saídas de ar fortes. Paisagens planas e o litoral dão a vista mais clara.</p>
<h2>Outras nuvens parecidas</h2>
<ul>
<li>A <b>nuvem rolo</b> (volutus) é um tubo de nuvem separado da base da tempestade, que parece rolar na horizontal.</li>
<li>O <b>stratocumulus baixo</b> pode parecer escuro, mas não está preso a uma tempestade nem vem acompanhado de trovão.</li>
</ul>
<h2>Dicas de foto</h2>
<p>A nuvem prateleira é uma das feições de tempestade mais fotografadas, mas se move rápido. Fotografe de um abrigo ou de um ponto seguro com rota de fuga, use grande-angular e saia antes que a frente de rajada chegue. Depois, uma foto no Cloud Identifier ajuda a confirmar o que você viu e a saber mais pelo chat.</p>""",
     faq=[("O que significa uma nuvem prateleira?", "Significa que a frente de rajada de uma tempestade está chegando: ventos fortes súbitos, queda de temperatura e chuva forte costumam vir em minutos."),
          ("Nuvem prateleira é um tornado?", "Não. A nuvem prateleira marca a saída de ar, não rotação. Mesmo assim pode vir com ventos retos destrutivos, então procure abrigo."),
          ("Qual a diferença entre nuvem prateleira e nuvem parede?", "A nuvem prateleira é uma cunha longa na borda dianteira da tempestade; a nuvem parede é um bloco rebaixado, às vezes girando, sob a corrente ascendente da tempestade.")],
     related=["cumulonimbus", "storm-clouds", "mammatus"]),

dict(key="contrails", kind="k2", lang="pt", path="/pt/nuvens-especiais/rastros-de-condensacao/",
     title="Rastros de condensação: por que aviões deixam rastros no céu",
     desc="Rastros de condensação são nuvens em linha formadas pelo escape de aviões em ar frio e úmido. Por que uns somem e outros se espalham, e o que dizem sobre o tempo.",
     h1="Rastros de condensação",
     intro="Rastros de condensação (contrails, em inglês) são nuvens em forma de linha que se formam atrás dos aviões. Se somem em segundos ou se espalham pelo céu, isso mostra quanta umidade há lá no alto.",
     facts=[("Nome oficial", "Cirrus homogenitus (nuvem induzida por aeronaves)"), ("Altitude", "Nível de cruzeiro, normalmente cerca de 8–12 km (26.000–40.000 pés)"),
            ("Composição", "Cristais de gelo"), ("Aparência", "Linhas brancas retas, às vezes se espalhando em lâminas"),
            ("Tempo", "Rastros persistentes que se espalham indicam ar úmido em altitude")],
     body="""<h2>O que são rastros de condensação</h2>
<p>Os motores dos aviões queimam combustível e liberam gases quentes e úmidos com vapor d’água e partículas minúsculas. Na altitude de cruzeiro o ar é extremamente frio, muitas vezes abaixo de cerca de −40 °C, então o vapor d’água se condensa e congela rapidamente sobre as partículas, formando um rastro de cristais de gelo. A edição de 2017 do Atlas Internacional de Nuvens da OMM classifica esses rastros como nuvens <b>homogenitus</b>, criadas pela atividade humana; um rastro persistente é um cirrus homogenitus.</p>
<h2>Por que alguns rastros somem e outros ficam</h2>
<ul>
<li><b>Rastros de curta duração</b> desaparecem em segundos ou em um minuto. O ar em volta está seco, então os cristais de gelo sublimam rápido.</li>
<li><b>Rastros persistentes</b> duram muitos minutos ou horas. O ar está perto da saturação em relação ao gelo, então os cristais sobrevivem.</li>
<li><b>Rastros que se espalham</b> se alargam em lâminas parecidas com cirrus. O ar em altitude está úmido o bastante para o gelo crescer, e o cisalhamento do vento os estica. Quando viram cirrus que já não parece um rastro, o Atlas os chama de cirrus homomutatus.</li>
</ul>
<h2>O que os rastros dizem sobre o tempo</h2>
<p>Os rastros de condensação são uma boa janela para a umidade lá no alto. Se os aviões deixam rastros duradouros que se espalham, a alta atmosfera está úmida, o que pode acontecer quando um sistema frontal se aproxima. Se os rastros somem rápido, o ar em altitude está seco, o que costuma combinar com tempo estável. É só uma pista: quando e se a chuva chega depende de muito mais do que uma observação.</p>
<h2>Como reconhecer rastros de condensação</h2>
<ol class="checks">
<li><b>Linhas retas,</b> muitas vezes se cruzando num quadriculado perto de rotas aéreas movimentadas.</li>
<li><b>Um avião</b> na ponta da frente, ou um rastro que começou do nada e termina de repente.</li>
<li><b>Um vão</b> logo atrás dos motores, onde o gás ainda não esfriou o bastante para condensar.</li>
<li><b>Fases posteriores</b> podem mostrar pequenos caroços ou “laços” ao longo do rastro enquanto ele se desfaz.</li>
</ol>
<h2>Rastros de dissipação e outros efeitos</h2>
<p>Às vezes um avião que atravessa uma camada fina de nuvem deixa um <b>canal limpo</b>, chamado rastro de dissipação. Aviões subindo ou descendo através de nuvens super-resfriadas também podem abrir buracos nelas, o que pode criar um buraco de queda (fallstreak hole), ou “nuvem furada”.</p>
<h2>Rastros e clima</h2>
<p>Rastros persistentes e o cirrus formado por eles retêm parte do calor que sairia da Terra, principalmente à noite, e os pesquisadores os estudam como parte do impacto climático da aviação. Algumas companhias aéreas e projetos de controle de tráfego aéreo testam rotas que evitam as camadas úmidas onde se formam rastros persistentes.</p>
<h2>Nuvens parecidas</h2>
<ul>
<li>O <b>cirrus natural</b> forma riscos e ganchos, não linhas perfeitamente retas, e não segue rotas aéreas.</li>
<li>O <b>cirrostratus</b> é um véu uniforme; rastros antigos e espalhados podem se misturar a ele.</li>
</ul>
<h2>Dicas de foto</h2>
<p>Rastros iluminados pelo sol poente ficam dourados e rosados enquanto o chão já está escuro. Uma teleobjetiva consegue pegar o próprio avião. Em dúvida se um risco é rastro de avião ou cirrus natural? Pergunte ao Cloud Identifier com uma foto.</p>""",
     faq=[("Por que alguns aviões deixam rastro e outros não?", "Depende do ar que o avião atravessa. Em ar muito frio e úmido, o escape forma nuvens de gelo duradouras; em ar seco, qualquer rastro evapora em segundos."),
          ("Rastros de avião significam que vai chover?", "Rastros duradouros que se espalham mostram que o ar em altitude está úmido, o que pode acontecer à frente de uma frente. É uma pista fraca, não uma previsão."),
          ("Rastros de condensação são nuvens?", "Sim. São nuvens de gelo formadas por aviões. A OMM as classifica como homogenitus, nuvens causadas pela atividade humana.")],
     related=["cirrus", "cirrostratus", "clouds-and-weather-forecast"]),

dict(key="fog", kind="k2", lang="pt", path="/pt/nuvens-especiais/neblina-e-nevoeiro/",
     title="Neblina e nevoeiro: tipos, como se formam e quando dissipam",
     desc="Nevoeiro é uma nuvem no nível do chão. Conheça os tipos (de radiação, advecção, encosta e evaporação), como se formam, quando costumam dissipar e como dirigir.",
     h1="Neblina e nevoeiro",
     intro="O nevoeiro (a neblina do dia a dia) é uma nuvem que toca o chão: gotículas de água minúsculas suspensas no ar que reduzem a visibilidade para menos de 1 km. Ele se forma quando o ar perto da superfície esfria até o ponto de orvalho ou recebe umidade extra suficiente.",
     facts=[("Definição oficial", "Visibilidade abaixo de 1 km por gotículas suspensas"), ("Tipo de nuvem", "Stratus no nível do chão"),
            ("Névoa úmida", "O mesmo, mas com visibilidade de 1 km ou mais"), ("Horários comuns", "Noites limpas e calmas e madrugadas; mares frios"),
            ("Tempo", "Calmo e úmido; muitas vezes dissipa até o fim da manhã")],
     body="""<h2>O que é nevoeiro</h2>
<p>O nevoeiro é feito das mesmas gotículas minúsculas de uma nuvem stratus. A diferença é só que a base dele está no chão. Os meteorologistas chamam de <b>nevoeiro</b> quando a visibilidade fica abaixo de 1 km e de <b>névoa úmida</b> quando o ar está embaçado de gotículas, mas a visibilidade é de 1 km ou mais. No dia a dia, no Brasil, os dois costumam ser chamados de neblina. O nevoeiro se forma quando o ar esfria até o ponto de orvalho ou quando recebe umidade até saturar.</p>
<h2>Tipos de nevoeiro</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Como se forma</th><th>Lugar e época típicos</th></tr>
<tr><td>Nevoeiro de radiação</td><td>O chão perde calor numa noite limpa e calma e esfria o ar logo acima</td><td>Vales e baixadas, manhãs de outono e inverno</td></tr>
<tr><td>Nevoeiro de advecção</td><td>Ar quente e úmido passa sobre uma superfície fria</td><td>Litorais com correntes frias, mares frios, chão coberto de neve</td></tr>
<tr><td>Nevoeiro de encosta</td><td>Ar úmido é empurrado encosta acima e esfria ao subir</td><td>Pés de serra e encostas de montanha</td></tr>
<tr><td>Nevoeiro de evaporação (de vapor)</td><td>Ar frio passa sobre água bem mais quente</td><td>Lagos e rios em manhãs frias, a “fumaça do mar”</td></tr>
<tr><td>Nevoeiro frontal</td><td>A chuva cai em ar frio e o satura</td><td>À frente de frentes quentes</td></tr>
<tr><td>Nevoeiro congelante</td><td>Gotículas abaixo de 0 °C congelam ao tocar superfícies</td><td>Inverno; forma escarcha em árvores e superfícies</td></tr>
</table></div>
<h2>Quando o nevoeiro dissipa?</h2>
<p>O nevoeiro de radiação geralmente <b>se dissipa ao longo da manhã</b>, quando o sol esquenta o chão: afina pelas bordas, sobe virando uma camada baixa de stratus e depois se quebra em stratocumulus ou cumulus. No inverno, com sol fraco e inversão forte, pode durar o dia todo. O nevoeiro de advecção depende do vento e da temperatura do mar, então o nevoeiro costeiro pode ficar por dias ou entrar e sair com a brisa marítima.</p>
<h2>O que o nevoeiro diz sobre o tempo</h2>
<p>O nevoeiro de radiação se forma com céu limpo e vento fraco, o que geralmente significa alta pressão; quando ele se dissipa, o dia muitas vezes fica bonito. Muitos ditados populares sobre neblina pela manhã e sol à tarde refletem isso. Já o nevoeiro que vem com chuva ou garoa tem mais chance de estar ligado a uma frente. São pistas, não previsões.</p>
<h2>Segurança</h2>
<p>O nevoeiro é um perigo real nas estradas, no mar e no ar. Ao dirigir com neblina, reduza a velocidade, use farol baixo e farol de neblina onde for permitido, aumente a distância do veículo da frente e evite frear de repente. O nevoeiro congelante pode deixar as pistas com gelo. Consulte os avisos oficiais de nevoeiro e as informações de trânsito.</p>
<h2>Fenômenos parecidos</h2>
<ul>
<li>A <b>névoa seca</b> é causada por partículas secas, como poeira ou poluição; o ar não está úmido e o céu parece amarronzado ou azulado.</li>
<li>O <b>stratus baixo</b> é a mesma nuvem com a base acima do chão.</li>
<li>A <b>fumaça</b> tem cheiro e muitas vezes um tom amarelado ou marrom.</li>
</ul>
<h2>Dicas de foto</h2>
<p>O nevoeiro rende algumas das fotos mais atmosféricas. Fotografe cedo, do alto de um vale para pegar um “mar de neblina”, ou dentro dele para captar raios de sol entre as árvores. Exponha um pouco mais claro do que a câmera sugere para manter o nevoeiro branco. Uma foto no Cloud Identifier separa o nevoeiro do stratus baixo e explica como ele se formou.</p>""",
     faq=[("Qual a diferença entre nevoeiro e névoa?", "Os dois são gotículas de água suspensas. É nevoeiro quando a visibilidade fica abaixo de 1 km e névoa úmida quando a visibilidade é de 1 km ou mais. No uso popular, os dois são chamados de neblina."),
          ("Neblina é uma nuvem?", "Sim. O nevoeiro é uma nuvem do tipo stratus com a base no chão."),
          ("Por que o nevoeiro se forma à noite?", "Em noites limpas e calmas, o chão perde calor e esfria o ar logo acima. Quando o ar esfria até o ponto de orvalho, as gotículas se condensam e o nevoeiro se forma."),
          ("Quando a neblina da manhã dissipa?", "Geralmente até o fim da manhã, quando o sol esquenta o chão. No inverno, sob uma inversão forte, pode durar o dia todo.")],
     related=["stratus", "stratocumulus", "clouds-and-weather-forecast"]),
]
