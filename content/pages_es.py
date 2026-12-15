# Contenido de páginas en español para cloudidentifier.com. Meteorología general (nivel del Atlas Internacional de Nubes
# de la OMM) con rangos aproximados; afirmaciones sobre la app limitadas a las fichas de las tiendas y capturas reales.

PAGES = []

PAGES += [
dict(key="cirrus", kind="k1", lang="es", path="/es/tipos-de-nubes/cirrus/",
     title="Nubes cirros (cirrus): colas de caballo, significado y tiempo",
     desc="Los cirros son nubes altas, finas y de hielo. Aprende a identificar los cirrus y las colas de caballo, qué indican sobre el tiempo y con qué se confunden.",
     h1="Nubes cirros (cirrus)",
     intro="Los cirros son esas franjas blancas, finas como cabellos, que ves muy alto en el cielo, a menudo en un día despejado. Están formados solo por cristales de hielo y pueden ser la primera señal de que el tiempo va a cambiar.",
     facts=[("Abreviatura", "Ci"), ("Altitud", "Alta: aprox. 5–13 km (16.500–43.000 ft) en latitudes medias"),
            ("Formada por", "Cristales de hielo"), ("Aspecto", "Filamentos, franjas, ganchos o penachos blancos y plumosos"),
            ("Precipitación", "Ninguna llega al suelo"), ("Tiempo", "Bueno por ahora; si se extienden, pueden anticipar un frente en 12–24 horas")],
     body="""<h2>Cómo reconocer los cirros</h2>
<p>Cirrus (del latín «rizo de cabello») es el tipo de nube común más alto. Se forma donde el aire está muy por debajo de cero, así que está hecho de cristales de hielo y no de gotitas de agua. Eso le da su aspecto típico: <b>hebras finas, sedosas y fibrosas</b> de bordes suaves, normalmente de un blanco brillante y sin sombras en la parte inferior. Al atardecer, los cirros suelen ser las primeras nubes en teñirse de amarillo y rojo y las últimas en apagarse, porque están lo bastante altas como para seguir recibiendo el sol cuando para ti ya se ha puesto.</p>
<ul>
<li>Filamentos blancos sueltos, bandas estrechas o manchas</li>
<li>Un brillo sedoso, como de cabello</li>
<li>Elementos tan finos que el sol los atraviesa sin perder intensidad</li>
<li>Franjas que parecen casi inmóviles mientras las nubes bajas pasan por delante</li>
</ul>
<h2>Especies y variedades</h2>
<p>El Atlas Internacional de Nubes describe varias especies. <b>Cirrus uncinus</b> tiene los extremos en forma de gancho o de coma; son las clásicas «colas de caballo», en las que los cristales de hielo caen de una pequeña cabeza y el viento cambiante los arrastra de lado. <b>Cirrus fibratus</b> está formado por filamentos casi rectos o ligeramente curvos, sin ganchos. <b>Cirrus spissatus</b> es lo bastante denso como para verse gris a contraluz y a menudo procede del yunque de una tormenta. <b>Cirrus castellanus</b> y <b>floccus</b> muestran pequeñas torrecillas o copos. Variedades como <b>radiatus</b> describen bandas que parecen converger en el horizonte.</p>
<h2>Los cirros y el tiempo</h2>
<p>Unos pocos cirros dispersos en un cielo azul suelen indicar buen tiempo. Lo que hay que vigilar es el <b>cambio con el tiempo</b>. Si los cirros aumentan, se espesan y les sigue un velo lechoso de cirrostratus y después un altostratus gris, probablemente se acerca un frente cálido, y puede llover o nevar en unas 12 a 24 horas. El refrán «cielo empedrado, suelo mojado» y el marinero «colas de caballo y escamas de pescado hacen a los barcos arriar velas» hablan de esta secuencia. Es una pista, no una garantía: muchos cielos con cirros pasan sin una gota de lluvia.</p>
<p>Los cirros densos que se alejan de tormentas lejanas te indican que hay convección profunda en algún lugar a barlovento, aunque tu cielo siga despejado.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>Las <b>estelas de condensación</b> son rectas, empiezan detrás de un avión y pueden extenderse en capas parecidas a los cirros. Las estelas viejas y extendidas pueden ser difíciles de distinguir de los cirros naturales.</li>
<li>El <b>cirrostratus</b> es un velo continuo y no franjas separadas; busca un halo alrededor del sol.</li>
<li>El <b>cirrocumulus</b> muestra granitos u ondulaciones diminutas, no fibras.</li>
<li>El <b>altostratus</b> es más gris y más bajo, y atenúa el sol en lugar de dejarlo brillar con claridad.</li>
</ul>
<h2>Cuándo y dónde verlos</h2>
<p>Los cirros aparecen en todas las estaciones y climas, desde los trópicos hasta las regiones polares, donde pueden formarse más bajo porque el aire es más frío. Son frecuentes por delante de los sistemas meteorológicos y a sotavento de las tormentas.</p>
<h2>Consejos para fotografiarlos</h2>
<p>Los cirros son tenues, así que expón para el cielo y no para el suelo, y usa un filtro polarizador o el borde de un cielo azul para ganar contraste. El amanecer y el atardecer dan los colores más intensos. Si no sabes si estás viendo cirros, cirrostratus o una estela vieja, hazle una foto con Cloud Identifier y te dirá el tipo y el tiempo que suele traer.</p>""",
     faq=[("¿Qué significan los cirros para el tiempo?", "Unos cirros dispersos suelen indicar buen tiempo por ahora. Si aumentan y se espesan hasta formar un velo, pueden anunciar un frente cálido y lluvia o nieve en aproximadamente un día."),
          ("¿A qué altura están los cirros?", "Normalmente entre unos 5 y 13 km (16.500 a 43.000 ft) en latitudes medias, más alto en los trópicos y más bajo cerca de los polos."),
          ("¿Por qué los cirros parecen hilos?", "Están formados por cristales de hielo que caen despacio y que estiran vientos que cambian de velocidad y dirección con la altura, lo que crea franjas y ganchos."),
          ("¿Las colas de caballo son cirros?", "Sí. Colas de caballo es el nombre popular de cirrus uncinus, la especie con los extremos en forma de gancho o de coma.")],
     related=["cirrostratus", "contrails", "clouds-and-weather-forecast"]),

dict(key="cirrocumulus", kind="k1", lang="es", path="/es/tipos-de-nubes/cirrocumulus/",
     title="Cirrocúmulos: cielo aborregado, significado e identificación",
     desc="Los cirrocúmulos forman un cielo aborregado de ondas blancas diminutas a gran altura. Cómo identificarlos, distinguirlos del altocumulus y qué tiempo indican.",
     h1="Nubes cirrocúmulos (cirrocumulus)",
     intro="El cirrocumulus es una capa alta y fina de nubecillas blancas diminutas dispuestas en ondas o granos, el clásico cielo aborregado o «empedrado». Es uno de los tipos de nubes menos frecuentes y rara vez dura mucho.",
     facts=[("Abreviatura", "Cc"), ("Altitud", "Alta: aprox. 5–12 km (16.500–40.000 ft)"),
            ("Formada por", "Sobre todo cristales de hielo, a veces gotitas subfundidas"),
            ("Aspecto", "Granitos u ondas blancas diminutas, sin sombras"),
            ("Precipitación", "Ninguna"), ("Tiempo", "Bueno; puede indicar más humedad en altura")],
     body="""<h2>Cómo reconocer el cirrocumulus</h2>
<p>Cirrocumulus combina «cirrus» (alto, helado) y «cumulus» (montón). Aparece como una capa fina o una mancha formada por <b>nubecillas muy pequeñas</b>: granos, ondas o copitos redondeados, a menudo ordenados en filas regulares. Las claves son el tamaño y las sombras. Cada elemento es diminuto, y el cirrocumulus <b>no tiene sombras grises</b> en su parte inferior: es blanco o pálido de forma uniforme.</p>
<ol class="checks">
<li><b>Prueba del tamaño:</b> extiende el brazo. Cada nubecilla debería ser más estrecha que tu dedo meñique. Si los elementos miden entre uno y tres dedos, probablemente estás viendo altocumulus.</li>
<li><b>Sombras:</b> el cirrocumulus es blanco por completo. El altocumulus suele tener partes más oscuras.</li>
<li><b>Textura:</b> a menudo recuerda a escamas de pez, a ondas en la arena o a un panal fino.</li>
</ol>
<h2>Especies y variedades</h2>
<p>Entre las especies más comunes están <b>stratiformis</b> (una capa extensa), <b>lenticularis</b> (lentes lisas, normalmente cerca de montañas), <b>castellanus</b> (pequeñas torrecillas) y <b>floccus</b> (copitos deshilachados). La variedad <b>undulatus</b> muestra ondas paralelas y <b>lacunosus</b> es una red de pequeños agujeros redondos. A veces se ve irisación, colores pastel cerca del sol, porque las nubecillas pueden contener gotitas pequeñas y de tamaño uniforme.</p>
<h2>Por qué dura tan poco</h2>
<p>El cirrocumulus suele formarse cuando una capa fina de aire alto y húmedo se vuelve algo inestable y se revuelve en celdas diminutas. Las gotitas subfundidas tienden a congelarse rápido, y entonces la nube se transforma en cirrus o cirrostratus. Por eso un cielo aborregado de este tipo puede durar poco antes de difuminarse en un velo o en franjas.</p>
<h2>El cirrocumulus y el tiempo</h2>
<p>Por sí solo, el cirrocumulus no produce lluvia. Indica que hay humedad y cierta inestabilidad en altura. Cuando aparece junto con cirros y cirrostratus que se extienden, puede formar parte del escudo de nubes altas por delante de un frente cálido, así que el tiempo podría empeorar en un día. En el refrán «cielo empedrado, suelo mojado», el cielo empedrado puede ser cirrocumulus o altocumulus; tómalo como una pista y consulta la previsión.</p>
<h2>Nubes parecidas</h2>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Tamaño del elemento</th><th>Sombras</th><th>Altura</th></tr>
<tr><td>Cirrocumulus</td><td>Menor que un dedo meñique</td><td>Ninguna</td><td>Alta</td></tr>
<tr><td>Altocumulus</td><td>Unos 1–3 dedos</td><td>Normalmente algo de gris</td><td>Media</td></tr>
<tr><td>Stratocumulus</td><td>Mayor que un puño</td><td>Gris, a menudo oscuro</td><td>Baja</td></tr>
</table></div>
<p>El cirrus tiene hebras fibrosas en lugar de granos, y el cirrostratus es un velo liso sin elementos visibles.</p>
<h2>Cuándo y dónde verlo</h2>
<p>El cirrocumulus aparece en todo el mundo y en todas las estaciones, pero es menos frecuente que el cirrus o el altocumulus y suele cubrir solo una parte del cielo. Búscalo en los bordes de las capas de nubes altas, a menudo mezclado con cirrus o cirrostratus, y vuelve a mirar al cabo de unos minutos, porque el dibujo cambia rápido.</p>
<h2>Consejos para fotografiarlo</h2>
<p>Usa el zoom o recorta la imagen para mostrar el dibujo fino, e incluye un borde iluminado por el sol o una nube más baja como referencia de escala. El sol bajo del amanecer y el atardecer resalta la textura. Si dudas entre un cielo de cirrocumulus o de altocumulus, una foto en Cloud Identifier te da el tipo, la altitud habitual y lo que sugiere.</p>""",
     faq=[("¿Qué es un cielo aborregado?", "Un cielo lleno de nubecillas pequeñas y ordenadas que parecen escamas de pez o lana de oveja. Suele tratarse de cirrocumulus o altocumulus."),
          ("¿El cirrocumulus anuncia lluvia?", "No por sí solo. Puede formar parte de la secuencia de nubes por delante de un frente cálido, así que conviene vigilar si las nubes altas siguen espesándose."),
          ("¿Cómo distingo el cirrocumulus del altocumulus?", "Los elementos del cirrocumulus son diminutos (más estrechos que un dedo con el brazo extendido) y no tienen sombras. Los del altocumulus son más grandes y suelen ser en parte grises.")],
     related=["altocumulus", "cirrus", "how-to-identify-clouds"]),

dict(key="cirrostratus", kind="k1", lang="es", path="/es/tipos-de-nubes/cirrostratus/",
     title="Nubes cirrostratos: halo alrededor del sol y su significado",
     desc="El cirrostratus es un velo fino y lechoso de nubes de hielo que forma halos alrededor del sol y la luna. Cómo identificarlo y por qué suele anticipar lluvia.",
     h1="Nubes cirrostratos (cirrostratus)",
     intro="El cirrostratus es un velo transparente y blanquecino de nubes de hielo que puede cubrir todo el cielo. Su señal más conocida es un anillo de luz alrededor del sol o la luna: el halo de 22°.",
     facts=[("Abreviatura", "Cs"), ("Altitud", "Alta: aprox. 5–12 km (16.500–40.000 ft)"),
            ("Formada por", "Cristales de hielo"), ("Aspecto", "Velo fino, blanco lechoso, liso o algo fibroso"),
            ("Precipitación", "Ninguna"), ("Tiempo", "A menudo 12–24 horas antes de un frente cálido")],
     body="""<h2>Cómo reconocer el cirrostratus</h2>
<p>El cirrostratus es tan fino que es fácil pasarlo por alto. El cielo simplemente se ve más pálido y lechoso que un cielo azul despejado, y el sol todavía proyecta sombras. Fíjate en estas señales:</p>
<ul>
<li>Un <b>velo blanquecino</b> sobre parte o todo el cielo, sin elementos individuales claros</li>
<li>El sol o la luna se ven con claridad y con el contorno nítido</li>
<li>Un <b>halo</b>: un anillo de luz a unos 22° del sol o la luna (aproximadamente un palmo con la mano extendida)</li>
<li>A veces, fibras o estrías finas dentro del velo</li>
</ul>
<p>Los halos se forman cuando la luz del sol se refracta en cristales de hielo hexagonales. Ver uno es una pista muy clara de que la nube es cirrostratus. También puedes ver parhelios (manchas brillantes a ambos lados del sol) y arcos, que proceden de los mismos cristales.</p>
<h2>Especies</h2>
<p><b>Cirrostratus fibratus</b> muestra un velo fibroso con estrías finas. <b>Cirrostratus nebulosus</b> es un velo liso y sin rasgos, a veces tan tenue que solo lo delata el halo. Las variedades <b>duplicatus</b> y <b>undulatus</b> describen capas superpuestas u onduladas.</p>
<h2>El cirrostratus y el tiempo</h2>
<p>El cirrostratus es la etapa intermedia clásica de la secuencia de nubes por delante de un frente cálido. Primero llegan cirros dispersos, luego un velo de cirrostratus que se extiende, después un altostratus gris que atenúa el sol y, por último, un nimbostratus bajo y espeso con lluvia o nieve continua. El refrán «cerco al sol o a la luna, lluvia segura» refleja esto: en esa secuencia, el halo suele aparecer unas 12 a 24 horas antes de la precipitación. Aun así, muchos halos no van seguidos de lluvia, sobre todo si el velo no se espesa. Observa la tendencia y consulta una previsión oficial.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>El <b>altostratus</b> es más gris y espeso; el sol parece estar detrás de un cristal esmerilado, sin contorno nítido y sin halo.</li>
<li>El <b>cirrus</b> está formado por hebras separadas con cielo azul entre ellas.</li>
<li>La <b>calima o el humo</b> también blanquean el cielo, pero no producen halo y suelen verse parduscos o amarillentos cerca del horizonte.</li>
</ul>
<h2>Cómo comprobar si hay halo</h2>
<p>Ponte a la sombra de un edificio de modo que el sol quede oculto y mira a su alrededor. Un anillo tenue a la distancia de un palmo con la mano extendida, rojizo por dentro, confirma que se trata de una nube de hielo. De noche, un halo alrededor de una luna brillante funciona igual.</p>
<h2>Cuándo y dónde verlo</h2>
<p>El cirrostratus aparece en todo el mundo y en todas las estaciones. En latitudes medias se ve sobre todo por delante de sistemas frontales que llegan del oeste. También puede extenderse desde los yunques de grandes tormentas.</p>
<h2>Consejos para fotografiarlo</h2>
<p>Para fotografiar un halo, tapa el sol con un edificio, un árbol o tu mano y usa un gran angular; un halo de 22° es más grande de lo que la mayoría espera. No mires directamente al sol. Una foto del velo en Cloud Identifier te dirá si es cirrostratus o el altostratus, más espeso, y en el chat puedes hacer más preguntas sobre el halo.</p>""",
     faq=[("¿Qué significa un halo alrededor del sol?", "Significa que hay nubes finas de hielo, normalmente cirrostratus. A menudo aparece por delante de un frente cálido, así que puede llover o nevar en un día, aunque no siempre."),
          ("¿Cómo distingo el cirrostratus del altostratus?", "A través del cirrostratus el sol se ve nítido y proyecta sombras, a menudo con halo. A través del altostratus el sol se ve atenuado y borroso, sin halo."),
          ("¿El cirrostratus produce lluvia?", "No. Es demasiado fino y alto. Si llueve, será más tarde, de nubes más bajas y espesas, cuando llegue un frente.")],
     related=["cirrus", "altostratus", "clouds-and-weather-forecast"]),

dict(key="altocumulus", kind="k1", lang="es", path="/es/tipos-de-nubes/altocumulus/",
     title="Nubes altocúmulos: cómo identificarlas y qué significan",
     desc="Los altocúmulos son nubes medias en bancos de nubecillas redondeadas, blancas y grises. Aprende a identificar el altocumulus, sus especies y qué tiempo indica.",
     h1="Nubes altocúmulos (altocumulus)",
     intro="El altocumulus es una nube de nivel medio formada por manchas redondeadas, rollos u ondas, blancas con sombras grises. Es una de las nubes más comunes y más fotogénicas, sobre todo al amanecer y al atardecer.",
     facts=[("Abreviatura", "Ac"), ("Altitud", "Media: aprox. 2–7 km (6.500–23.000 ft)"),
            ("Formada por", "Sobre todo gotitas de agua, a menudo subfundidas"),
            ("Aspecto", "Nubecillas redondeadas, rollos u ondas en bancos o capas"),
            ("Precipitación", "Rara vez; a veces virga"), ("Tiempo", "Normalmente bueno; el castellanus puede anunciar tormentas más tarde")],
     body="""<h2>Cómo reconocer el altocumulus</h2>
<p>El altocumulus («montón alto», aunque es una nube media) forma capas o bancos compuestos por muchos elementos distintos: masas redondeadas, rollos, copos u ondas. Suelen ser blancos con algo de <b>sombra gris</b> y a menudo se alinean en filas o bandas.</p>
<ol class="checks">
<li><b>Tamaño:</b> con el brazo extendido, la mayoría de los elementos miden entre uno y tres dedos. Si son más pequeños, es cirrocumulus; si son más grandes, stratocumulus.</li>
<li><b>Sombras:</b> una parte de cada nubecilla es gris, a diferencia del cirrocumulus, totalmente blanco.</li>
<li><b>Huecos:</b> entre los elementos suele verse cielo azul o nubes más altas.</li>
<li><b>Color al atardecer:</b> el altocumulus se enciende de naranja y rosa de forma espectacular al amanecer y al atardecer.</li>
</ol>
<h2>Especies y variedades</h2>
<ul>
<li><b>Altocumulus stratiformis:</b> una capa extensa de nubecillas, la forma más común.</li>
<li><b>Altocumulus lenticularis:</b> formas lisas de lente o almendra, creadas por ondas en el aire sobre las montañas. Consulta las nubes lenticulares.</li>
<li><b>Altocumulus castellanus:</b> pequeñas torrecillas que salen de una base común. En una mañana cálida y húmeda indica aire inestable en niveles medios y puede ser un primer aviso de tormentas por la tarde.</li>
<li><b>Altocumulus floccus:</b> copos deshilachados, a menudo con virga colgando por debajo.</li>
<li>Entre las variedades están <b>undulatus</b> (ondas), <b>radiatus</b> (filas), <b>lacunosus</b> (agujeros) y <b>translucidus</b>/<b>opacus</b> (fina o espesa).</li>
</ul>
<p>La <b>corona</b>, anillos de colores muy cerca del sol o la luna, y la <b>irisación</b> son frecuentes en el altocumulus fino, porque sus gotitas son pequeñas y de tamaño parecido.</p>
<h2>El altocumulus y el tiempo</h2>
<p>La mayoría de los cielos con altocumulus vienen con tiempo estable, o variable pero seco. Hay algunos patrones que vale la pena observar. Un altocumulus que se espesa y se funde en una capa gris puede formar parte de un frente que se acerca. El castellanus o el floccus en una mañana cálida de verano sugieren que la atmósfera es inestable y que pueden formarse tormentas más tarde. El altocumulus lenticular indica vientos fuertes en altura sobre colinas o montañas. Como siempre, son pistas, no una previsión.</p>
<h2>Nubes parecidas</h2>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Altura</th><th>Tamaño del elemento con el brazo extendido</th></tr>
<tr><td>Cirrocumulus</td><td>Alta</td><td>Menor que un dedo meñique, sin sombras</td></tr>
<tr><td>Altocumulus</td><td>Media</td><td>Unos 1–3 dedos, algo de sombra</td></tr>
<tr><td>Stratocumulus</td><td>Baja</td><td>Del tamaño de un puño o más, gris</td></tr>
</table></div>
<p>Entre los ejemplos de esta web hay un resultado real de Altocumulus fotografiado al atardecer, con la descripción del tipo, el tiempo y la altitud que da la app.</p>
<h2>Cuándo y dónde verlo</h2>
<p>El altocumulus es frecuente en todas las estaciones y climas. En latitudes medias suele aparecer con el tiempo variable entre frentes, en mañanas de verano antes de tormentas y a sotavento de las montañas en forma de nubes lenticulares. Puede coexistir con casi cualquier otro tipo de nube, así que busca la capa de manchas redondeadas a media altura, por encima de los cúmulos o estratocúmulos bajos y por debajo de los cirros. Como está formado por gotitas pequeñas, suele dar los colores más vivos de todas las nubes al amanecer y al atardecer.</p>
<h2>Consejos para fotografiarlo</h2>
<p>Las mejores fotos de altocumulus se hacen en los 20 minutos alrededor del amanecer y el atardecer, cuando la parte inferior está iluminada. Usa un gran angular para mostrar el dibujo en el cielo e incluye el horizonte como referencia de escala. Cloud Identifier distingue el altocumulus de las nubes parecidas con una sola foto.</p>""",
     faq=[("¿Qué tiempo traen los altocúmulos?", "Normalmente tiempo bueno o variable. Un altocumulus que se espesa puede preceder a un frente, y el castellanus en forma de torrecillas en una mañana cálida puede anunciar tormentas más tarde."),
          ("¿A qué altura están los altocúmulos?", "Aproximadamente entre 2 y 7 km (6.500 a 23.000 ft), según la latitud y la estación."),
          ("¿Qué diferencia hay entre altocumulus y cirrocumulus?", "El altocumulus es más bajo, sus nubecillas son más grandes (de uno a tres dedos con el brazo extendido) y en parte grises. El cirrocumulus es más alto, con granitos blancos diminutos.")],
     related=["cirrocumulus", "stratocumulus", "lenticular"]),

dict(key="altostratus", kind="k1", lang="es", path="/es/tipos-de-nubes/altostratus/",
     title="Nubes altostratos: cielo gris, sol velado y lluvia en camino",
     desc="El altostratus es una capa gris de nivel medio que hace que el sol parezca tras un cristal esmerilado. Cómo identificarlo y por qué suele preceder a la lluvia.",
     h1="Nubes altostratos (altostratus)",
     intro="El altostratus es una capa de nubes gris o azulada que cubre gran parte o todo el cielo, a través de la cual el sol se ve como detrás de un cristal esmerilado. Suele ser señal de que llega un sistema meteorológico.",
     facts=[("Abreviatura", "As"), ("Altitud", "Media: base aprox. 2–7 km (6.500–23.000 ft), a menudo de varios km de espesor"),
            ("Formada por", "Gotitas de agua y cristales de hielo"), ("Aspecto", "Capa gris o azulada uniforme; sol velado"),
            ("Precipitación", "Posible lluvia o nieve débil, a menudo virga"), ("Tiempo", "Con frecuencia precede a lluvia o nieve continua")],
     body="""<h2>Cómo reconocer el altostratus</h2>
<p>El altostratus es una de las nubes menos espectaculares, pero de las más útiles para interpretar el tiempo. Es una <b>capa gris o gris azulada sin rasgos</b> que puede extenderse hasta el horizonte. Su prueba clave es el sol:</p>
<ul>
<li>El sol o la luna solo se ven como un <b>disco tenue y borroso</b>, «como a través de un vidrio esmerilado».</li>
<li>Los objetos en el suelo <b>no proyectan sombras claras</b>.</li>
<li><b>No hay halo</b>; los halos necesitan el velo de hielo más fino del cirrostratus.</li>
<li>Las partes más espesas pueden ocultar el sol por completo.</li>
</ul>
<h2>Variedades</h2>
<p>El altostratus no tiene especies, solo variedades: <b>translucidus</b> (lo bastante fino para dejar ver el sol), <b>opacus</b> (lo bastante espeso para ocultarlo), <b>duplicatus</b> (más de una capa), <b>undulatus</b> (ondulado) y <b>radiatus</b> (en bandas). A menudo presenta rasgos como <b>virga</b> (precipitación que se evapora antes de llegar al suelo) o <b>mamma</b> en su parte inferior.</p>
<h2>Cómo se forma</h2>
<p>El altostratus se forma cuando una gran masa de aire asciende lentamente sobre una zona extensa, normalmente a lo largo de un frente cálido, donde el aire cálido y húmedo se desliza por encima del aire más frío. Como el ascenso es suave y amplio, la nube forma una capa y no montones. A menudo se desarrolla a partir de un cirrostratus que se espesa, y puede seguir espesándose y bajando hasta convertirse en nimbostratus.</p>
<h2>El altostratus y el tiempo</h2>
<p>De todas las nubes medias, el altostratus es la más ligada a la precipitación que se aproxima. En la secuencia clásica de un frente cálido, el cielo pasa de cirrus a cirrostratus (halo), luego a altostratus (sol velado) y después a nimbostratus con lluvia o nieve continua, a veces en pocas horas. Del propio altostratus puede caer lluvia o nieve débil. Si ves que el sol se apaga tras un velo gris cada vez más espeso y que la base de las nubes baja, es buen momento para consultar la previsión. El altostratus también puede formarse a partir del yunque extendido de una tormenta o quedarse tras el paso de un frente sin dar gran cosa.</p>
<h2>Nubes parecidas</h2>
<ul>
<li><b>Cirrostratus:</b> más fino y blanco, el sol se ve nítido, hay sombras y a menudo halo.</li>
<li><b>Nimbostratus:</b> más oscuro y bajo, con base deshilachada y precipitación continua; el sol queda totalmente oculto.</li>
<li><b>Stratus:</b> más bajo, a menudo tapa las cimas de las colinas; da llovizna más que lluvia. En un día de stratus bajo la nube parece cercana; el altostratus se ve lejano y uniforme.</li>
</ul>
<h2>Cuándo y dónde verlo</h2>
<p>El altostratus es más frecuente en latitudes medias en otoño, invierno y primavera, cuando pasan más sistemas frontales. Puede cubrir miles de kilómetros cuadrados, así que si todo el cielo se vuelve gris de forma uniforme en unas horas, el altostratus es un buen candidato.</p>
<h2>Consejos para fotografiarlo</h2>
<p>Es difícil que el altostratus resulte interesante por sí solo. Incluye el sol velado (con cuidado: no lo mires fijamente) y algo en el suelo que muestre la luz apagada. Un timelapse de un cielo que pasa de cirrostratus a altostratus es una gran forma de documentar la llegada de un frente. Una foto en Cloud Identifier te dice si estás bajo un altostratus o un nimbostratus y qué puedes esperar a continuación.</p>""",
     faq=[("¿El altostratus significa lluvia?", "A menudo sí. Suele llegar unas horas antes de la lluvia o nieve continua de un frente que se aproxima, y de él mismo puede caer precipitación débil."),
          ("¿Por qué el sol se ve borroso a través del altostratus?", "La nube es lo bastante espesa para dispersar la mayor parte de la luz, así que el sol aparece como un disco tenue sin borde nítido, como tras un cristal esmerilado."),
          ("¿Qué diferencia hay entre altostratus y nimbostratus?", "El nimbostratus es más bajo, oscuro y espeso, oculta el sol por completo y trae precipitación continua. El altostratus todavía deja ver el sol débilmente.")],
     related=["cirrostratus", "nimbostratus", "rain-clouds"]),
]

PAGES += [
dict(key="nimbostratus", kind="k1", lang="es", path="/es/tipos-de-nubes/nimbostratus/",
     title="Nubes nimbostratus: la nube gris de lluvia explicada",
     desc="El nimbostratus es la nube gruesa y gris oscura de las lluvias largas y constantes. Cómo identificarlo, en qué se diferencia del cumulonimbus y cuánto dura.",
     h1="Nubes nimbostratus",
     intro="El nimbostratus es la capa gruesa y gris oscura que trae horas de lluvia o nieve constante. Cuando lo tienes encima, todo el cielo se ve apagado y el sol queda completamente oculto.",
     facts=[("Abreviatura", "Ns"), ("Altitud", "Base normalmente baja (por debajo de unos 2 km), cima a menudo a 3–6 km o más"),
            ("Compuesta de", "Gotas de agua, gotas de lluvia, copos de nieve y cristales de hielo"),
            ("Aspecto", "Capa gris oscura y uniforme, con una base difusa y deshilachada"),
            ("Precipitación", "Lluvia o nieve continua"), ("Tiempo", "Largos periodos de precipitación constante")],
     body="""<h2>Cómo reconocer el nimbostratus</h2>
<p>El nimbostratus ("capa de lluvia") es la nube de día lluvioso por excelencia. Cubre todo el cielo con una capa <b>gris oscura y uniforme</b>, lo bastante gruesa como para ocultar el sol por completo. Su base es difusa, a menudo borrosa por la lluvia o la nieve que cae, y con frecuencia flotan por debajo jirones de nubes bajas (llamados pannus o fractonubes).</p>
<ol class="checks">
<li><b>Nada de sol:</b> no puedes saber dónde está el sol.</li>
<li><b>Precipitación continua:</b> lluvia o nieve que cae de forma constante, no en chubascos cortos.</li>
<li><b>Sin estructura:</b> ni torres, ni rollos, ni parches, solo un gris uniforme.</li>
<li><b>Luz tenue:</b> el día parece sombrío, incluso a mediodía.</li>
</ol>
<h2>Cómo se forma</h2>
<p>El nimbostratus se forma cuando una capa profunda de aire húmedo asciende lentamente sobre una zona extensa, normalmente a lo largo de un frente cálido o en el núcleo de una borrasca de latitudes medias. Suele desarrollarse a partir de un altostratus que se espesa y desciende. Aunque se clasifica como nube baja o media según el criterio, es muy gruesa en vertical: puede extenderse varios kilómetros hacia arriba, y por eso es capaz de producir tanta precipitación.</p>
<h2>El nimbostratus y el tiempo</h2>
<p>Bajo un nimbostratus puedes esperar <b>lluvia o nieve constante y moderada</b> que puede durar varias horas, a veces casi todo el día. Normalmente no va acompañada de rayos, truenos ni granizo. Cuando pasa el frente, la lluvia suele parar, el cielo puede abrirse y el viento a menudo cambia de dirección. En invierno, el nimbostratus es el responsable de muchas nevadas largas y, cuando hay una capa cálida en altura, también puede traer lluvia engelante, así que sigue los avisos oficiales.</p>
<h2>Nimbostratus o cumulonimbus</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nimbostratus</th><th>Cumulonimbus</th></tr>
<tr><td>Forma</td><td>Capa plana y sin rasgos</td><td>Torre enorme, a menudo con yunque</td></tr>
<tr><td>Precipitación</td><td>Constante, moderada y duradera</td><td>Chubascos fuertes y breves</td></tr>
<tr><td>Truenos y granizo</td><td>Poco habituales</td><td>Frecuentes</td></tr>
<tr><td>Duración</td><td>Horas</td><td>Normalmente menos de una hora en un mismo lugar</td></tr>
</table></div>
<p>A veces hay tormentas ocultas dentro de una capa de nimbostratus. Si oyes truenos bajo un cielo gris, trátalo como una tormenta y busca refugio.</p>
<h2>Otras nubes parecidas</h2>
<ul>
<li>El <b>altostratus</b> es más fino y más alto; el sol se deja ver débilmente a través de él.</li>
<li>El <b>stratus</b> también es gris y bajo, pero más delgado, a menudo de un gris más claro, y da llovizna en lugar de lluvia.</li>
<li>El <b>stratocumulus</b> tiene bultos y huecos visibles.</li>
</ul>
<h2>Cuándo y dónde verlo</h2>
<p>El nimbostratus es más frecuente en latitudes medias y altas, sobre todo en la mitad fría del año, cuando abundan los sistemas frontales. Cubre zonas enormes a la vez, a menudo de cientos de kilómetros, y por eso un día de lluvia puede verse gris vayas donde vayas.</p>
<h2>Consejos para fotografiarlo</h2>
<p>El nimbostratus es cuestión de ambiente, no de forma. Busca cortinas de lluvia sobre un fondo más oscuro, fractonubes flotando bajas o reflejos en calles mojadas. Protege el móvil de la lluvia. Si no tienes claro si ese cielo gris es nimbostratus o altostratus, Cloud Identifier te lo dice a partir de una foto y te explica qué puedes esperar.</p>""",
     faq=[("¿Qué tiempo traen las nubes nimbostratus?", "Lluvia o nieve continua y constante, que a menudo dura varias horas, normalmente sin truenos ni granizo."),
          ("¿El nimbostratus es una nube baja o media?", "Su base suele ser baja, pero es una nube gruesa que atraviesa los niveles medios. Unas referencias la incluyen entre las bajas y otras entre las medias; la OMM la trata como un género de nivel medio cuya base a menudo llega a niveles bajos."),
          ("¿Puede el nimbostratus producir tormentas?", "Por sí solo no, pero puede haber tormentas ocultas dentro de una capa de nimbostratus. Si oyes truenos, busca refugio.")],
     related=["altostratus", "rain-clouds", "stratus"]),

dict(key="stratocumulus", kind="k1", lang="es", path="/es/tipos-de-nubes/stratocumulus/",
     title="Nubes estratocúmulos (stratocumulus): cómo reconocerlas",
     desc="El stratocumulus es la nube más común de la Tierra: bultos y rollos bajos, grises o blancos, con huecos. Cómo identificarlo, distinguirlo del altocumulus y más.",
     h1="Nubes stratocumulus (estratocúmulos)",
     intro="El stratocumulus es una capa baja de bultos, rollos o parches grises y blancos, a menudo con cielo azul entre ellos. Es el tipo de nube más extendido de la Tierra, sobre todo sobre los océanos.",
     facts=[("Abreviatura", "Sc"), ("Altitud", "Baja: base aproximadamente a 0,5–2 km (1.500–6.500 ft)"),
            ("Compuesta de", "Gotas de agua"), ("Aspecto", "Bultos, rollos o parches gris-blancos formando una capa"),
            ("Precipitación", "Normalmente ninguna; a veces llovizna, lluvia o nieve débil"), ("Tiempo", "Casi siempre seco, a menudo gris; habitual con tiempo estable")],
     body="""<h2>Cómo reconocer el stratocumulus</h2>
<p>El stratocumulus ("montón en capa") está a medio camino entre el stratus plano y el cumulus algodonoso. Forma una capa o parches compuestos por <b>grandes masas redondeadas o rollos</b>, de blanco a gris oscuro, que normalmente están unidos entre sí o separados por huecos estrechos.</p>
<ul>
<li><b>Elementos grandes:</b> con el brazo extendido, cada bulto es más ancho que tres dedos, a menudo del tamaño de un puño o más.</li>
<li><b>Sombras grises:</b> partes de la nube son de un gris más oscuro, sobre todo en el centro de cada bulto.</li>
<li><b>Capa de cima plana:</b> a diferencia del cumulus, los elementos no crecen en torre; las cimas están todas más o menos a la misma altura.</li>
<li><b>Huecos:</b> entre los rollos pueden asomar el cielo azul o rayos de sol.</li>
</ul>
<h2>Especies y variedades</h2>
<p><b>Stratocumulus stratiformis</b> es una capa extensa. <b>Lenticularis</b> forma lentes lisas en aire ondulado cerca de montañas. <b>Castellanus</b> muestra pequeñas torrecillas y puede convertirse en cumulus. <b>Volutus</b> es una nube en rollo, larga, baja y horizontal. Entre las variedades están <b>opacus</b> (gruesa, oculta el sol), <b>translucidus</b> (fina), <b>perlucidus</b> (con huecos), <b>undulatus</b> y <b>radiatus</b>. Entre los ejemplos de esta web hay un resultado real de Stratocumulus de la app.</p>
<h2>Cómo se forma</h2>
<p>El stratocumulus suele formarse cuando una capa de aire húmedo queda bajo una inversión térmica, una capa en la que la temperatura aumenta con la altura e impide que el aire siga subiendo. Una mezcla suave por debajo de la inversión crea el patrón de bultos. También se forma cuando los cumulus se extienden al atardecer, o cuando el stratus se eleva y se rompe durante el día. Enormes mantos de stratocumulus cubren partes de los océanos subtropicales, donde reflejan la luz del sol y ayudan a enfriar el planeta.</p>
<h2>El stratocumulus y el tiempo</h2>
<p>El stratocumulus suele significar tiempo <b>seco pero gris</b>. Con altas presiones en otoño e invierno puede durar días, una situación que a veces se llama "tiempo anticiclónico gris". Si es grueso, puede dar llovizna, lluvia débil o algún copo de nieve. En un día de verano, un stratocumulus que se rompe en cumulus separados indica que el aire se está calentando y mezclando. Por sí solo no es una nube de tormenta.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>El <b>altocumulus</b> se parece, pero está más alto y sus elementos son más pequeños (de uno a tres dedos).</li>
<li>Los <b>cumulus</b> están separados, con cimas abombadas que crecen y bases planas.</li>
<li>El <b>stratus</b> es una capa gris uniforme sin bultos.</li>
<li>El <b>nimbostratus</b> es más oscuro, sin rasgos, y trae lluvia continua.</li>
</ul>
<h2>Cuándo y dónde verlo</h2>
<p>El stratocumulus se ve casi en todas partes y en cualquier estación. Es especialmente frecuente sobre océanos y costas, en invierno con altas presiones y al atardecer, cuando los cumulus del día se extienden y se aplanan.</p>
<h2>Consejos para fotografiarlo</h2>
<p>El stratocumulus luce más cuando el sol se abre paso y crea rayos crepusculares, los haces de luz que se cuelan por los huecos de la nube. Con el sol bajo se marca el relieve de los rollos. ¿No sabes si es stratocumulus o altocumulus? Haz una foto con Cloud Identifier y pregunta en el chat cuál es la diferencia.</p>""",
     faq=[("¿Los stratocumulus traen lluvia?", "Normalmente no. Un stratocumulus grueso puede dar llovizna, lluvia débil o algún copo de nieve, pero no precipitación intensa."),
          ("¿Por qué el stratocumulus es tan común?", "Se forma con facilidad bajo inversiones térmicas, muy extendidas sobre los océanos y con altas presiones, así que cubre grandes zonas del planeta."),
          ("¿Cómo distingo el stratocumulus del altocumulus?", "El stratocumulus está más bajo y sus bultos parecen más grandes: más de tres dedos de ancho con el brazo extendido. Los elementos del altocumulus son más pequeños.")],
     related=["altocumulus", "stratus", "cumulus"]),

dict(key="stratus", kind="k1", lang="es", path="/es/tipos-de-nubes/stratus/",
     title="Nubes stratus (estratos): capa gris baja, llovizna y niebla",
     desc="El stratus es una capa de nubes baja, gris y uniforme que oculta cimas y trae llovizna. Cómo reconocer los estratos y su relación con la niebla.",
     h1="Nubes stratus (estratos)",
     intro="El stratus es una capa de nubes plana, gris y sin rasgos muy cerca del suelo, la nube que esconde las cimas y los edificios altos en una mañana gris. La niebla no es más que stratus que toca el suelo.",
     facts=[("Abreviatura", "St"), ("Altitud", "Baja: base desde casi el suelo hasta unos 0,5 km (1.500 ft)"),
            ("Compuesta de", "Gotas de agua"), ("Aspecto", "Capa gris uniforme, a veces jirones deshilachados"),
            ("Precipitación", "Llovizna, cinarra (granos de nieve)"), ("Tiempo", "Gris y húmedo; suele despejar cuando se calienta el día")],
     body="""<h2>Cómo reconocer el stratus</h2>
<p>El stratus ("capa") es el más bajo de los principales tipos de nubes. Forma una <b>lámina gris uniforme</b> con una base bastante regular, muy cerca del suelo. Fíjate en esto:</p>
<ol class="checks">
<li><b>Base baja:</b> los edificios altos, las torres o las cimas de las colinas desaparecen dentro de la nube.</li>
<li><b>Sin estructura:</b> ni bultos, ni rollos, ni huecos, solo una capa gris plana.</li>
<li><b>Contorno del sol:</b> cuando el stratus es fino, el contorno del sol se ve con nitidez a través de él, pero sin halo.</li>
<li><b>Llovizna:</b> gotitas finas y diminutas en lugar de gotas de lluvia.</li>
</ol>
<h2>Especies y variedades</h2>
<p><b>Stratus nebulosus</b> es la capa lisa y sin rasgos. <b>Stratus fractus</b> está formado por jirones deshilachados; cuando flotan bajo nubes de lluvia se les suele llamar fractonubes. Las variedades son <b>opacus</b>, <b>translucidus</b> y <b>undulatus</b>.</p>
<h2>Cómo se forma</h2>
<p>El stratus se forma cuando el aire cercano a la superficie se enfría hasta su punto de rocío sin apenas movimiento vertical. Causas habituales:</p>
<ul>
<li><b>Niebla que se levanta:</b> en una mañana en calma, la niebla se calienta desde abajo y sube convertida en una capa de stratus.</li>
<li><b>Advección:</b> aire húmedo que fluye sobre un mar frío o una tierra fría, como en muchas costas.</li>
<li><b>Ascenso por ladera:</b> aire húmedo empujado suavemente pendiente arriba.</li>
<li><b>Enfriamiento por lluvia:</b> stratus fractus que se forma en el aire húmedo bajo un nimbostratus.</li>
</ul>
<h2>El stratus y el tiempo</h2>
<p>El stratus significa tiempo <b>gris, húmedo y a menudo fresco</b>, pero no lluvia fuerte. Lo típico es llovizna, cinarra o nada en absoluto. El stratus matinal suele disiparse a media mañana o a primera hora de la tarde, cuando el sol calienta el suelo, y primero se rompe en stratocumulus o cumulus. El stratus costero puede durar todo el día, sobre todo a finales de primavera y principios de verano. El stratus bajo es importante para la aviación, porque puede reducir la visibilidad y el techo de nubes a niveles muy bajos.</p>
<h2>Stratus o niebla</h2>
<p>La niebla y el stratus son el mismo tipo de nube. La única diferencia es dónde está la base: si la nube toca el suelo y la visibilidad baja de 1 km, es niebla; si la base está por encima del suelo, es stratus. Si subes en coche una colina y te metes en las nubes bajas, pasas de tener stratus encima a tener niebla a tu alrededor.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>El <b>nimbostratus</b> es más oscuro y más grueso, y trae lluvia o nieve continua.</li>
<li>El <b>altostratus</b> está más alto, parece más lejano y hace que el sol se vea borroso.</li>
<li>El <b>stratocumulus</b> tiene bultos y huecos visibles.</li>
</ul>
<h2>Cuándo y dónde verlo</h2>
<p>El stratus es habitual en costas con mares fríos, en valles tras noches de niebla y en zonas montañosas con aire húmedo. Se ve a menudo en las mañanas de otoño e invierno y en la "capa marina" de las zonas costeras a finales de primavera y principios de verano.</p>
<h2>Consejos para fotografiarlo</h2>
<p>El stratus impresiona más cuando envuelve colinas, puentes o rascacielos. Desde una cima por encima de la capa puedes encontrarte un "mar de nubes". En días grises y planos, céntrate en las siluetas y en la luz suave. Una foto en Cloud Identifier distingue el stratus del altostratus y del nimbostratus y te dice qué esperar.</p>""",
     faq=[("¿El stratus significa lluvia?", "El stratus da como mucho llovizna, no lluvia de verdad. La lluvia constante viene del nimbostratus, más grueso."),
          ("¿La niebla es una nube stratus?", "Sí. La niebla es una nube de tipo stratus cuya base está en el suelo. Cuando la niebla se levanta, a menudo se convierte en una capa baja de stratus."),
          ("¿Cuándo se despeja el stratus?", "En el interior, el stratus matinal suele disiparse a media mañana o a primera hora de la tarde, cuando se calienta el suelo. El stratus costero puede durar todo el día.")],
     related=["fog", "nimbostratus", "stratocumulus"]),

dict(key="cumulus", kind="k1", lang="es", path="/es/tipos-de-nubes/cumulus/",
     title="Nubes cúmulos (cumulus): las nubes de buen tiempo",
     desc="Los cúmulos son las nubes blancas y algodonosas de base plana. Descubre cómo se forman los cumulus, sus especies de humilis a congestus y cuándo dan tormenta.",
     h1="Nubes cumulus (cúmulos)",
     intro="Los cumulus son las clásicas nubes blancas y algodonosas, con la base plana y gris y la cima redondeada como una coliflor. Los pequeños indican buen tiempo; los altos y en crecimiento pueden convertirse en chubascos y tormentas.",
     facts=[("Abreviatura", "Cu"), ("Altitud", "Base baja, aproximadamente a 0,5–2 km (1.500–6.500 ft); cimas de 1 a más de 6 km"),
            ("Compuesta de", "Gotas de agua (hielo en la cima de los más altos)"),
            ("Aspecto", "Montones blancos separados, con base plana y cima abombada"),
            ("Precipitación", "Ninguna en los cumulus pequeños; chubascos en los congestus"), ("Tiempo", "Bueno; si crecen mucho, posibles chubascos más tarde")],
     body="""<h2>Cómo reconocer el cumulus</h2>
<p>El cumulus ("montón") es la nube que dibujan los niños. Es una <b>nube aislada, densa y de contornos nítidos</b>, que crece hacia arriba en montículos, cúpulas o torres. Donde le da el sol es de un blanco brillante; su <b>base es bastante plana y más oscura</b>. En un día típico, todas las bases están más o menos a la misma altura, como si estuvieran apoyadas en un estante invisible.</p>
<h2>Cómo se forma el cumulus</h2>
<p>Cuando el sol calienta el suelo, suben burbujas de aire caliente (térmicas). Al subir se enfrían y, a cierta altura, el vapor de agua se condensa en gotitas: ahí queda marcada la base plana. Esa altura, el nivel de condensación por ascenso, se puede estimar a partir de la temperatura y el punto de rocío; prueba la calculadora de base de nubes. El cumulus suele aparecer a media mañana, crece durante la tarde y se deshace al anochecer, cuando deja de calentar el sol.</p>
<h2>Especies: del buen tiempo a los chubascos</h2>
<div class="table-scroll"><table>
<tr><th>Especie</th><th>Aspecto</th><th>Tiempo</th></tr>
<tr><td>Cumulus humilis</td><td>Pequeño, aplastado, más ancho que alto</td><td>Buen tiempo</td></tr>
<tr><td>Cumulus mediocris</td><td>Altura moderada, tan alto como ancho</td><td>Normalmente bueno</td></tr>
<tr><td>Cumulus congestus</td><td>Torres altas con forma de coliflor</td><td>Posibles chubascos; puede convertirse en cumulonimbus</td></tr>
<tr><td>Cumulus fractus</td><td>Fragmentos rotos y deshilachados</td><td>Nube que se forma o se deshace, o fractonubes bajo la lluvia</td></tr>
</table></div>
<p>Entre las variedades está <b>radiatus</b> (alineados en filas llamadas calles de nubes). Entre los rasgos complementarios están <b>pileus</b> (un capuchón liso sobre una cima que crece rápido) y <b>arcus</b> (una plataforma en la base cuando el cumulus se convierte en tormenta).</p>
<h2>El cumulus y el tiempo</h2>
<p>Los cumulus humilis pequeños y dispersos en un día soleado son señal de buen tiempo: el aire se mezcla, pero una capa estable por encima impide que las nubes crezcan. La clave es vigilar el <b>crecimiento vertical</b>. Si hacia mediodía las nubes son más altas que anchas, con cimas duras y nítidas de coliflor (congestus), pueden formarse chubascos. Si las cimas empiezan a verse fibrosas y se extienden en forma de yunque, la nube se ha convertido en un cumulonimbus y son posibles truenos, rayos, lluvia fuerte o granizo. Cuando oigas truenos, entra en un lugar cerrado.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>El <b>stratocumulus</b> forma una capa de bultos unidos con la cima plana, no cúpulas separadas.</li>
<li>El <b>altocumulus</b> está más alto y tiene elementos mucho más pequeños.</li>
<li>El <b>cumulonimbus</b> es un cumulus que ha crecido hasta ser una tormenta completa, con la cima fibrosa o en forma de yunque.</li>
</ul>
<h2>Cuándo y dónde verlo</h2>
<p>El cumulus es más frecuente sobre tierra en días cálidos y soleados de primavera y verano, y sobre mares cálidos en cualquier momento. En la costa, los cumulus suelen formarse tierra adentro durante el día mientras la playa sigue despejada, gracias a la brisa marina.</p>
<h2>Consejos para fotografiarlo</h2>
<p>Fotografía los cumulus con el sol a tu espalda para conseguir cimas blancas y brillantes sobre un azul intenso, o usa un polarizador. Un timelapse muestra cómo crecen y se deshacen. Entre los ejemplos de esta web hay un resultado real de Cumulus de Cloud Identifier; haz tu propia foto y pregunta en el chat si parece que las nubes van a crecer.</p>""",
     faq=[("¿Qué significan las nubes cúmulos?", "Los cumulus pequeños y planos indican buen tiempo. Los altos y en crecimiento (congestus) pueden traer chubascos y convertirse en tormentas más tarde."),
          ("¿Por qué los cúmulos tienen la base plana?", "El aire que asciende alcanza su nivel de condensación más o menos a la misma altura en toda la zona, así que la nube se forma de ahí hacia arriba y las bases quedan alineadas."),
          ("¿A qué altura están los cúmulos?", "Sus bases suelen estar a unos 0,5–2 km del suelo; los pequeños tienen unos cientos de metros de grosor, mientras que los congestus pueden llegar a 6 km o más."),
          ("¿Los cúmulos dan lluvia?", "Los cumulus pequeños de buen tiempo no. Los cumulus congestus pueden dar chubascos, y un cumulus que crece hasta cumulonimbus trae lluvia fuerte y truenos.")],
     related=["cumulonimbus", "stratocumulus", "pileus"]),

dict(key="cumulonimbus", kind="k1", lang="es", path="/es/tipos-de-nubes/cumulonimbus/",
     title="Cumulonimbus: la nube de tormenta, el yunque y la seguridad",
     desc="El cumulonimbus es la nube de tormenta: una torre enorme con cima en yunque que trae rayos, lluvia fuerte, granizo y rachas. Cómo reconocerlo y protegerte.",
     h1="Nubes cumulonimbus",
     intro="El cumulonimbus es el rey de las nubes: una masa colosal que puede ir desde cerca del suelo hasta lo alto de la troposfera. Es la única nube que produce rayos y truenos, y puede traer lluvia fuerte, granizo y vientos dañinos.",
     facts=[("Abreviatura", "Cb"), ("Altitud", "Base baja (a menudo 0,5–2 km); cimas normalmente a 10–15 km o más"),
            ("Compuesta de", "Gotas de agua abajo, cristales de hielo en la parte superior"),
            ("Aspecto", "Torre enorme, a menudo con una cima plana en forma de yunque"),
            ("Precipitación", "Chubascos fuertes, granizo, a veces nieve o granizo blando"), ("Tiempo", "Tormentas; busca refugio")],
     body="""<h2>Cómo reconocer el cumulonimbus</h2>
<p>El cumulonimbus ("montón de lluvia") es un cumulus que ha crecido tanto que su cima se congela. Visto de lejos parece una <b>montaña de nubes</b>, con una base oscura y a menudo deshilachada y una parte superior que se vuelve fibrosa y se extiende. Cuando la cima choca con la capa estable de la tropopausa, se aplana y forma el famoso <b>yunque</b>.</p>
<ol class="checks">
<li><b>Tamaño:</b> mucho más alto que las demás nubes, a menudo ocupa gran parte del cielo.</li>
<li><b>Cima:</b> lisa, fibrosa o en forma de yunque, no nítida como la de un cumulus en crecimiento.</li>
<li><b>Base:</b> oscura y a menudo con cortinas de lluvia, una nube de plataforma o una zona descolgada.</li>
<li><b>Truenos o rayos:</b> si oyes truenos, hay un cumulonimbus cerca.</li>
</ol>
<h2>Especies y rasgos</h2>
<p><b>Cumulonimbus calvus</b> tiene una cima que empieza a perder su forma nítida de coliflor. <b>Cumulonimbus capillatus</b> tiene una cima claramente fibrosa y helada, a menudo con yunque (<b>incus</b>). Muchos rasgos están ligados al cumulonimbus: <b>mamma</b> (bolsas bajo el yunque), <b>arcus</b> (nube de plataforma), <b>pileus</b> (capuchón), <b>praecipitatio</b> (cortinas de lluvia), <b>virga</b>, <b>murus</b> (nube muro) y <b>tuba</b> (nube embudo).</p>
<h2>El cumulonimbus y el tiempo</h2>
<p>Un cumulonimbus puede producir, a menudo en poco tiempo:</p>
<ul>
<li>Rayos y truenos</li>
<li>Lluvia muy fuerte e inundaciones repentinas</li>
<li>Granizo, a veces de gran tamaño</li>
<li>Rachas fuertes y repentinas (frentes de racha y reventones), que a menudo llegan antes que la lluvia</li>
<li>En algunas regiones y condiciones, tornados</li>
</ul>
<p>Una tormenta unicelular puede durar menos de una hora en un mismo lugar, mientras que las tormentas multicelulares organizadas, las líneas de turbonada y las supercélulas pueden durar mucho más y cubrir zonas extensas. Al llegar la tormenta, el tiempo suele volverse más fresco y racheado.</p>
<h2>Seguridad</h2>
<p>Si ves que se acerca un cumulonimbus u oyes truenos, <b>entra en un edificio o en un vehículo de techo rígido</b>. Los rayos pueden caer varios kilómetros por delante de la lluvia. Aléjate de campos abiertos, cimas, agua y árboles aislados, y espera un rato después del último trueno antes de volver a salir. Sigue siempre a tu servicio meteorológico nacional y los avisos oficiales; una foto de una nube nunca los sustituye.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>El <b>cumulus congestus</b> tiene cimas duras y nítidas de coliflor. En cuanto la cima se vuelve lisa o fibrosa, es un cumulonimbus.</li>
<li>El <b>nimbostratus</b> también da lluvia, pero es una capa plana con precipitación constante y normalmente sin truenos.</li>
</ul>
<h2>Cuándo y dónde verlo</h2>
<p>El cumulonimbus es más frecuente en tardes calurosas y húmedas de verano sobre tierra, en los trópicos durante todo el año y a lo largo de los frentes fríos en cualquier estación. Las mejores vistas se tienen a una distancia de 30 a 100 km, desde donde puedes ver la torre completa y el yunque.</p>
<h2>Consejos para fotografiarlo</h2>
<p>Fotografía las tormentas desde una distancia segura, idealmente cuando la tormenta se aleja de ti. Un gran angular capta el yunque; un timelapse muestra su crecimiento explosivo. Nunca te pongas en peligro por una foto. Después, Cloud Identifier puede confirmar si tu foto muestra un cumulonimbus o un cumulus alto, y puedes preguntar por los rasgos que has captado.</p>""",
     faq=[("¿Qué tiempo trae una nube cumulonimbus?", "Tormentas: rayos, lluvia fuerte, viento racheado y a veces granizo. Las tormentas severas pueden producir vientos dañinos, granizo grande, inundaciones repentinas o tornados."),
          ("¿Por qué los cumulonimbus tienen forma de yunque?", "El aire ascendente llega a una capa estable cerca de la tropopausa y ya no puede seguir subiendo, así que se extiende hacia los lados y forma un yunque plano y helado."),
          ("¿Qué altura puede alcanzar un cumulonimbus?", "Normalmente de 10 a 15 km, y hasta unos 18 km o más en tormentas tropicales intensas."),
          ("¿A qué distancia de una tormenta puede caer un rayo?", "Un rayo puede caer a bastante más de 10 km de la tormenta que lo origina. Si oyes truenos, estás lo bastante cerca como para que te alcance, así que busca refugio.")],
     related=["storm-clouds", "shelf-cloud", "mammatus"]),
]

PAGES += [
dict(key="mammatus", kind="k2", lang="es", path="/es/nubes-especiales/mammatus/",
     title="Nubes mammatus: significado, formación y si son peligrosas",
     desc="Las nubes mammatus son bolsas que cuelgan bajo una nube, a menudo el yunque de una tormenta. Su significado, cómo se forman y si indican algún peligro.",
     h1="Nubes mammatus",
     intro="Las mammatus son bolsas redondeadas que cuelgan de la parte inferior de una nube, como una huevera puesta del revés. Tienen un aspecto amenazante y suelen aparecer cerca de tormentas, pero por sí mismas no son peligrosas.",
     facts=[("Nombre oficial", "Mamma (rasgo suplementario)"), ("Aparece en", "Sobre todo yunques de cumulonimbus; también altocumulus, altostratus, cirrus, stratocumulus"),
            ("Aspecto", "Bolsas lisas y redondeadas que cuelgan bajo la base de una nube"),
            ("Duración", "Normalmente 10–30 minutos por campo de bolsas"), ("Tiempo", "A menudo cerca de tormentas o después de ellas")],
     body="""<h2>Qué son las nubes mammatus</h2>
<p>Las mammatus (oficialmente <b>mamma</b>, del latín «ubre» o «mama») no son un tipo de nube en sí. En la clasificación de la OMM son un <b>rasgo suplementario</b>: un patrón que aparece en la parte inferior de otra nube. Las bolsas pueden ser lisas o grumosas, medir desde unos cientos de metros hasta más de un kilómetro y cubrir buena parte del cielo.</p>
<h2>Cómo reconocerlas</h2>
<ul>
<li>Abultamientos redondeados que cuelgan <b>hacia abajo</b> desde la base de una nube</li>
<li>Frecuentes bajo el <b>yunque</b> extendido de un cumulonimbus, delante o detrás del núcleo de la tormenta</li>
<li>Más espectaculares cuando el sol bajo las ilumina de lado y brillan en naranja o rosa</li>
</ul>
<h2>Cómo se forman</h2>
<p>La mayoría de las nubes se forman en aire que asciende. Las mammatus se forman donde el aire nuboso <b>desciende</b>. Bajo el yunque de una tormenta, el aire cargado de cristales de hielo y gotitas se enfría cuando esas partículas se evaporan y subliman en el aire más seco de debajo. Ese aire frío y pesado se hunde en bolsas, arrastra la nube hacia abajo y crea los abultamientos. Los científicos aún debaten la combinación exacta de procesos, como el enfriamiento por evaporación, el hundimiento del aire más denso y los movimientos ondulatorios, pero el aire frío que desciende está en el centro de todo.</p>
<h2>¿Qué significan las nubes mammatus?</h2>
<p>Las mammatus no son tormentas y no producen tornados, granizo ni rayos. Sin embargo, como suelen formarse en los yunques de tormentas fuertes, te indican que <b>hay o ha habido una gran tormenta cerca</b>. Pueden aparecer antes de que llegue la tormenta, cuando el yunque se extiende por delante, o después de que haya pasado. Si ves mammatus y además el cielo se oscurece por el oeste, oyes truenos o notas rachas de viento, trátalo como una tormenta y busca refugio. Si la tormenta ya se ha alejado claramente, son simplemente un espectáculo.</p>
<p>Las mammatus también pueden colgar de altostratus, altocumulus, stratocumulus o cirrus, y en ocasiones de nubes de ceniza volcánica. En esos casos suelen ser menos profundas y no tienen relación con tormentas.</p>
<h2>¿Son peligrosas las nubes mammatus?</h2>
<p>Las bolsas en sí son inofensivas. Para los aviones, la zona que las rodea puede ser turbulenta, una de las razones por las que los pilotos evitan los yunques de tormenta. Para quien está en tierra, el riesgo viene de la tormenta que las origina. Sigue los avisos oficiales.</p>
<h2>Nubes parecidas</h2>
<ul>
<li><b>Asperitas</b> muestra ondulaciones caóticas en la base de la nube, no bolsas colgantes separadas.</li>
<li><b>Cumulus fractus o jirones</b> son fragmentos deshilachados que flotan bajo una nube, no abultamientos lisos unidos a ella.</li>
</ul>
<h2>Consejos para fotografiarlas</h2>
<p>Las mejores fotos de mammatus se consiguen cerca del atardecer, cuando el sol bajo entra por debajo del yunque e ilumina las bolsas de lado. Usa un gran angular e incluye el paisaje para dar escala. Haz una foto con Cloud Identifier para comprobar de qué nube cuelgan las mammatus y pregunta en el chat qué indican sobre la tormenta.</p>""",
     faq=[("¿Qué significan las nubes mammatus?", "Normalmente indican que hay o ha habido una tormenta fuerte cerca, porque casi siempre se forman bajo yunques de cumulonimbus. No son una tormenta en sí."),
          ("¿Las nubes mammatus anuncian un tornado?", "No. Pueden aparecer cerca de tormentas severas que producen tornados, pero no los causan ni los predicen."),
          ("¿Cuánto duran las nubes mammatus?", "Cada bolsa cambia en minutos; un campo de mammatus suele durar entre 10 y 30 minutos.")],
     related=["cumulonimbus", "storm-clouds", "asperitas"]),

dict(key="lenticular", kind="k2", lang="es", path="/es/nubes-especiales/nubes-lenticulares/",
     title="Nubes lenticulares: qué significan y cómo se forman",
     desc="Las nubes lenticulares son nubes lisas con forma de lente u ovni cerca de montañas. Qué significan, cómo las forman las ondas de montaña y por qué no se mueven.",
     h1="Nubes lenticulares",
     intro="Las nubes lenticulares son nubes lisas, con forma de lente o de platillo, que permanecen casi inmóviles, a menudo cerca de montañas. A veces se confunden con ovnis y revelan ondas invisibles en el viento.",
     facts=[("Nombre oficial", "Especie lenticularis (Altocumulus, Cirrocumulus, Stratocumulus)"), ("Altitud", "Sobre todo nivel medio; también bajas o altas"),
            ("Aspecto", "Formas lisas de lente, almendra o platillo, a veces apiladas"),
            ("Se forman en", "Ondas de montaña a sotavento de colinas y cordilleras"), ("Tiempo", "Viento fuerte en altura; turbulencia; a veces aumento de humedad")],
     body="""<h2>Qué son las nubes lenticulares</h2>
<p>En la clasificación de la OMM, lenticular es una <b>especie</b> llamada lenticularis. Aparece sobre todo como <b>altocumulus lenticularis</b> (el clásico «platillo volante» de nivel medio) y también como stratocumulus o cirrocumulus lenticularis. Su nombre viene del latín <i>lenticula</i>, lenteja, por su forma de lente.</p>
<h2>Cómo reconocerlas</h2>
<ul>
<li>Contornos <b>muy lisos</b>, a menudo con bordes nítidos</li>
<li>Formas de lente, almendra, puro o platillo, a veces <b>apiladas</b> como una pila de platos</li>
<li><b>Se quedan en su sitio</b> mientras el viento sopla a través de ellas</li>
<li>A menudo en filas a sotavento de una cordillera, o cubriendo una cumbre</li>
<li>Son frecuentes los colores irisados en los bordes</li>
</ul>
<h2>Cómo se forman</h2>
<p>Cuando un viento fuerte y constante sopla sobre una montaña o colina, el aire se ve obligado a subir y luego desciende al otro lado, creando una serie de ondas a sotavento, como las ondulaciones detrás de una roca en un arroyo. Se llaman <b>ondas de montaña</b> u ondas de sotavento. Donde el aire húmedo sube en la cresta de una onda, se enfría y se condensa en nube; donde vuelve a bajar, la nube se evapora. El aire sigue moviéndose, pero el patrón de ondas queda fijo al relieve, así que la nube parece inmóvil. Varias capas húmedas a distintas alturas dan una pila de lentes.</p>
<p>Una nube posada directamente sobre una cima se llama <b>nube de capuchón</b> (o de sombrero); las nubes del tren de ondas a sotavento son nubes de onda. Bajo ondas fuertes puede formarse más abajo una nube de <b>rotor</b> turbulenta.</p>
<h2>¿Qué significan las nubes lenticulares?</h2>
<p>Las nubes lenticulares te indican que soplan <b>vientos fuertes</b> sobre el relieve a su altura y que el aire es estable con una capa húmeda. Para quien está en el valle suelen ser inofensivas, pero pueden significar:</p>
<ul>
<li><b>Turbulencia</b> para los aviones, sobre todo bajo las ondas, en la zona del rotor. Los pilotos de planeador usan esas mismas ondas para ganar altura.</li>
<li><b>Viento fuerte</b> en cumbres y crestas, algo importante para excursionistas y escaladores.</li>
<li>En algunas zonas de montaña, aumento de humedad antes de un sistema meteorológico. Si las lenticulares se espesan y bajan, el tiempo puede empeorar más tarde, aunque esto varía según la región.</li>
</ul>
<h2>Dónde verlas</h2>
<p>Las nubes lenticulares son comunes cerca de grandes montañas y cordilleras: las Rocosas y Sierra Nevada, los Andes, los Alpes, los Alpes del Sur de Nueva Zelanda, volcanes como el monte Fuji y el monte Rainier, y también a sotavento de colinas más pequeñas cuando el viento es fuerte. Pueden aparecer en cualquier época del año.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>El <b>altocumulus común</b> está formado por muchas nubecillas pequeñas y se desplaza con el viento.</li>
<li>El <b>pileus</b> es un capuchón liso sobre un cumulus en crecimiento, no ligado a una montaña.</li>
<li>Las <b>estelas de condensación</b> son líneas largas y rectas.</li>
</ul>
<h2>Consejos para fotografiarlas</h2>
<p>La luz rasante del amanecer y el atardecer resalta las superficies lisas y el color. Incluye la montaña para mostrar cómo la nube está ligada al relieve. Un timelapse muestra la nube quieta mientras otras nubes pasan a toda velocidad. Cloud Identifier puede confirmar una nube lenticular y decirte a qué género pertenece.</p>""",
     faq=[("¿Qué significan las nubes lenticulares?", "Indican viento fuerte soplando sobre colinas o montañas en una capa estable y húmeda. A menudo significan turbulencia en altura y viento fuerte en zonas elevadas."),
          ("¿Por qué no se mueven las nubes lenticulares?", "El aire pasa a través de ellas, pero la onda de montaña que las crea está fija al relieve, así que la nube se forma continuamente por barlovento y se evapora por sotavento."),
          ("¿Son peligrosas las nubes lenticulares?", "No en tierra, pero indican turbulencia para los aviones y viento fuerte para escaladores y excursionistas en crestas y cumbres.")],
     related=["altocumulus", "pileus", "kelvin-helmholtz"]),

dict(key="shelf-cloud", kind="k2", lang="es", path="/es/nubes-especiales/nube-de-plataforma/",
     title="Nube de plataforma (arcus): qué significa y qué hacer",
     desc="La nube de plataforma o arcus es una nube baja en forma de cuña en el frente de una tormenta. Qué significa, cómo se distingue de la nube muro y qué hacer.",
     h1="Nube de plataforma (arcus)",
     intro="La nube de plataforma es una nube larga, baja y en forma de cuña en el borde delantero de una tormenta o línea de turbonada. Marca el frente de racha, y suelen seguirle en minutos viento fuerte y lluvia intensa.",
     facts=[("Nombre oficial", "Arcus (rasgo suplementario)"), ("Aparece en", "Cumulonimbus, a veces grandes cumulus"),
            ("Altitud", "Baja, unida a la base de la tormenta"), ("Aspecto", "Banda oscura y estratificada en forma de cuña o repisa"),
            ("Tiempo", "Rachas repentinas, bajada de temperatura, lluvia intensa, rayos")],
     body="""<h2>Qué es una nube de plataforma</h2>
<p>En la clasificación de la OMM, la nube de plataforma (en inglés <i>shelf cloud</i>) es un tipo de <b>arcus</b>, un rasgo suplementario del cumulonimbus (y a veces del cumulus). Se forma a lo largo del <b>frente de racha</b>, el límite donde el aire frío que sale de una tormenta se mete por debajo del aire cálido y húmedo que tiene delante. El aire cálido se eleva y se condensa en una repisa larga y baja que parece avanzar hacia ti.</p>
<h2>Cómo reconocerla</h2>
<ol class="checks">
<li><b>Posición:</b> en el borde delantero de la tormenta, por delante de la lluvia fuerte.</li>
<li><b>Forma:</b> una cuña o repisa, lisa o en capas por arriba, a menudo deshilachada y turbulenta por debajo.</li>
<li><b>Longitud:</b> puede extenderse por todo el horizonte a lo largo de una línea de turbonada.</li>
<li><b>Color:</b> de gris oscuro a negro azulado, a veces con una superficie superior más clara y estratificada.</li>
</ol>
<h2>Qué significa</h2>
<p>Una nube de plataforma significa que el aire frío que sale de una tormenta está a punto de llegar. Cuando pase por encima, espera <b>una racha de viento repentina</b>, a veces lo bastante fuerte para causar daños, una <b>bajada de temperatura</b> notable y después <b>lluvia intensa</b>, a menudo con rayos y a veces granizo. Es habitual que se emitan avisos por tormentas fuertes en líneas de turbonada con nubes de plataforma espectaculares, porque sus vientos pueden causar daños.</p>
<h2>Seguridad</h2>
<p>Si ves acercarse una nube de plataforma, <b>entra ya en un edificio</b> o en un vehículo cerrado. Asegura los objetos sueltos y aléjate de árboles y del agua. No esperes a que empiece a llover: las rachas más fuertes suelen llegar justo con el frente de racha, y los rayos pueden caer antes que la lluvia. Sigue a tu servicio meteorológico nacional y los avisos oficiales.</p>
<h2>Nube de plataforma frente a nube muro</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nube de plataforma</th><th>Nube muro</th></tr>
<tr><td>Ubicación</td><td>Borde delantero de la tormenta</td><td>Bajo la corriente ascendente principal, normalmente hacia la parte trasera de la zona de lluvia</td></tr>
<tr><td>Movimiento del aire</td><td>Salida: aire que sale de la tormenta</td><td>Entrada: aire que entra en la tormenta</td></tr>
<tr><td>Forma</td><td>Larga, en cuña, inclinada</td><td>Bloque aislado y descendido bajo la base</td></tr>
<tr><td>Rotación</td><td>Normalmente sin rotación persistente</td><td>Puede rotar; puede preceder a tornados</td></tr>
</table></div>
<p>Una nube muro que rota es señal de una posible supercélula tornádica; una nube de plataforma por lo general no lo es, pero ambas pertenecen a tormentas peligrosas.</p>
<h2>Cuándo y dónde verla</h2>
<p>Las nubes de plataforma son más frecuentes en tormentas y líneas de turbonada de la estación cálida, a menudo asociadas a frentes fríos, pero pueden aparecer donde una tormenta produzca una salida de aire fuerte. Los paisajes llanos y las costas ofrecen las vistas más claras.</p>
<h2>Otras nubes parecidas</h2>
<ul>
<li>La <b>nube rollo</b> (volutus) es un tubo de nube separado de la base de la tormenta que parece rodar horizontalmente.</li>
<li>El <b>stratocumulus bajo</b> puede verse oscuro, pero no está unido a una tormenta ni va acompañado de truenos.</li>
</ul>
<h2>Consejos para fotografiarla</h2>
<p>Las nubes de plataforma están entre los rasgos de tormenta más fotografiados, pero avanzan rápido. Fotografíalas desde un refugio o un lugar seguro con vía de escape, usa un gran angular y márchate antes de que llegue el frente de racha. Después, una foto en Cloud Identifier te ayuda a confirmar lo que viste y a aprender más en el chat.</p>""",
     faq=[("¿Qué significa una nube de plataforma?", "Significa que se acerca el frente de racha de una tormenta: en pocos minutos suelen llegar rachas fuertes y repentinas, una bajada de temperatura y lluvia intensa."),
          ("¿Una nube de plataforma es un tornado?", "No. Las nubes de plataforma marcan la salida de aire, no la rotación. Aun así pueden traer vientos lineales dañinos, así que ponte a cubierto."),
          ("¿Qué diferencia hay entre una nube de plataforma y una nube muro?", "La nube de plataforma es una cuña larga en el borde delantero de una tormenta; la nube muro es un bloque descendido, a veces rotatorio, bajo la corriente ascendente de la tormenta.")],
     related=["cumulonimbus", "storm-clouds", "mammatus"]),

dict(key="contrails", kind="k2", lang="es", path="/es/nubes-especiales/estelas-de-condensacion/",
     title="Estelas de condensación: por qué los aviones dejan rastro",
     desc="Las estelas de condensación son nubes lineales que forman los gases de los aviones en aire frío y húmedo. Por qué unas desaparecen y otras se extienden.",
     h1="Estelas de condensación",
     intro="Las estelas de condensación son nubes en forma de línea que se forman detrás de los aviones. Que desaparezcan en segundos o se extiendan por el cielo te dice cuánta humedad hay en altura.",
     facts=[("Nombre oficial", "Cirrus homogenitus (nube inducida por aviones)"), ("Altitud", "Nivel de crucero, normalmente unos 8–12 km (26.000–40.000 ft)"),
            ("Compuestas de", "Cristales de hielo"), ("Aspecto", "Líneas blancas rectas, a veces extendidas en capas"),
            ("Tiempo", "Estelas persistentes que se extienden indican aire húmedo en altura")],
     body="""<h2>Qué son las estelas de condensación</h2>
<p>Los motores de los aviones queman combustible y expulsan gases calientes y húmedos con vapor de agua y partículas diminutas. A altitud de crucero el aire está extremadamente frío, a menudo por debajo de unos −40 °C, así que el vapor de agua se condensa y se congela rápidamente sobre esas partículas y forma un rastro de cristales de hielo. La edición de 2017 del Atlas Internacional de Nubes de la OMM las clasifica como nubes <b>homogenitus</b>, nubes creadas por la actividad humana; una estela persistente es un cirrus homogenitus.</p>
<h2>Por qué unas estelas desaparecen y otras se quedan</h2>
<ul>
<li><b>Estelas de corta duración:</b> desaparecen en segundos o en un minuto. El aire que las rodea es seco, así que los cristales de hielo se subliman enseguida.</li>
<li><b>Estelas persistentes:</b> duran muchos minutos u horas. El aire está cerca de la saturación respecto al hielo, así que los cristales sobreviven.</li>
<li><b>Estelas que se extienden:</b> se ensanchan en capas parecidas a cirrus. El aire en altura es lo bastante húmedo para que el hielo crezca, y la cizalladura del viento las estira. Cuando evolucionan a cirrus que ya no parecen una estela, el Atlas de Nubes las llama cirrus homomutatus.</li>
</ul>
<h2>Qué dicen las estelas sobre el tiempo</h2>
<p>Las estelas son una forma útil de ver la humedad en altura. Si los aviones dejan estelas duraderas que se extienden, la alta atmósfera está húmeda, algo que puede ocurrir cuando se acerca un sistema frontal. Si las estelas desaparecen enseguida, el aire en altura es seco, lo que suele ir con tiempo estable. Es solo una pista: cuándo llega la lluvia, y si llega, depende de mucho más que una observación.</p>
<h2>Cómo reconocer las estelas</h2>
<ol class="checks">
<li><b>Líneas rectas,</b> a menudo cruzadas formando una cuadrícula cerca de rutas aéreas con mucho tráfico.</li>
<li><b>Un avión</b> en el extremo delantero, o un rastro que empieza de la nada y termina de golpe.</li>
<li><b>Huecos</b> justo detrás de los motores, donde los gases aún no se han enfriado lo bastante para condensarse.</li>
<li><b>En fases posteriores</b> pueden verse pequeños grumos o «bucles» a lo largo de la estela cuando se deshace.</li>
</ol>
<h2>Estelas de disipación y otros efectos</h2>
<p>A veces un avión que atraviesa una capa fina de nubes deja en su lugar un <b>canal despejado</b>, llamado estela de disipación. Los aviones que suben o bajan a través de nubes de agua subfundida también pueden abrir agujeros en ellas, lo que puede crear un agujero de caída (<i>fallstreak hole</i>) o «nube perforada».</p>
<h2>Estelas y clima</h2>
<p>Las estelas persistentes y los cirrus de estela retienen parte del calor que sale de la Tierra, sobre todo de noche, y los investigadores las estudian como parte del impacto climático de la aviación. Algunas aerolíneas y proyectos de control aéreo están probando rutas que evitan las capas húmedas donde se forman estelas persistentes.</p>
<h2>Nubes parecidas</h2>
<ul>
<li>Los <b>cirrus naturales</b> forman filamentos y ganchos, no líneas perfectamente rectas, y no siguen rutas de vuelo.</li>
<li>El <b>cirrostratus</b> es un velo uniforme; las estelas antiguas que se extienden pueden confundirse con él.</li>
</ul>
<h2>Consejos para fotografiarlas</h2>
<p>Las estelas iluminadas por el sol poniente se vuelven doradas y rosadas cuando el suelo ya está oscuro. Un teleobjetivo puede captar el propio avión. ¿No sabes si una franja es una estela o un cirrus natural? Pregúntale a Cloud Identifier con una foto.</p>""",
     faq=[("¿Por qué unos aviones dejan estela y otros no?", "Depende del aire por el que vuela el avión. En aire muy frío y húmedo, los gases forman nubes de hielo duraderas; en aire seco, cualquier estela se evapora en segundos."),
          ("¿Las estelas de condensación anuncian lluvia?", "Las estelas duraderas que se extienden muestran que el aire en altura está húmedo, algo que puede ocurrir antes de un frente. Es una pista débil, no un pronóstico."),
          ("¿Las estelas de condensación son nubes?", "Sí. Son nubes de hielo formadas por los aviones. La OMM las clasifica como homogenitus, nubes causadas por la actividad humana.")],
     related=["cirrus", "cirrostratus", "clouds-and-weather-forecast"]),

dict(key="fog", kind="k2", lang="es", path="/es/nubes-especiales/niebla/",
     title="Niebla: tipos de niebla, cómo se forma y cuándo se disipa",
     desc="La niebla es una nube a ras de suelo. Conoce los tipos de niebla (radiación, advección, orográfica, de vapor), cómo se forman, cuándo se disipa y cómo conducir.",
     h1="Niebla",
     intro="La niebla es una nube que toca el suelo: gotitas de agua diminutas suspendidas en el aire que reducen la visibilidad por debajo de 1 km. Se forma cuando el aire cerca de la superficie se enfría hasta su punto de rocío o recibe suficiente humedad extra.",
     facts=[("Definición oficial", "Visibilidad inferior a 1 km por gotitas en suspensión"), ("Tipo de nube", "Stratus a ras de suelo"),
            ("Neblina", "Igual, pero con visibilidad de 1 km o más"), ("Momentos habituales", "Noches despejadas y en calma y primeras horas de la mañana; mares fríos"),
            ("Tiempo", "En calma y húmedo; suele disiparse a media mañana")],
     body="""<h2>Qué es la niebla</h2>
<p>La niebla está formada por las mismas gotitas diminutas que una nube stratus. La única diferencia es que su base está en el suelo. Los meteorólogos hablan de <b>niebla</b> cuando la visibilidad es inferior a 1 km y de <b>neblina</b> cuando el aire está brumoso por las gotitas pero la visibilidad es de 1 km o más. La niebla se forma cuando el aire se enfría hasta su punto de rocío o cuando se le añade humedad hasta saturarlo.</p>
<h2>Tipos de niebla</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Cómo se forma</th><th>Lugar y momento típicos</th></tr>
<tr><td>Niebla de radiación</td><td>El suelo pierde calor en una noche despejada y en calma y enfría el aire que tiene encima</td><td>Valles y zonas bajas, mañanas de otoño e invierno</td></tr>
<tr><td>Niebla de advección</td><td>Aire cálido y húmedo circula sobre una superficie fría</td><td>Costas con corrientes frías, mares fríos, suelo nevado</td></tr>
<tr><td>Niebla orográfica</td><td>El aire húmedo es empujado ladera arriba y se enfría al subir</td><td>Piedemontes y laderas de montaña</td></tr>
<tr><td>Niebla de vapor (de evaporación)</td><td>Aire frío pasa sobre agua mucho más cálida</td><td>Lagos y ríos en mañanas frías, «humo de mar»</td></tr>
<tr><td>Niebla frontal</td><td>La lluvia cae en aire frío y lo satura</td><td>Por delante de frentes cálidos</td></tr>
<tr><td>Niebla engelante</td><td>Gotitas de niebla por debajo de 0 °C que se congelan al tocar algo</td><td>Invierno; forma cencellada en árboles y superficies</td></tr>
</table></div>
<h2>¿Cuándo se disipa la niebla?</h2>
<p>La niebla de radiación suele <b>disiparse durante la mañana</b> a medida que el sol calienta el suelo: la niebla se adelgaza desde los bordes, se eleva formando una capa baja de stratus y luego se rompe en stratocumulus o cumulus. En invierno, con un sol débil y una inversión fuerte, la niebla puede durar todo el día. La niebla de advección depende del viento y de la temperatura del mar, así que la niebla costera puede quedarse días o entrar y salir con la brisa marina.</p>
<h2>Qué dice la niebla sobre el tiempo</h2>
<p>La niebla de radiación se forma con cielo despejado y viento flojo, lo que suele indicar altas presiones; cuando se disipa, el día suele ser bueno. Muchos refranes populares relacionan la niebla matinal con buen tiempo por este motivo. En cambio, la niebla que llega con lluvia o llovizna está más probablemente ligada a un frente. Son pistas, no pronósticos.</p>
<h2>Seguridad</h2>
<p>La niebla es un peligro real en carretera, en el mar y en el aire. Si conduces con niebla, reduce la velocidad, usa las luces de cruce y las antiniebla donde esté permitido, aumenta la distancia de seguridad y evita frenazos bruscos. La niebla engelante puede helar las carreteras. Consulta los avisos oficiales de niebla y la información de tráfico.</p>
<h2>Fenómenos parecidos</h2>
<ul>
<li>La <b>calima</b> se debe a partículas secas como polvo o contaminación; el aire no es húmedo y el cielo se ve parduzco o azulado.</li>
<li>El <b>stratus bajo</b> es la misma nube con la base por encima del suelo.</li>
<li>El <b>humo</b> huele y suele tener un tono amarillento o marrón.</li>
</ul>
<h2>Consejos para fotografiarla</h2>
<p>La niebla da algunas de las fotos con más atmósfera. Sal temprano, fotografía desde lo alto de un valle para captar un «mar de nubes» o desde dentro para atrapar los rayos de sol entre los árboles. Expón un poco más claro de lo que sugiere la cámara para que la niebla se vea blanca. Una foto en Cloud Identifier puede distinguir la niebla del stratus bajo y explicar cómo se formó.</p>""",
     faq=[("¿Qué diferencia hay entre niebla y neblina?", "Ambas son gotitas de agua en suspensión. Es niebla cuando la visibilidad es inferior a 1 km y neblina cuando es de 1 km o más."),
          ("¿La niebla es una nube?", "Sí. La niebla es una nube de tipo stratus cuya base está en el suelo."),
          ("¿Por qué se forma la niebla de noche?", "En noches despejadas y en calma, el suelo pierde calor y enfría el aire que tiene justo encima. Cuando el aire se enfría hasta su punto de rocío, las gotitas se condensan y se forma la niebla."),
          ("¿Cuándo se disipa la niebla de la mañana?", "Normalmente a media mañana, cuando el sol calienta el suelo. En invierno, bajo una inversión fuerte, puede durar todo el día.")],
     related=["stratus", "stratocumulus", "clouds-and-weather-forecast"]),
]

PAGES += [
dict(key="noctilucent", kind="k2", lang="es", path="/es/nubes-especiales/nubes-noctilucentes/",
     title="Nubes noctilucentes: cuándo y dónde ver las nubes que brillan",
     desc="Las nubes noctilucentes son las más altas de la Tierra y brillan azuladas en las noches de verano. Qué son, cuándo y dónde verlas y cómo fotografiarlas.",
     h1="Nubes noctilucentes",
     intro="Las nubes noctilucentes, o nubes que brillan de noche, son las más altas de la atmósfera terrestre, a unos 80 km de altura. En las noches de verano resplandecen con un tono azul plateado en el cielo del crepúsculo, mucho después de la puesta de sol.",
     facts=[("También llamadas", "Nubes mesosféricas polares"), ("Altitud", "Unos 76–85 km, en la mesosfera"),
            ("Formadas por", "Cristales de hielo diminutos"), ("Aspecto", "Velos, bandas y ondas de azul eléctrico o plateado en el crepúsculo"),
            ("Temporada", "Aprox. de finales de mayo a principios de agosto (norte); de finales de nov. a feb. (sur)"), ("Latitud", "Sobre todo entre unos 50 y 70°")],
     body="""<h2>Qué son las nubes noctilucentes</h2>
<p>Todas las nubes de los diez géneros principales se forman en la troposfera, la capa más baja de la atmósfera, por debajo de unos 12 a 18 km. Las nubes noctilucentes son distintas: se forman en la <b>mesosfera</b>, a unos 80 km del suelo, cerca del borde del espacio. Están hechas de cristales de hielo extremadamente pequeños que se forman sobre partículas de polvo, posiblemente restos de meteoros, en la parte más fría de la atmósfera, donde en verano la temperatura puede bajar de unos −130 °C. Vistas desde el espacio se llaman nubes mesosféricas polares.</p>
<h2>Por qué brillan de noche</h2>
<p>Las nubes noctilucentes son demasiado tenues para verse de día. Tras la puesta de sol, cuando el sol está aproximadamente entre 6 y 16 grados bajo el horizonte, la atmósfera baja queda en sombra, pero estas nubes tan altas siguen iluminadas por el sol. Entonces resplandecen sobre el cielo crepuscular más oscuro. Por eso se ven hacia el norte (en el hemisferio norte) o hacia el sur (en el hemisferio sur), en las horas posteriores al atardecer o previas al amanecer.</p>
<h2>Cómo reconocerlas</h2>
<ol class="checks">
<li><b>Hora:</b> crepúsculo profundo, a menudo 1 o 2 horas después de la puesta de sol o antes del amanecer.</li>
<li><b>Dirección:</b> bajas sobre el horizonte del lado del polo, donde el sol está bajo el horizonte.</li>
<li><b>Color:</b> azul eléctrico, plateado o blanco, a veces con bordes dorados cerca del horizonte.</li>
<li><b>Estructura:</b> bandas finas, dibujos en espiga, ondulaciones y remolinos.</li>
<li><b>Iluminación:</b> siguen brillantes mientras las nubes más bajas se ven oscuras, a contraluz.</li>
</ol>
<h2>Cuándo y dónde verlas</h2>
<p>En el hemisferio norte la temporada va aproximadamente de finales de mayo a principios de agosto, con su máximo hacia el solsticio de verano. En el hemisferio sur va más o menos de finales de noviembre a febrero. Las mejores latitudes están entre unos 50° y 70°: gran parte de Canadá, el norte de Estados Unidos, Reino Unido, Escandinavia, el norte de Europa y Rusia, y el extremo sur de Sudamérica. Algunos años se han observado a latitudes más bajas. Más cerca de los polos, el cielo de verano es demasiado claro para que destaquen.</p>
<h2>¿Influyen en el tiempo?</h2>
<p>No. Las nubes noctilucentes están muy por encima de los fenómenos meteorológicos y no dicen nada sobre lluvia o tormentas. Los científicos las estudian porque son sensibles a la temperatura y al vapor de agua de la alta atmósfera. Las observaciones sugieren que se han vuelto más frecuentes y brillantes desde que se describieron por primera vez en 1885, algo que podría estar relacionado con cambios en la alta atmósfera, un campo de investigación activo.</p>
<h2>Nubes con las que se confunden</h2>
<ul>
<li>Los <b>cirrus al atardecer</b> solo se iluminan poco después de la puesta de sol y pronto se vuelven grises; las noctilucentes brillan mucho más tarde y tienen un tono azulado.</li>
<li>La <b>aurora</b> brilla por el propio gas, normalmente en verde o rojo, y se mueve en cortinas; las noctilucentes reflejan luz solar y tienen una textura fina y estable.</li>
<li>Las <b>estelas de cohetes</b> también pueden brillar en el crepúsculo, pero suelen durar poco y a menudo tienen forma de espiral.</li>
</ul>
<h2>Consejos para fotografiarlas</h2>
<p>Usa un trípode y exposiciones de unos segundos; el modo noche del móvil suele funcionar bien. Enfoca a infinito, incluye un primer plano a contraluz y apunta hacia el horizonte del lado del polo. Si fotografías una nube y no sabes bien qué es, Cloud Identifier te ayuda a distinguir cirrus altos en el crepúsculo de otras nubes y responde a tus preguntas en el chat.</p>""",
     faq=[("¿Cuándo se pueden ver las nubes noctilucentes?", "En el hemisferio norte, aproximadamente de finales de mayo a principios de agosto, y en el hemisferio sur, de finales de noviembre a febrero, en pleno crepúsculo tras la puesta de sol o antes del amanecer."),
          ("¿A qué altura están las nubes noctilucentes?", "A unos 76 a 85 km, en la mesosfera, mucho más alto que cualquier nube común."),
          ("¿Por qué las nubes noctilucentes son azules?", "Las ilumina luz solar que ha atravesado la alta atmósfera, donde el ozono absorbe parte de la luz roja, y los diminutos cristales de hielo dispersan la luz con mucha eficacia.")],
     related=["cirrus", "cloud-photography-tips", "cloud-altitude-levels"]),

dict(key="kelvin-helmholtz", kind="k2", lang="es", path="/es/nubes-especiales/kelvin-helmholtz/",
     title="Nubes Kelvin-Helmholtz: nubes con forma de olas rompiendo",
     desc="Las nubes Kelvin-Helmholtz parecen olas del mar rompiendo en el cielo. Cómo las crea la cizalladura del viento, lo raras que son, qué indican y cómo verlas.",
     h1="Nubes Kelvin-Helmholtz",
     intro="Las nubes Kelvin-Helmholtz parecen una fila de olas rompiendo que se enroscan sobre la parte alta de una capa de nubes. Duran poco y revelan una fuerte cizalladura del viento entre dos capas de aire.",
     facts=[("Nombre oficial", "Fluctus (rasgo suplementario)"), ("Aparece en", "Cirrus, altocumulus, stratocumulus, stratus y a veces cumulus"),
            ("Aspecto", "Olas o crestas enroscadas y regularmente espaciadas en el borde de una nube"),
            ("Duración", "Normalmente solo minutos"), ("Tiempo", "Fuerte cizalladura del viento; posible turbulencia en altura")],
     body="""<h2>Qué son las nubes Kelvin-Helmholtz</h2>
<p>La OMM llama a este patrón <b>fluctus</b>, un rasgo suplementario incorporado en la edición de 2017 del Atlas Internacional de Nubes. Su nombre honra a Lord Kelvin y a Hermann von Helmholtz, que estudiaron la física de la inestabilidad que lo produce. Puede aparecer en varios tipos de nubes, sobre todo en cirrus, altocumulus y stratocumulus.</p>
<h2>Cómo se forman</h2>
<p>Cuando dos capas de aire, una encima de otra, se mueven a distinta velocidad o en distinta dirección, la frontera entre ellas puede volverse inestable. La capa superior, más rápida, arrastra la parte alta de la inferior, que se enrolla en una serie de olas. Es el mismo proceso que forma las ondulaciones del viento sobre el agua y hace que las olas se encorven. Si la capa inferior es lo bastante húmeda como para contener nubes, las olas se hacen visibles como ondas Kelvin-Helmholtz. Esta inestabilidad necesita una <b>fuerte cizalladura vertical del viento</b> y una capa que no sea demasiado estable.</p>
<h2>Cómo reconocerlas</h2>
<ul>
<li>Una fila de <b>crestas regularmente espaciadas</b> que se enroscan en la misma dirección</li>
<li>Parecen olas rompiendo vistas de perfil, o una fila de ganchos</li>
<li>Suelen estar en la parte superior o en el borde de una capa de nubes</li>
<li>Cambian y desaparecen en minutos, así que hay que ser rápido</li>
</ul>
<h2>¿Qué significan?</h2>
<p>Las nubes Kelvin-Helmholtz indican que a esa altura hay una <b>fuerte cizalladura del viento</b>. Para los aviones puede significar turbulencia, y el mismo proceso ocurre en aire despejado, donde provoca la turbulencia en aire claro que los pilotos no pueden ver. Desde el suelo, las nubes en sí son inofensivas y no son una señal fiable de pronóstico. Suelen aparecer en días de viento, a veces cerca de frentes o en zonas de montaña.</p>
<h2>¿Son raras?</h2>
<p>La inestabilidad es habitual en la atmósfera, pero solo se ve cuando hay una capa de nubes justo a la altura adecuada, y las olas duran apenas unos minutos. Por eso las ondas Kelvin-Helmholtz bien definidas se consideran poco comunes y son muy apreciadas por los aficionados a observar el cielo. Las versiones menos perfectas, unas cuantas ondulaciones en el borde de una nube, se ven con más frecuencia si te fijas.</p>
<h2>Dónde verlas</h2>
<p>Busca en días de viento con una capa de nubes cerca del nivel donde cambia el viento, por ejemplo cerca de frentes, sobre montañas o en la parte alta de una capa de bruma. Pueden aparecer en cualquier estación y en cualquier parte del mundo.</p>
<h2>Nubes con las que se confunden</h2>
<ul>
<li>Las nubes <b>undulatus</b> muestran olas u ondulaciones paralelas, pero no se enroscan.</li>
<li>Las <b>nubes lenticulares</b> son lentes lisas que permanecen en el mismo sitio.</li>
<li><b>Asperitas</b> es una base de nube ondulada y caótica.</li>
</ul>
<h2>Consejos para fotografiarlas</h2>
<p>Ten la cámara lista en días de viento con nubes en capas y dispara una ráfaga o un vídeo corto en cuanto veas formarse las crestas. La luz lateral de un sol bajo da profundidad a las olas. Con una foto, Cloud Identifier te dice a qué nube pertenecen las olas, y puedes preguntar en el chat qué significa fluctus.</p>""",
     faq=[("¿Qué causa las nubes Kelvin-Helmholtz?", "Una fuerte cizalladura del viento: una capa de aire más rápida que se mueve sobre otra más lenta enrolla la parte alta de la capa inferior, nubosa, en olas que se enroscan."),
          ("¿Son peligrosas las nubes Kelvin-Helmholtz?", "No desde el suelo. Indican cizalladura del viento y posible turbulencia para los aviones."),
          ("¿Cuánto duran las olas Kelvin-Helmholtz?", "Normalmente solo unos minutos antes de deshacerse o suavizarse.")],
     related=["lenticular", "asperitas", "altocumulus"]),

dict(key="virga", kind="k2", lang="es", path="/es/nubes-especiales/virga/",
     title="Virga: la lluvia que nunca llega al suelo",
     desc="La virga es lluvia o nieve que cae de una nube y se evapora antes de llegar al suelo. Cómo es la virga, por qué se produce, qué significa y qué riesgos tiene.",
     h1="Virga",
     intro="La virga son estelas de lluvia o nieve que cuelgan bajo una nube y se evaporan antes de llegar al suelo. Parecen tentáculos de medusa grises o blancos que salen de la base de la nube.",
     facts=[("Nombre oficial", "Virga (rasgo suplementario)"), ("Aparece en", "Altocumulus, altostratus, cirrocumulus, stratocumulus, cumulus, cumulonimbus, nimbostratus"),
            ("Aspecto", "Estelas o cortinas que cuelgan de la base y se desvanecen antes del suelo"),
            ("Frecuente en", "Climas secos, tardes cálidas, antes de los frentes"), ("Tiempo", "Aire seco bajo la nube; posibles rachas de viento")],
     body="""<h2>Qué es la virga</h2>
<p>Virga (del latín «vara» o «rama») es un <b>rasgo suplementario</b> en la clasificación de la OMM: estelas de precipitación que cuelgan de la base de una nube y no llegan a la superficie. La precipitación es real, pero el aire bajo la nube es tan seco que las gotas o los copos se evaporan o subliman durante la caída. Cuando la precipitación sí llega al suelo, el rasgo se llama praecipitatio.</p>
<h2>Cómo reconocerla</h2>
<ol class="checks">
<li><b>Estelas</b> que cuelgan en vertical o inclinadas desde la base de una nube.</li>
<li><b>Extremos que se desvanecen:</b> las estelas se adelgazan y desaparecen antes de tocar el suelo.</li>
<li><b>Forma curvada:</b> a menudo se doblan, porque el viento cambia con la altura y las partículas caen a distintas velocidades.</li>
<li><b>Textura:</b> la virga de lluvia se ve gris y lisa; la de nieve suele ser más blanca y fibrosa.</li>
</ol>
<p>Las estelas de caída que cuelgan de cirrus o cirrocumulus son virga de hielo que cae de nubes altas. Un «agujero de caída» (fallstreak hole) es un hueco en una capa de nubes subfundidas donde se ha formado hielo que ha caído, a menudo provocado por un avión.</p>
<h2>Por qué se produce la virga</h2>
<p>La virga es habitual cuando el aire entre la base de la nube y el suelo es cálido y seco: en desiertos y regiones semiáridas, en tardes calurosas de verano con bases de nubes altas, y antes de los frentes cálidos, cuando la primera precipitación cae en un aire que aún no se ha humedecido. Al evaporarse, la lluvia humedece el aire de abajo, así que la virga es a menudo la primera fase de una lluvia que acaba llegando al suelo.</p>
<h2>Qué significa la virga</h2>
<p>La virga indica que el aire bajo la nube está seco. También puede significar:</p>
<ul>
<li><b>Rachas de viento:</b> la evaporación enfría el aire, que puede descender con rapidez. Bajo la virga de nubes convectivas esto puede crear fuertes corrientes descendentes y rachas repentinas, llamadas microrráfagas secas, un peligro conocido para la aviación.</li>
<li><b>Lluvia pronto:</b> si la virga va bajando con el tiempo, la lluvia puede empezar a llegar al suelo a medida que se humedece el aire.</li>
<li><b>Riesgo de incendios:</b> en regiones secas, las tormentas con virga pueden producir rayos y rachas de viento con poca lluvia, lo que puede iniciar y propagar incendios forestales.</li>
</ul>
<p>Si ves virga bajo nubes de gran desarrollo, atento a cambios bruscos de viento y sigue los avisos oficiales.</p>
<h2>Cuándo y dónde verla</h2>
<p>La virga se ve en todo el mundo, pero es más frecuente en desiertos, altiplanos e interiores secos, y en tardes calurosas de verano con bases de nubes altas. En climas más frescos suele aparecer en altocumulus y altostratus antes de la llegada de un frente.</p>
<h2>Fenómenos con los que se confunde</h2>
<ul>
<li>Las <b>cortinas de lluvia</b> (praecipitatio) sí llegan al suelo; a menudo se ve cómo oscurecen el paisaje.</li>
<li>Los <b>mammatus</b> son bolsas redondeadas, no estelas.</li>
<li>Las <b>nubes embudo</b> son conos afilados que giran, no cortinas suaves. Ante la duda, busca refugio.</li>
</ul>
<h2>Consejos para fotografiarla</h2>
<p>La virga se ve mejor con luz lateral o a contraluz, sobre todo al atardecer, cuando las estelas brillan en naranja. Un teleobjetivo aísla las estelas contra el cielo. Cloud Identifier te dice de qué nube está cayendo la virga.</p>""",
     faq=[("¿Qué es la virga?", "Lluvia o nieve que cae de una nube pero se evapora antes de llegar al suelo, y se ve como estelas que cuelgan bajo la nube."),
          ("¿La virga significa que va a llover?", "No necesariamente. Indica aire seco bajo la nube. Si las estelas van bajando con el tiempo, la lluvia puede empezar a llegar al suelo."),
          ("¿Es peligrosa la virga?", "Puede serlo. La lluvia que se evapora enfría el aire y puede crear fuertes corrientes descendentes y rachas repentinas, sobre todo bajo nubes convectivas.")],
     related=["altocumulus", "rain-clouds", "mammatus"]),

dict(key="pileus", kind="k2", lang="es", path="/es/nubes-especiales/pileus/",
     title="Nube pileus: el capuchón sobre un cumulus en crecimiento",
     desc="El pileus es un capuchón liso sobre un cumulus o cumulonimbus en crecimiento. Cómo se forma, qué indica sobre tormentas y cómo distinguirlo de las lenticulares.",
     h1="Nube pileus",
     intro="El pileus es un pequeño capuchón liso que se forma justo encima de la cima de un cumulus o cumulonimbus que crece con rapidez. Es señal de una corriente ascendente potente y a menudo dura solo unos minutos.",
     facts=[("Nombre oficial", "Pileus (nube accesoria)"), ("Aparece en", "Cumulus (sobre todo congestus) y cumulonimbus"),
            ("Aspecto", "Capuchón fino y liso sobre la cima de una nube"), ("Duración", "Minutos; la nube que crece suele atravesarlo"),
            ("Tiempo", "Fuerte crecimiento vertical; posibles chubascos o tormentas")],
     body="""<h2>Qué es un pileus</h2>
<p>Pileus (en latín, «gorro de fieltro») es una <b>nube accesoria</b> en la clasificación de la OMM: una nube pequeña que se forma junto a una nube «madre» más grande. Aparece como un capuchón fino y liso encima de la cima de un cumulus o cumulonimbus, o pegado a ella, y a veces se le llama nube bufanda o nube gorro.</p>
<h2>Cómo se forma</h2>
<p>Un pileus se forma cuando una torre de cumulus crece muy deprisa. La nube que asciende empuja también hacia arriba el aire que tiene encima. Si esa capa superior es húmeda y está cerca de la saturación, el ascenso la enfría lo suficiente como para que se condense en una nube fina y lisa, que cubre la cúpula de abajo. Con frecuencia el cumulus sigue subiendo y <b>atraviesa</b> el pileus, que entonces parece un collar o una falda alrededor de la torre. Pueden apilarse varias capas de pileus una sobre otra.</p>
<h2>Cómo reconocerlo</h2>
<ul>
<li>Liso y sedoso, a diferencia de la textura de coliflor del cumulus de abajo</li>
<li>Fino, a menudo blanco o iridiscente con colores pastel</li>
<li>Se sitúa justo encima o sobre la cima de una nube en crecimiento</li>
<li>Cambia rápido: obsérvalo unos minutos y puede que la nube se lo trague</li>
</ul>
<h2>Qué significa un pileus</h2>
<p>Un pileus indica que un cumulus está creciendo con <b>fuerza</b> y que hay aire húmedo encima. Es señal de una atmósfera inestable. La nube de abajo suele ser un cumulus congestus camino de convertirse en cumulonimbus, así que pueden llegar chubascos, truenos y rayos en más o menos la siguiente hora. Si estás al aire libre y las nubes siguen creciendo, piensa dónde te vas a refugiar y ponte a cubierto si oyes truenos.</p>
<h2>Pileus frente a lenticular</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Pileus</th><th>Lenticular</th></tr>
<tr><td>Causa</td><td>Corriente ascendente de un cumulus en crecimiento</td><td>Viento que fluye sobre el relieve (ondas de montaña)</td></tr>
<tr><td>Ubicación</td><td>Sobre una nube convectiva</td><td>Sobre las montañas o a sotavento</td></tr>
<tr><td>Duración</td><td>Minutos</td><td>Puede mantenerse horas</td></tr>
</table></div>
<p>Una nube de capuchón sobre la cima de una montaña es un fenómeno distinto, ligado al relieve y no a un cumulus en crecimiento. También se forman capuchones parecidos sobre columnas de erupciones volcánicas y grandes columnas de humo de incendios (pyrocumulus).</p>
<h2>Cuándo y dónde verlo</h2>
<p>El pileus es más frecuente en días cálidos y húmedos de primavera y verano, cuando los cumulus crecen con rapidez. También es habitual en los trópicos.</p>
<h2>Otros rasgos relacionados</h2>
<p>El <b>velum</b> es un velo amplio y fino en el que penetra un cumulus al crecer, y dura más que un pileus. Los <b>pannus</b> son jirones desflecados bajo la base de una nube. Junto con el pileus, son las nubes accesorias del Atlas Internacional de Nubes.</p>
<h2>Consejos para fotografiarlo</h2>
<p>El pileus es fugaz, así que cuando veas torres de cumulus creciendo deprisa en una tarde de verano, no pierdas de vista las cimas. Un zoom y un timelapse o una ráfaga captan cómo se forma el capuchón y cómo lo atraviesa la nube. La iridiscencia es frecuente, así que dispara aunque el capuchón esté cerca del sol, sin mirarlo directamente. Cloud Identifier puede confirmar la nube de abajo y puedes preguntar por el capuchón en el chat.</p>""",
     faq=[("¿Qué significa una nube pileus?", "Que el cumulus que tiene debajo crece rápidamente en una atmósfera inestable. Pueden seguir chubascos o tormentas."),
          ("¿Cuánto dura una nube pileus?", "Normalmente solo unos minutos, hasta que la nube que crece la atraviesa o se evapora."),
          ("¿Por qué las nubes pileus suelen tener colores?", "Son finas y están formadas por gotitas pequeñas y uniformes que difractan la luz del sol y producen colores pastel iridiscentes.")],
     related=["cumulus", "cumulonimbus", "lenticular"]),

dict(key="asperitas", kind="k2", lang="es", path="/es/nubes-especiales/asperitas/",
     title="Nubes asperitas: la nube ondulada de aspecto tormentoso",
     desc="Las nubes asperitas tienen una base ondulada y dramática, como un mar agitado visto desde abajo. Qué son, cómo entraron en el Atlas de Nubes y qué significan.",
     h1="Nubes asperitas",
     intro="Asperitas es un rasgo nuboso espectacular con una base ondulada y caótica que parece un mar agitado visto desde abajo. Se reconoció oficialmente en el Atlas Internacional de Nubes de la OMM en 2017.",
     facts=[("Nombre oficial", "Asperitas (rasgo suplementario)"), ("Aparece en", "Sobre todo stratocumulus y altocumulus"),
            ("Aspecto", "Ondulaciones caóticas en la base de la nube"), ("Incluida en el atlas", "Edición de 2017 del Atlas Internacional de Nubes"),
            ("Tiempo", "A menudo cerca de tiempo convectivo; por sí sola no suele traer tiempo severo")],
     body="""<h2>Qué es asperitas</h2>
<p>Asperitas (en latín, «aspereza») es un <b>rasgo suplementario</b> que se ve en la base de una capa de nubes, sobre todo stratocumulus y altocumulus. La parte inferior presenta <b>estructuras en forma de ola</b> bien definidas, más caóticas y menos regulares que las ondas paralelas de la variedad undulatus. Vista desde abajo, puede parecer la superficie de un mar picado observada desde debajo del agua.</p>
<h2>Cómo entró en el Atlas de Nubes</h2>
<p>Asperitas es un caso raro de rasgo nuboso propuesto por aficionados. Las fotos compartidas por miembros de la Cloud Appreciation Society de muchos países dieron lugar a una propuesta, publicada primero con el nombre «undulatus asperatus». Tras revisarla, la Organización Meteorológica Mundial la incluyó como rasgo suplementario asperitas en la edición de 2017 del Atlas Internacional de Nubes, la primera nueva clasificación de nubes en décadas.</p>
<h2>Cómo reconocerla</h2>
<ul>
<li>Una <b>base de nube áspera y ondulada</b>, con hundimientos y crestas en distintas direcciones</li>
<li>Mucho contraste y sombras oscuras, por lo que a menudo parece tormentosa</li>
<li>Normalmente una capa continua, no bolsas redondeadas separadas</li>
<li>Se aprecia mejor con luz lateral de un sol bajo</li>
</ul>
<h2>Cómo se forma</h2>
<p>La física de asperitas todavía se está estudiando. Las principales hipótesis hablan de ondas en la base de una capa de nubes, quizá creadas por cizalladura del viento, por ondas de gravedad o por aire más frío que desciende desde la nube, de forma parecida a los mammatus. Se ve a menudo cerca de tiempo convectivo, por ejemplo después de que se hayan disipado tormentas matinales.</p>
<h2>Qué significa</h2>
<p>Asperitas parece amenazante, pero por sí sola no suele traer tiempo severo. Su presencia sugiere una atmósfera turbulenta, posiblemente inestable, a veces cerca de actividad convectiva. Si hay otras señales de tormenta, como nubes de gran desarrollo, truenos, rachas de viento o una nube de plataforma, trátala como una tormenta y sigue los avisos oficiales. Si no, disfruta del espectáculo.</p>
<h2>Fenómenos con los que se confunde</h2>
<div class="table-scroll"><table>
<tr><th>Rasgo</th><th>En qué se diferencia</th></tr>
<tr><td>Mammatus</td><td>Bolsas redondeadas separadas que cuelgan, no olas continuas</td></tr>
<tr><td>Undulatus</td><td>Olas u ondulaciones regulares y paralelas</td></tr>
<tr><td>Kelvin-Helmholtz (fluctus)</td><td>Olas que se enroscan y rompen en el borde de una nube</td></tr>
</table></div>
<h2>Asperitas y seguridad</h2>
<p>Como asperitas aparece a menudo cerca de tormentas que se disipan o se están formando, vigila el resto del cielo. Si la base de las nubes baja, se oyen truenos o el viento racha de repente, ponte a cubierto. Si el aire está en calma y el resto del cielo tranquilo, suele ser solo una capa de nubes espectacular, pero consulta las previsiones oficiales si vas a pasar mucho tiempo al aire libre.</p>
<h2>Dónde y cuándo verla</h2>
<p>Se han fotografiado asperitas en todos los continentes. Es poco común y, como suele verse sobre terreno llano con cielos amplios, las llanuras y el campo abierto son buenos lugares para buscarla, sobre todo en días inestables de verano.</p>
<h2>Consejos para fotografiarla</h2>
<p>Un gran angular apuntando directamente hacia arriba muestra mejor la estructura. Expón para las nubes y prueba a pasar la foto a blanco y negro para resaltar la textura. Si captas algo que crees que es asperitas, Cloud Identifier puede decirte a qué capa de nubes pertenece y puedes hacer preguntas sobre el rasgo en el chat.</p>""",
     faq=[("¿Qué significa una nube asperitas?", "Indica una capa de nubes turbulenta, a menudo cerca de tiempo convectivo. Por sí sola no suele traer tiempo severo, aunque parezca tormentosa."),
          ("¿Cuándo se reconoció asperitas?", "Se incorporó al Atlas Internacional de Nubes de la OMM como rasgo suplementario en 2017, tras una propuesta impulsada por fotos de aficionados a observar nubes."),
          ("¿En qué se diferencia asperitas de los mammatus?", "Los mammatus son bolsas redondeadas separadas que cuelgan de una nube, mientras que asperitas es una base de nube continua, ondulada y caótica.")],
     related=["mammatus", "kelvin-helmholtz", "stratocumulus"]),
]

PAGES += [
dict(key="how-to-identify-clouds", kind="k3", lang="es", path="/es/guias/como-identificar-nubes/",
     title="Cómo identificar nubes: un método sencillo paso a paso",
     desc="Cómo identificar nubes en cuatro pasos: altura, forma, espesor y precipitación. Un método simple para reconocer los 10 tipos de nubes y evitar errores.",
     h1="Cómo identificar nubes",
     intro="Identificar nubes es más fácil de lo que parece cuando sabes qué pistas importan. Con este método paso a paso puedes reconocer cualquiera de los diez tipos principales de nubes en menos de un minuto.",
     facts=[],
     body="""<h2>Las cuatro preguntas</h2>
<p>Cada nombre de nube del Atlas Internacional de Nubes de la OMM describe dos cosas: <b>a qué altura</b> está la nube y <b>qué forma</b> tiene. Si añades lo gruesa que es y si cae algo de ella, puedes identificar casi cualquier nube.</p>
<ol class="checks">
<li><b>¿A qué altura está?</b> Alta (cirro-), media (alto-) o baja.</li>
<li><b>¿Qué forma tiene?</b> Montones (cumulus), capas (stratus) o filamentos (cirrus).</li>
<li><b>¿Qué tan gruesa es?</b> ¿El sol brilla a través de ella, se ve atenuado o queda oculto?</li>
<li><b>¿Cae algo?</b> Nada, llovizna, lluvia continua o chubascos fuertes.</li>
</ol>
<h2>Paso 1: calcula la altura</h2>
<p>La altura es la pista más difícil de estimar a simple vista. Usa estas referencias:</p>
<ul>
<li><b>Nubes altas</b> (aproximadamente 5–13 km en latitudes medias): finas, blancas y formadas por hielo. Se ven fibrosas o sedosas, nunca gris oscuro.</li>
<li><b>Nubes medias</b> (aproximadamente 2–7 km): grises o blancas, y parecen más lejanas que las cimas de los cerros.</li>
<li><b>Nubes bajas</b> (por debajo de unos 2 km): se ven cercanas, pueden tapar las cimas de los cerros o los edificios altos y a menudo se mueven rápido.</li>
</ul>
<p>La <b>prueba del brazo extendido</b> ayuda con las nubes en bancos: estira el brazo y compara una sola nubecilla con tus dedos. Si es más pequeña que el meñique, suele ser cirrocumulus (alta); si mide de uno a tres dedos, altocumulus (media); y si es más grande, stratocumulus (baja).</p>
<h2>Paso 2: observa la forma</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Montones</th><th>Capas</th><th>Filamentos/bancos</th></tr>
<tr><td>Altas</td><td>Cirrocumulus (granitos diminutos)</td><td>Cirrostratus</td><td>Cirrus</td></tr>
<tr><td>Medias</td><td>Altocumulus</td><td>Altostratus</td><td></td></tr>
<tr><td>Bajas</td><td>Stratocumulus</td><td>Stratus, nimbostratus</td><td></td></tr>
<tr><td>Desarrollo vertical</td><td>Cumulus, cumulonimbus</td><td></td><td></td></tr>
</table></div>
<h2>Paso 3: mira el sol</h2>
<ul>
<li>Sol nítido, sombras visibles, quizá un halo: <b>cirrostratus</b>.</li>
<li>Sol borroso, como detrás de un vidrio esmerilado: <b>altostratus</b>.</li>
<li>Sol completamente oculto, cielo gris oscuro: <b>nimbostratus</b> o stratus espeso.</li>
</ul>
<h2>Paso 4: fíjate en la precipitación</h2>
<ul>
<li>Llovizna: <b>stratus</b>.</li>
<li>Lluvia o nieve continua durante horas: <b>nimbostratus</b>.</li>
<li>Chubascos fuertes y breves, granizo, truenos: <b>cumulonimbus</b>.</li>
<li>Estelas que desaparecen antes de llegar al suelo: <b>virga</b> de una nube media o alta.</li>
</ul>
<h2>Errores frecuentes</h2>
<ul>
<li><b>Llamar cumulus a cualquier nube algodonosa.</b> Si los montones están unidos en una capa, probablemente sea stratocumulus o altocumulus.</li>
<li><b>Confundir estelas de avión con cirrus.</b> Las estelas son rectas y siguen las rutas de vuelo.</li>
<li><b>Ignorar los cambios.</b> Las nubes evolucionan. Vuelve a mirar a los 15 minutos: un cumulus puede haber crecido hasta convertirse en un congestus imponente.</li>
<li><b>Usar una sola pista.</b> Combina altura, forma y espesor para obtener una respuesta fiable.</li>
</ul>
<h2>Aprende un nivel a la vez</h2>
<p>Una buena forma de practicar es empezar por las tres nubes altas, que son las más fáciles de reconocer porque son finas, blancas y de hielo. Después añade las nubes medias y, por último, las bajas. En pocas semanas de mirar el cielo con regularidad, la mayoría de los cielos se vuelven fáciles de leer.</p>
<h2>Usa las herramientas</h2>
<p>Prueba el buscador de tipos de nubes, un cuestionario rápido de cinco preguntas, o toma una foto con Cloud Identifier: la app indica el tipo de nube y te explica el tiempo que sugiere, su altitud y sus características, y puedes hacer más preguntas en el chat. Practicar con ambos es la forma más rápida de entrenar el ojo.</p>""",
     faq=[("¿Cuál es la forma más fácil de identificar nubes?", "Hazte cuatro preguntas: a qué altura está, qué forma tiene (montones, capas o filamentos), si se ve el sol a través de ella y si cae algo de ella."),
          ("¿Cómo sé a qué altura está una nube?", "Fíjate en la textura y el tamaño. Las nubes altas son finas, blancas y fibrosas. En las nubes en bancos, compara un elemento con tus dedos con el brazo extendido: cuanto más pequeño, normalmente más alto."),
          ("¿Puede una app identificar nubes a partir de una foto?", "Sí. Cloud Identifier indica el tipo de nube a partir de una foto y explica su tiempo asociado, su altitud y sus características. Combínalo con tu propia observación para obtener el mejor resultado.")],
     related=["cloud-types-chart", "cumulus", "cloud-altitude-levels"]),

dict(key="cloud-types-chart", kind="k3", lang="es", path="/es/guias/tabla-tipos-de-nubes/",
     title="Tabla de tipos de nubes: las 10 nubes por altura, forma y tiempo",
     desc="Tabla de los 10 tipos de nubes: altitud, abreviatura, aspecto, precipitación y el tiempo que sugiere cada una, además de las raíces latinas de sus nombres.",
     h1="Tabla de tipos de nubes",
     intro="Esta tabla compara los diez tipos principales de nubes: a qué altura se forman, qué aspecto tienen y qué tiempo suelen traer. Úsala como referencia rápida cuando mires al cielo.",
     facts=[],
     body="""<h2>Los diez géneros de nubes</h2>
<p>El Atlas Internacional de Nubes de la Organización Meteorológica Mundial agrupa las nubes en diez géneros. Las altitudes de abajo son típicas de latitudes medias; en los trópicos las nubes se forman más alto y cerca de los polos, más bajo.</p>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Abrev.</th><th>Nivel</th><th>Base típica</th><th>Aspecto</th><th>Precipitación</th></tr>
<tr><td>Cirrus</td><td>Ci</td><td>Alto</td><td>5–13 km</td><td>Filamentos blancos fibrosos, ganchos</td><td>Ninguna en el suelo</td></tr>
<tr><td>Cirrocumulus</td><td>Cc</td><td>Alto</td><td>5–12 km</td><td>Granitos u ondulaciones blancas diminutas</td><td>Ninguna</td></tr>
<tr><td>Cirrostratus</td><td>Cs</td><td>Alto</td><td>5–12 km</td><td>Velo lechoso fino, halo</td><td>Ninguna</td></tr>
<tr><td>Altocumulus</td><td>Ac</td><td>Medio</td><td>2–7 km</td><td>Bancos redondeados blanco-grisáceos, rollos</td><td>Rara; virga</td></tr>
<tr><td>Altostratus</td><td>As</td><td>Medio</td><td>2–7 km</td><td>Capa gris, sol acuoso</td><td>Lluvia o nieve débil</td></tr>
<tr><td>Nimbostratus</td><td>Ns</td><td>Medio/bajo</td><td>Normalmente por debajo de 2 km</td><td>Capa gruesa gris oscura</td><td>Lluvia o nieve continua</td></tr>
<tr><td>Stratocumulus</td><td>Sc</td><td>Bajo</td><td>0,5–2 km</td><td>Masas o rollos gris-blancos en una capa</td><td>Llovizna o lluvia débil ocasional</td></tr>
<tr><td>Stratus</td><td>St</td><td>Bajo</td><td>Superficie–0,5 km</td><td>Capa gris uniforme, tapa las cimas</td><td>Llovizna</td></tr>
<tr><td>Cumulus</td><td>Cu</td><td>Base baja, crece hacia arriba</td><td>0,5–2 km</td><td>Montones algodonosos de base plana</td><td>De nada a chubascos</td></tr>
<tr><td>Cumulonimbus</td><td>Cb</td><td>Base baja, muy alta</td><td>0,5–2 km</td><td>Torre enorme, cima en yunque</td><td>Chubascos fuertes, granizo, truenos</td></tr>
</table></div>
<h2>Qué sugiere cada nube</h2>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Pista sobre el tiempo</th></tr>
<tr><td>Cirrus dispersos</td><td>Buen tiempo por ahora; observa si se espesan</td></tr>
<tr><td>Cirrostratus con halo</td><td>Posible frente cálido en aproximadamente un día</td></tr>
<tr><td>Altostratus</td><td>Lluvia o nieve, a menudo en pocas horas</td></tr>
<tr><td>Nimbostratus</td><td>Precipitación continua durante horas</td></tr>
<tr><td>Altocumulus castellanus (por la mañana)</td><td>Posibles tormentas más tarde</td></tr>
<tr><td>Cumulus pequeños</td><td>Buen tiempo</td></tr>
<tr><td>Cumulus en torre</td><td>Posibles chubascos</td></tr>
<tr><td>Cumulonimbus</td><td>Tormenta: busca refugio</td></tr>
<tr><td>Stratus, stratocumulus</td><td>Gris, casi siempre seco o con llovizna</td></tr>
</table></div>
<p>Son patrones generales, no pronósticos. La geografía local y la estación del año influyen, y tu servicio meteorológico nacional tiene la visión completa.</p>
<h2>El latín detrás de los nombres</h2>
<ul>
<li><b>Cirrus</b>: rizo o mechón de pelo (nube alta, fibrosa, de hielo)</li>
<li><b>Cumulus</b>: montón o cúmulo</li>
<li><b>Stratus</b>: capa o extendido</li>
<li><b>Nimbus</b>: nube de lluvia</li>
<li><b>Alto</b>: de <i>altum</i>, alto; se usa para el nivel medio</li>
</ul>
<p>Al combinarlos, los nombres describen la nube: nimbostratus es una capa de lluvia, stratocumulus una capa de montones y cirrostratus una capa alta.</p>
<h2>Más allá de los diez tipos</h2>
<p>Cada género puede precisarse con <b>especies</b> (forma, como lenticularis o castellanus), <b>variedades</b> (disposición y transparencia, como undulatus o translucidus) y <b>particularidades suplementarias</b> y <b>nubes accesorias</b> (como mamma, virga, arcus y pileus). Las nubes especiales, como mammatus, las nubes lenticulares y las nubes de plataforma, se describen de esta forma.</p>
<h2>Nubes que se transforman en otras</h2>
<p>Las nubes a menudo se convierten en otros tipos, y la clasificación tiene una forma de indicarlo: un sufijo de "nube madre". Por ejemplo, el stratocumulus que se forma al extenderse unos cumulus se llama stratocumulus cumulogenitus, y el cirrus que nace del yunque de un cumulonimbus es cirrus cumulonimbogenitus.</p>
<h2>Usa la tabla al aire libre</h2>
<p>Empieza por el nivel, luego la forma y después mira el sol. Si dos filas parecen encajar, compara las fotos de cada guía de nubes. O toma una foto con Cloud Identifier, que responde con el tipo de nube, el tiempo que sugiere, su altitud y una descripción.</p>""",
     faq=[("¿Cuántos tipos de nubes hay?", "Hay diez tipos principales (géneros) en la clasificación de la OMM, que se dividen a su vez en especies, variedades y particularidades, lo que da muchas combinaciones con nombre propio."),
          ("¿Qué nubes traen lluvia?", "Sobre todo el nimbostratus (lluvia o nieve continua) y el cumulonimbus (chubascos fuertes y tormentas). Altostratus, stratocumulus, stratus y cumulus congestus pueden dar precipitación más débil."),
          ("¿Cuáles son las nubes más altas?", "Cirrus, cirrocumulus y cirrostratus son las nubes altas. Las cimas de los cumulonimbus pueden llegar todavía más arriba, y las nubes noctilucentes se forman muy por encima de todas, a unos 80 km.")],
     related=["how-to-identify-clouds", "cloud-altitude-levels", "cirrus"]),

dict(key="clouds-and-weather-forecast", kind="k3", lang="es", path="/es/guias/nubes-y-pronostico-del-tiempo/",
     title="Predecir el tiempo con las nubes: qué te dicen las nubes",
     desc="Cómo leer el tiempo en las nubes: la secuencia de un frente cálido, señales de tormenta, nubes de buen tiempo, refranes y los límites de leer el cielo.",
     h1="Predecir el tiempo con las nubes",
     intro="Mucho antes de los satélites meteorológicos, la gente leía el cielo para adivinar qué traerían las próximas horas. Las nubes siguen dando pistas útiles hoy, siempre que las tomes como indicios y no como un pronóstico.",
     facts=[],
     body="""<h2>Observa la tendencia, no una sola nube</h2>
<p>Una sola nube dice poco. Lo útil es <b>cómo cambia el cielo</b> en una hora o en varias: ¿la nubosidad se espesa y baja, o se adelgaza y sube? ¿Los cumulus crecen en altura o se quedan planos? Mira el cielo por la mañana, al mediodía y por la tarde, y compara.</p>
<h2>La secuencia de un frente cálido</h2>
<p>En latitudes medias, muchos episodios de lluvia llegan con un frente cálido, y la secuencia de nubes que lo precede es una de las señales más fiables del cielo:</p>
<ol>
<li>Los <b>cirrus</b> se extienden por un cielo azul, a menudo de 12 a 24 horas antes.</li>
<li>Se espesan hasta formar <b>cirrostratus</b>, un velo lechoso, a menudo con un halo alrededor del sol o la luna.</li>
<li>El velo se convierte en <b>altostratus</b> gris; el sol parece estar detrás de un vidrio esmerilado.</li>
<li>Llega el <b>nimbostratus</b>, bajo y oscuro, con lluvia o nieve continua que puede durar horas.</li>
</ol>
<p>Durante esta secuencia, el viento suele rolar en sentido antihorario en el hemisferio norte y la presión baja. No todos los halos traen lluvia; a veces la nubosidad vuelve a adelgazarse.</p>
<h2>Señales de chubascos y tormentas</h2>
<ul>
<li><b>Altocumulus castellanus o floccus</b> en una mañana cálida y húmeda: el aire en altura es inestable y pueden formarse tormentas por la tarde.</li>
<li><b>Cumulus que crecen más en altura que en anchura</b> antes del mediodía, con cimas duras en forma de coliflor: posibles chubascos.</li>
<li><b>Cimas que se vuelven fibrosas o se abren en yunque</b>: la nube ya es un cumulonimbus. Pueden seguir truenos, rayos, lluvia intensa o granizo.</li>
<li><b>Una nube de plataforma</b> que se acerca: rachas fuertes y lluvia intensa en cuestión de minutos. Ponte a cubierto.</li>
</ul>
<h2>Señales de tiempo estable</h2>
<ul>
<li><b>Cumulus humilis</b> pequeños y planos que aparecen a media mañana y se deshacen al atardecer.</li>
<li><b>Niebla</b> o stratus matinales en los valles que se disipan hacia el mediodía, típicos de las altas presiones.</li>
<li><b>Estelas de avión</b> que desaparecen enseguida, una pista de que el aire en altura está seco.</li>
</ul>
<h2>Refranes populares: ¿verdad o mito?</h2>
<div class="table-scroll"><table>
<tr><th>Refrán</th><th>Veredicto</th></tr>
<tr><td>Cielo rojo al atardecer, buen tiempo al amanecer; cielo rojo al amanecer, mal tiempo al atardecer</td><td>En parte cierto en latitudes medias, donde el tiempo suele avanzar de oeste a este: un horizonte occidental despejado al atardecer deja pasar la luz roja; un cielo rojo al este por la mañana puede indicar nubes que llegan desde el oeste.</td></tr>
<tr><td>Cielo aborregado, a los tres días mojado</td><td>A menudo cierto: los cirrocumulus y altocumulus pueden preceder a un frente.</td></tr>
<tr><td>Cerco en la luna, lluvia segura</td><td>A veces cierto: un halo indica cirrostratus, que suele llegar antes de un frente cálido.</td></tr>
<tr><td>Cuanto más altas las nubes, mejor el tiempo</td><td>Más o menos cierto: las bases altas indican aire más seco cerca del suelo.</td></tr>
</table></div>
<h2>Los límites de leer el cielo</h2>
<p>Las nubes muestran el tiempo que tienes a la vista, unas pocas decenas de kilómetros como mucho. No pueden decirte nada de un sistema tormentoso más allá del horizonte, cuánta lluvia caerá ni cuándo exactamente. Las montañas, las costas y los lagos crean nubes locales que no siguen las reglas clásicas. Y en los trópicos, muchas de las secuencias de latitudes medias no se cumplen. Para cualquier cosa importante, desde una excursión hasta un episodio de tiempo severo, consulta tu servicio meteorológico nacional y sigue los avisos oficiales.</p>
<h2>Practica</h2>
<p>Lleva un pequeño diario del cielo: anota las nubes de la mañana y lo que pasó después. Cloud Identifier puede ayudarte: toma una foto, consulta el tipo de nube y el tiempo que sugiere, guárdala en tu historial y, con el tiempo, aprenderás a leer el cielo de tu zona.</p>""",
     faq=[("¿Se puede predecir el tiempo mirando las nubes?", "Puedes obtener pistas útiles para las próximas horas, como la llegada de un frente o la formación de tormentas, pero las nubes no sustituyen a un pronóstico oficial."),
          ("¿Qué nubes indican que va a llover?", "Un cirrostratus que se espesa seguido de altostratus suele anunciar lluvia en pocas horas. Los cumulus que crecen rápido en torres altas pueden traer chubascos y tormentas."),
          ("¿Es cierto lo del cielo rojo al atardecer?", "En parte, en latitudes medias, donde el tiempo suele avanzar de oeste a este. Funciona mejor como pista que como regla.")],
     related=["cirrostratus", "rain-clouds", "storm-clouds"]),

dict(key="rain-clouds", kind="k3", lang="es", path="/es/guias/nubes-de-lluvia/",
     title="Nubes de lluvia: qué nubes traen lluvia y cómo reconocerlas",
     desc="¿Qué nubes traen lluvia? Nimbostratus para la lluvia continua, cumulonimbus para los aguaceros, además de llovizna y virga. Aprende cuándo va a llover.",
     h1="Nubes de lluvia",
     intro="No todas las nubes grises traen lluvia, y algunas blancas sí. Esta guía explica qué nubes producen lluvia, qué tipo de lluvia esperar de cada una y cómo saber cuándo está a punto de empezar.",
     facts=[],
     body="""<h2>Por qué solo llueve de algunas nubes</h2>
<p>Las gotitas de nube son diminutas, de aproximadamente una centésima de milímetro, y flotan en el aire. Para caer como lluvia tienen que aumentar su volumen alrededor de un millón de veces. Eso ocurre de dos formas principales: gotitas que chocan y se unen dentro de nubes gruesas y húmedas, o cristales de hielo que crecen a costa de gotitas subenfriadas y caen, derritiéndose en lluvia por el camino. Ambos procesos necesitan una <b>nube gruesa</b>, mucha humedad y tiempo suficiente. Por eso las nubes finas, como los cirrus o los cumulus pequeños, no dan lluvia, y las nubes profundas sí.</p>
<h2>Las principales nubes de lluvia</h2>
<div class="table-scroll"><table>
<tr><th>Nube</th><th>Tipo de lluvia</th><th>Duración</th></tr>
<tr><td>Nimbostratus</td><td>Lluvia o nieve continua y moderada</td><td>Horas</td></tr>
<tr><td>Cumulonimbus</td><td>Chubascos fuertes, granizo, truenos</td><td>De minutos a una hora aproximadamente en un mismo lugar</td></tr>
<tr><td>Cumulus congestus</td><td>Chubascos</td><td>Breve</td></tr>
<tr><td>Altostratus</td><td>Lluvia o nieve débil, a menudo virga</td><td>Variable</td></tr>
<tr><td>Stratocumulus</td><td>Lluvia débil o llovizna ocasional</td><td>Ratos cortos</td></tr>
<tr><td>Stratus</td><td>Llovizna</td><td>Puede durar mucho</td></tr>
</table></div>
<h2>Lluvia continua frente a chubascos</h2>
<p>La <b>lluvia continua</b> procede de nubes en capa, sobre todo nimbostratus, que se forman donde el aire asciende lentamente sobre una zona amplia, como en un frente cálido. El cielo está uniformemente gris y la lluvia empieza poco a poco y dura.</p>
<p>Los <b>chubascos</b> proceden de nubes convectivas, cumulus congestus y cumulonimbus, formadas por fuertes corrientes ascendentes locales. Empiezan de golpe, suelen ser intensos y terminan rápido, con claros soleados entre uno y otro. Un día de "sol y chubascos" suele llegar tras un frente frío.</p>
<h2>Señales de que va a empezar a llover</h2>
<ol class="checks">
<li><b>La base de la nube baja y se oscurece</b>, y el sol desaparece por completo.</li>
<li><b>Se ven cortinas de lluvia</b> a lo lejos, avanzando hacia ti.</li>
<li><b>Cambia el viento</b>: una racha fresca repentina suele llegar justo antes de un chubasco.</li>
<li><b>La virga desciende</b> hasta que las estelas llegan al suelo.</li>
<li><b>Aparecen jirones</b> (stratus fractus) bajo la nube principal.</li>
</ol>
<h2>Por qué las nubes de lluvia son oscuras</h2>
<p>Las nubes gruesas, llenas de gotas grandes, dispersan y absorben gran parte de la luz solar antes de que pueda atravesarlas, por eso su base se ve gris oscura desde abajo. La misma nube vista desde arriba, o de lado a pleno sol, es de un blanco brillante. Una base oscura es una buena pista de una nube profunda y cargada de agua.</p>
<h2>Llovizna, lluvia y virga</h2>
<ul>
<li><b>Llovizna</b>: gotas muy finas, de menos de unos 0,5 mm, normalmente de stratus.</li>
<li><b>Lluvia</b>: gotas más grandes, de nimbostratus o de nubes convectivas.</li>
<li><b>Virga</b>: precipitación que se evapora antes de llegar al suelo.</li>
</ul>
<h2>Seguridad ante lluvias intensas</h2>
<p>Los chubascos intensos y las tormentas que se desplazan despacio pueden provocar inundaciones repentinas en cuestión de minutos. Nunca camines ni conduzcas por zonas inundadas, y sigue los avisos oficiales de tu servicio meteorológico nacional.</p>
<h2>Revisa tu cielo</h2>
<p>Si te preguntas si las nubes que tienes encima traerán lluvia, toma una foto con Cloud Identifier. Te indica el tipo de nube y el tiempo que suele traer, y puedes preguntar en el chat si normalmente produce lluvia o chubascos.</p>""",
     faq=[("¿Qué nubes traen lluvia?", "Principalmente el nimbostratus (lluvia continua) y el cumulonimbus (chubascos fuertes y tormentas). Cumulus congestus, altostratus, stratocumulus y stratus pueden dar lluvia más débil o llovizna."),
          ("¿Por qué las nubes de lluvia son grises?", "Son gruesas y están llenas de gotas grandes, que dispersan y absorben la luz solar, por eso su base se ve oscura desde abajo."),
          ("¿Cómo sé si una nube va a dar lluvia?", "Busca una base oscura, baja y cada vez más espesa, cortinas de lluvia a lo lejos, rachas frescas repentinas y virga que baja cada vez más.")],
     related=["nimbostratus", "cumulonimbus", "virga"]),
]

PAGES += [
dict(key="storm-clouds", kind="k3", lang="es", path="/es/guias/nubes-de-tormenta/",
     title="Nubes de tormenta: cómo saber si se acerca una tormenta",
     desc="Cómo reconocer nubes de tormenta: cúmulos en torre, yunques, nubes de plataforma, nubes de pared y cielos verdosos. Qué significa cada señal y cómo protegerte.",
     h1="Nubes de tormenta",
     intro="Las tormentas eléctricas nacen de cúmulos corrientes, a menudo en menos de una hora. Conocer las señales de una tormenta en formación te da tiempo para ponerte a salvo.",
     facts=[],
     body="""<h2>Cómo se forma una tormenta</h2>
<p>Una tormenta necesita tres ingredientes: <b>humedad</b>, una <b>atmósfera inestable</b> (aire cálido y húmedo cerca del suelo con aire más frío encima) y algo que <b>eleve</b> el aire, como el calentamiento diurno, un frente frío, la brisa marina o las montañas. Una tormenta típica pasa por tres fases:</p>
<ol>
<li><b>Fase de cúmulo</b>: el cúmulo crece hasta convertirse en un cumulus congestus alto, con cimas nítidas en forma de coliflor.</li>
<li><b>Fase de madurez</b>: la cima se congela y se extiende en forma de yunque; la nube ya es un cumulonimbus. Hay lluvia intensa, rayos, rachas de viento y a veces granizo.</li>
<li><b>Fase de disipación</b>: dominan las corrientes descendentes, la lluvia se debilita y el yunque se aleja, a veces con mammatus debajo.</li>
</ol>
<h2>Señales de aviso en el cielo</h2>
<div class="table-scroll"><table>
<tr><th>Lo que ves</th><th>Lo que significa</th></tr>
<tr><td>Altocumulus castellanus por la mañana</td><td>Aire inestable en altura; posibles tormentas más tarde</td></tr>
<tr><td>Cúmulos que crecen muy rápido, con capuchones pileus</td><td>Corrientes ascendentes fuertes; puede formarse pronto una tormenta</td></tr>
<tr><td>Yunque que se extiende sobre ti</td><td>Hay un cumulonimbus cerca, quizá en la dirección de donde sopla el viento</td></tr>
<tr><td>Nube de plataforma en el horizonte</td><td>Frente de racha: viento fuerte y lluvia intensa en minutos</td></tr>
<tr><td>Nube de pared baja y en rotación</td><td>Posible supercélula; riesgo de tornado en algunas regiones</td></tr>
<tr><td>Tono oscuro y verdoso bajo la tormenta</td><td>Frecuente en tormentas muy desarrolladas, a veces con granizo</td></tr>
<tr><td>Mammatus bajo un yunque</td><td>Hay o hubo una tormenta fuerte cerca</td></tr>
</table></div>
<h2>Truenos y rayos</h2>
<p>Si oyes truenos, estás lo bastante cerca como para que te alcance un rayo, que puede caer a bastante más de 10 km de la tormenta. Cuenta los segundos entre el relámpago y el trueno: divide entre 3 para obtener kilómetros o entre 5 para millas. Si el intervalo es corto y cada vez menor, la tormenta está cerca y se acerca.</p>
<h2>Qué hacer</h2>
<ol class="checks">
<li><b>Entra</b> en un edificio sólido o en un vehículo de techo rígido con las ventanillas cerradas.</li>
<li><b>Evita</b> campos abiertos, cimas, el agua, árboles aislados, vallas metálicas y refugios pequeños.</li>
<li><b>Quédate dentro</b> hasta un rato después del último trueno; muchos servicios meteorológicos recomiendan unos 30 minutos.</li>
<li><b>Nunca conduzcas</b> por calles o carreteras inundadas.</li>
<li><b>Sigue los avisos oficiales</b> de tu servicio meteorológico nacional, que usa radar y observaciones que ninguna foto puede sustituir.</li>
</ol>
<h2>Dónde y cuándo se forman las tormentas</h2>
<p>Las tormentas son más frecuentes en las estaciones cálidas y húmedas, y por la tarde y al anochecer sobre tierra firme, cuando el calentamiento del día llega a su máximo. Sobre el mar suelen alcanzar su máximo de noche. Las montañas y las costas pueden disparar tormentas en los mismos lugares día tras día.</p>
<h2>Tormentas severas</h2>
<p>Algunas tormentas se vuelven severas, con granizo grande, vientos dañinos, inundaciones repentinas o tornados. Las supercélulas, tormentas duraderas con una corriente ascendente en rotación, son las más peligrosas. Los avisos de fenómenos adversos los emiten los servicios oficiales; esta guía sirve para reconocer nubes, no para decidir cuándo es seguro salir.</p>
<h2>Observar tormentas con seguridad</h2>
<p>Las mejores vistas de una tormenta se tienen a distancia, a 30 km o más, desde donde ves toda la torre y el yunque. Fotografía desde un refugio, ten una vía de salida y márchate antes de que llegue la tormenta. Ya a salvo, Cloud Identifier puede ayudarte a entender lo que fotografiaste, desde una nube de plataforma hasta mammatus, y responder tus preguntas en el chat.</p>""",
     faq=[("¿Cómo sé si se acerca una tormenta?", "Fíjate en cúmulos que crecen rápido hasta formar torres altas, un yunque que se extiende sobre ti, el cielo que se oscurece, una nube de plataforma, rachas repentinas de aire fresco y truenos. Consulta los avisos oficiales."),
          ("¿Qué nubes son las de tormenta?", "El cumulonimbus. Las tormentas nacen de cumulus congestus y van acompañadas de rasgos como yunques, nubes de plataforma, nubes de pared y mammatus."),
          ("¿A qué distancia está una tormenta?", "Cuenta los segundos entre el relámpago y el trueno y divide entre 3 para obtener kilómetros (o entre 5 para millas). Si oyes truenos, busca refugio.")],
     related=["cumulonimbus", "shelf-cloud", "mammatus"]),

dict(key="cloud-altitude-levels", kind="k3", lang="es", path="/es/guias/altura-de-las-nubes/",
     title="Altura de las nubes: nubes altas, medias y bajas",
     desc="¿A qué altura están las nubes? Los tres niveles de nubes con sus alturas en regiones polares, templadas y tropicales, y formas sencillas de calcularla tú mismo.",
     h1="Altura y niveles de las nubes",
     intro="Los meteorólogos dividen las nubes en tres niveles según la altura de su base: altas, medias y bajas. Algunas, como el cumulonimbus, atraviesan los tres.",
     facts=[],
     body="""<h2>Los tres niveles (pisos)</h2>
<p>El Atlas Internacional de Nubes de la OMM divide la baja atmósfera en tres niveles que se solapan, a veces llamados pisos (en francés, étages). Su altura depende de la latitud, porque la troposfera es más profunda sobre los trópicos cálidos y menos sobre los polos fríos.</p>
<div class="table-scroll"><table>
<tr><th>Nivel</th><th>Regiones polares</th><th>Regiones templadas</th><th>Regiones tropicales</th></tr>
<tr><td>Alto</td><td>3–8 km</td><td>5–13 km</td><td>6–18 km</td></tr>
<tr><td>Medio</td><td>2–4 km</td><td>2–7 km</td><td>2–8 km</td></tr>
<tr><td>Bajo</td><td>Superficie–2 km</td><td>Superficie–2 km</td><td>Superficie–2 km</td></tr>
</table></div>
<p>Los rangos se solapan y las nubes reales no siempre los respetan. Tómalos como valores típicos, no como límites estrictos.</p>
<h2>Qué nubes hay en cada nivel</h2>
<ul>
<li><b>Nubes altas:</b> cirrus, cirrocumulus, cirrostratus. Son de hielo, finas y blancas.</li>
<li><b>Nubes medias:</b> altocumulus, altostratus y nimbostratus (cuya base suele descender hasta el nivel bajo).</li>
<li><b>Nubes bajas:</b> stratocumulus, stratus.</li>
<li><b>Nubes de desarrollo vertical:</b> cumulus y cumulonimbus tienen la base baja, pero pueden crecer a través de los niveles medio y alto. La cima de un cumulonimbus puede llegar a 12–18 km.</li>
</ul>
<h2>Por encima del tiempo</h2>
<p>Algunos tipos de nubes se forman muy por encima de la troposfera. Las <b>nubes nacaradas (estratosféricas polares)</b> se forman a unos 15–30 km de altura en los inviernos polares y brillan con colores de madreperla. Las <b>nubes noctilucentes</b> se forman a unos 80 km, en la mesosfera, y resplandecen en las noches de verano.</p>
<h2>Cómo estimar la altura de una nube</h2>
<ol class="checks">
<li><b>Textura:</b> las nubes fibrosas, sedosas o de aspecto helado son altas; las de bordes nítidos y abultados son más bajas.</li>
<li><b>Prueba del brazo extendido:</b> en nubes a parches, compara un elemento con tus dedos. Si es más pequeño que el meñique, suele ser alta; de uno a tres dedos, media; más grande, baja.</li>
<li><b>Referencias:</b> las nubes que tapan cimas de colinas, torres o edificios altos son bajas.</li>
<li><b>Velocidad:</b> las nubes bajas parecen moverse más rápido que las altas, aunque el viento sea parecido.</li>
<li><b>Luz del atardecer:</b> las nubes altas siguen iluminadas más tiempo tras la puesta de sol que las bajas.</li>
<li><b>Cálculo:</b> para los cúmulos, la calculadora de base de nubes estima la base a partir de la temperatura y el punto de rocío, a razón de unos 125 m por cada °C de diferencia.</li>
</ol>
<h2>La altura cambia con la estación</h2>
<p>La altura de las nubes también varía a lo largo del año. En días calurosos de verano, la base de los cúmulos suele estar más alta que en primavera, porque el aire cerca del suelo es más seco en relación con su temperatura. En invierno, toda la troposfera es menos profunda y las nubes altas se forman más abajo.</p>
<h2>Por qué importa la altura</h2>
<p>La altura te dice de qué está hecha una nube y cómo se formó. Las nubes altas son de hielo y normalmente no dan lluvia en el suelo; las nubes bajas y espesas son de agua y a menudo sí. En aviación, la altura de la capa nubosa significativa más baja, llamada techo de nubes, es un dato de seguridad clave que se mide en los aeropuertos con instrumentos llamados ceilómetros.</p>
<h2>La altura en la app</h2>
<p>Cuando haces una foto del cielo con Cloud Identifier, la respuesta incluye la altitud típica del tipo de nube que identifica, junto con el tiempo que sugiere y una descripción. Es el rango típico de ese tipo, no una medición de la nube de tu foto.</p>""",
     faq=[("¿A qué altura están las nubes?", "En regiones templadas, las nubes bajas tienen la base por debajo de unos 2 km, las medias entre unos 2 y 7 km y las altas entre unos 5 y 13 km. Un cumulonimbus puede ir desde cerca del suelo hasta 12 km o más."),
          ("¿Cuáles son las nubes más altas?", "Entre las nubes comunes, cirrus, cirrocumulus y cirrostratus, además de las cimas de los cumulonimbus. Por encima están las nubes nacaradas en la estratosfera y las noctilucentes, a unos 80 km."),
          ("¿Cómo puedo calcular la altura de una nube?", "Fíjate en la textura, el tamaño con el brazo extendido, las referencias del paisaje y la luz. Para los cúmulos, multiplica la temperatura menos el punto de rocío por unos 125 m por °C.")],
     related=["cloud-types-chart", "how-to-identify-clouds", "noctilucent"]),

dict(key="cloud-photography-tips", kind="k3", lang="es", path="/es/guias/consejos-fotografiar-nubes/",
     title="Cómo fotografiar nubes: consejos para fotos del cielo",
     desc="Consejos para fotografiar nubes con móvil o cámara: mejor luz, exposición, polarizador, composición, timelapse y seguridad, y fotos fáciles de identificar.",
     h1="Consejos para fotografiar nubes",
     intro="Las nubes son gratis, cambian sin parar y se ven desde cualquier lugar. Estos consejos te ayudan a hacer mejores fotos del cielo con el móvil o la cámara, y fotos más fáciles de identificar después.",
     facts=[],
     body="""<h2>La luz lo es todo</h2>
<ul>
<li>La <b>hora dorada</b>, la hora después del amanecer y antes del atardecer, da color cálido y luz lateral que resalta la forma y la textura de las nubes.</li>
<li>La <b>hora azul y el crepúsculo</b> son ideales para nubes altas que brillan tras la puesta de sol y para las nubes noctilucentes en verano.</li>
<li>El <b>mediodía</b> es más duro, pero va bien para cúmulos blancos y nítidos sobre un azul intenso.</li>
<li>La <b>luz lateral</b> revela el relieve; el <b>contraluz</b> crea bordes plateados y rayos de sol entre los huecos.</li>
</ul>
<h2>Exposición</h2>
<p>Los cielos brillantes engañan a las cámaras. Toca las nubes en la pantalla del móvil para fijar el enfoque y la exposición, y luego baja un poco la exposición para conservar el detalle en las zonas claras. Con una cámara, usa la compensación de exposición o revisa el histograma. En los atardeceres, expón para el cielo y deja el paisaje en silueta. Dispara en RAW si tu dispositivo lo permite, para recuperar las luces después.</p>
<h2>Polarizadores y filtros</h2>
<p>Un <b>filtro polarizador circular</b> oscurece el azul del cielo y hace que las nubes blancas destaquen, con el máximo efecto a unos 90° del sol. Úsalo con cuidado con objetivos gran angular, porque puede dejar el cielo desigual. Algunos polarizadores de pinza para móvil funcionan bien.</p>
<h2>Composición</h2>
<ol class="checks">
<li><b>Incluye el horizonte o una referencia</b> para dar escala: un árbol, un edificio o una montaña muestran lo grande y alta que es la nube.</li>
<li><b>Baja el horizonte</b> para que el cielo ocupe la mayor parte del encuadre.</li>
<li><b>Busca líneas guía</b>: calles de nubes, estelas de condensación y filas de altocumulus guían la mirada.</li>
<li><b>Usa el gran angular</b> para cielos amplios y la estructura de las tormentas; el <b>zoom</b>, para detalles como pileus u ondas de Kelvin-Helmholtz.</li>
<li><b>Apunta hacia arriba</b> para patrones como asperitas o cielos aborregados.</li>
</ol>
<h2>Timelapse</h2>
<p>Las nubes muestran su comportamiento con el tiempo: cúmulos que crecen, nubes lenticulares que se quedan quietas, niebla que fluye sobre las colinas. La mayoría de los móviles tienen modo timelapse. Usa un trípode o apoya el móvil en algo estable y graba al menos 10 a 20 minutos.</p>
<h2>Fotos fáciles de identificar</h2>
<p>Si quieres identificar la nube más tarde, algunos hábitos ayudan mucho:</p>
<ul>
<li>Captura una <b>gran parte del cielo</b>, no solo un recorte pequeño.</li>
<li>Incluye algo de <b>horizonte</b> para poder juzgar el tamaño y la altura.</li>
<li>Evita que el <b>sol aparezca directamente en el encuadre</b>, porque provoca destellos y oscurece las nubes.</li>
<li>Haz una <b>segunda foto unos minutos después</b> para mostrar cómo cambia la nube.</li>
<li>Anota la <b>hora y el tiempo</b>: lluvia, viento, truenos.</li>
</ul>
<p>Luego haz o sube la foto en Cloud Identifier para ver el tipo de nube, el tiempo que sugiere, su altitud y una descripción, y guárdala en tu galería personal para crear tu propia colección de nubes.</p>
<h2>Seguridad</h2>
<p>Nunca mires directamente al sol, sobre todo a través de un zoom o un visor. No persigas tormentas sin formación; fotografía desde un refugio o a distancia y con una vía de escape. Los rayos pueden caer mucho antes de que llegue la lluvia. Si oyes truenos, ponte a cubierto.</p>""",
     faq=[("¿Cuál es el mejor momento para fotografiar nubes?", "La hora después del amanecer y la anterior al atardecer, cuando el sol bajo ilumina las nubes de lado y les da color. El crepúsculo es ideal para nubes altas y luminosas."),
          ("¿Cómo hago que las nubes destaquen en las fotos?", "Baja un poco la exposición, usa un filtro polarizador a unos 90° del sol e incluye un primer plano oscuro o el horizonte para dar contraste."),
          ("¿Cómo fotografío una nube para identificarla?", "Captura una zona amplia del cielo con algo de horizonte, deja el sol fuera del encuadre y haz una segunda foto unos minutos después.")],
     related=["how-to-identify-clouds", "noctilucent", "cumulus"]),

dict(key="cloud-classification-history", kind="k3", lang="es", path="/es/guias/historia-clasificacion-nubes/",
     title="Historia de la clasificación de las nubes: de Howard a la OMM",
     desc="Cómo recibieron su nombre las nubes: la clasificación latina de Luke Howard de 1803, el primer Atlas Internacional de Nubes de 1896 y la edición OMM de 2017.",
     h1="Historia de la clasificación de las nubes",
     intro="Las nubes no tuvieron nombres científicos hasta principios del siglo XIX. El sistema actual nació de los nombres latinos de un aficionado y se convirtió en un atlas internacional que mantiene la Organización Meteorológica Mundial.",
     facts=[],
     body="""<h2>Antes de los nombres</h2>
<p>La gente siempre ha observado las nubes para prever el tiempo, y muchas culturas tenían sus propias palabras para ellas. Pero durante la mayor parte de la historia se consideró que las nubes eran demasiado cambiantes para clasificarlas. Hacia 1802, el naturalista francés Jean-Baptiste Lamarck propuso una serie de nombres de nubes en francés, pero no tuvieron éxito.</p>
<h2>Luke Howard, 1803</h2>
<p>En 1802 y 1803, <b>Luke Howard</b>, químico inglés y meteorólogo aficionado, presentó un ensayo sobre las modificaciones de las nubes. Su idea clave fue que las nubes, aunque cambian constantemente, adoptan unas pocas formas básicas a las que se puede dar nombre, igual que las plantas y los animales en el sistema de Linneo. Eligió el <b>latín</b>, la lengua internacional de la ciencia en aquella época, para que los nombres pudieran usarse en todas partes.</p>
<ul>
<li><b>Cirrus</b>: fibras o rizos de cabello</li>
<li><b>Cumulus</b>: montones</li>
<li><b>Stratus</b>: capas</li>
<li><b>Nimbus</b>: nube de lluvia</li>
</ul>
<p>Los combinó para describir formas intermedias, como cirrocumulus, cirrostratus y cumulostratus. Sus nombres se popularizaron rápidamente, y el escritor alemán Goethe fue uno de los admiradores de su trabajo.</p>
<h2>Hacia un sistema internacional</h2>
<p>Durante el siglo XIX crecieron las redes de observación meteorológica, y los meteorólogos necesitaban que los observadores de distintos países describieran las nubes de la misma manera. El meteorólogo sueco <b>Hugo Hildebrandsson</b> y el meteorólogo inglés <b>Ralph Abercromby</b> trabajaron en una clasificación que añadía niveles de altura y nuevos géneros como altocumulus y altostratus. Su trabajo dio lugar al primer <b>Atlas Internacional de Nubes</b>, publicado en 1896 para el Comité Meteorológico Internacional, con fotografías en color e ilustraciones.</p>
<h2>El Atlas Internacional de Nubes de la OMM</h2>
<p>En el siglo XX llegaron nuevas ediciones, sobre todo en 1932, 1956 y 1975 (con un volumen II de fotografías en 1987). Tras la fundación de la OMM en 1950, esta pasó a encargarse del atlas. El sistema que codificó sigue vigente:</p>
<div class="table-scroll"><table>
<tr><th>Nivel</th><th>Ejemplos</th></tr>
<tr><td>Géneros (10)</td><td>Cirrus, altocumulus, cumulonimbus…</td></tr>
<tr><td>Especies</td><td>Lenticularis, castellanus, congestus…</td></tr>
<tr><td>Variedades</td><td>Undulatus, radiatus, translucidus…</td></tr>
<tr><td>Rasgos suplementarios y nubes accesorias</td><td>Mamma, virga, arcus, pileus…</td></tr>
<tr><td>Nubes madre</td><td>Nube formada a partir de otra, p. ej. stratocumulus cumulogenitus</td></tr>
</table></div>
<h2>La edición en línea de 2017</h2>
<p>En 2017, la OMM publicó un nuevo Atlas Internacional de Nubes totalmente en línea. Añadió varios términos nuevos, entre ellos:</p>
<ul>
<li><b>Asperitas</b>, un rasgo suplementario propuesto a partir de fotos de observadores aficionados</li>
<li><b>Fluctus</b>, para las ondas de Kelvin-Helmholtz</li>
<li><b>Murus</b> (nube de pared) y <b>cauda</b> (nube de cola)</li>
<li><b>Cavum</b>, la nube con agujero o agujero de caída</li>
<li><b>Volutus</b>, una especie de nube en rollo</li>
<li><b>Homogenitus</b> y otras «nubes especiales», como las estelas de condensación y las nubes de origen industrial, de incendios (flammagenitus) y de cascadas</li>
</ul>
<p>La actualización mostró cómo la fotografía, y la gran cantidad de personas que fotografían el cielo, se han convertido en parte de la ciencia de las nubes.</p>
<h2>Cómo se nombran las nubes hoy</h2>
<p>Gracias a las raíces latinas de Howard, el nombre de una nube es una descripción breve: altostratus undulatus es una capa ondulada de nivel medio. Aprender unas pocas raíces te ayuda a entender cualquier nombre que oigas. Cloud Identifier usa esta clasificación estándar, así que cuando haces una foto del cielo, el tipo que nombra coincide con el que usan los meteorólogos de todo el mundo.</p>""",
     faq=[("¿Quién puso nombre a las nubes?", "Luke Howard, químico inglés y meteorólogo aficionado, dio a las nubes sus nombres latinos (cirrus, cumulus, stratus, nimbus) en 1802–1803."),
          ("¿Qué es el Atlas Internacional de Nubes?", "La obra de referencia que define los nombres y la clasificación de las nubes. La primera edición apareció en 1896; hoy la mantiene la Organización Meteorológica Mundial, con una edición totalmente en línea desde 2017."),
          ("¿Cuándo se añadieron nuevos tipos de nubes por última vez?", "En la edición de 2017, que incorporó términos como asperitas, fluctus, murus, cauda, cavum y volutus, y nubes especiales como homogenitus.")],
     related=["cloud-types-chart", "asperitas", "how-to-identify-clouds"]),
]

