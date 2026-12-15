# Türkçe sayfa içeriği (cloudidentifier.com). Genel meteoroloji (WMO Uluslararası Bulut Atlası), yaklaşık aralıklar;
# uygulama iddiaları yalnız mağaza sayfaları ve gerçek ekran görüntüleriyle sınırlı.

PAGES = []

# ---------------------------------------------------------------- k1: 10 ana bulut türü
PAGES += [
dict(key="cirrus", kind="k1", lang="tr", path="/tr/bulut-turleri/cirrus/",
     title="Cirrus (Saçak Bulutu): Kısrak Kuyruğu, Anlamı ve Hava",
     desc="Cirrus, yani saçak bulutu, gökyüzünün çok yükseğinde ince, tüy gibi buz bulutlarıdır. Nasıl tanınır, hava için ne anlama gelir ve neyle karışır, öğren.",
     h1="Cirrus (saçak bulutu)",
     intro="Cirrus, genellikle güzel bir günde gökyüzünün çok yükseğinde gördüğün ince, beyaz, saç teline benzeyen çizgilerdir. Türkçede saçak bulutu denir; tamamen buz kristallerinden oluşur ve havanın değişmek üzere olduğunun ilk işareti olabilir.",
     facts=[("Kısaltma", "Ci"), ("Yükseklik", "Yüksek: orta enlemlerde yaklaşık 5–13 km (16.500–43.000 ft)"),
            ("Yapısı", "Buz kristalleri"), ("Görünüm", "Beyaz lifler, çizgiler, kancalar veya tüy gibi saçaklar"),
            ("Yağış", "Yere ulaşan yağış yok"), ("Hava", "Şimdilik açık; yayılan cirrus 12–24 saat içinde bir cepheyi haber verebilir")],
     body="""<h2>Cirrus nasıl tanınır?</h2>
<p>Cirrus (Latincede "saç bukleği") yaygın bulut türlerinin en yükseğidir. Havanın donma noktasının çok altında olduğu yerlerde oluştuğu için su damlacıklarından değil, buz kristallerinden oluşur. Tipik görünümü de buradan gelir: yumuşak kenarlı, genellikle parlak beyaz, altında gölge olmayan <b>ince, ipeksi, lifli teller</b>. Akşamları cirrus çoğu zaman sarı ve kırmızıya ilk boyanan ve en son sönen buluttur; çünkü senin için güneş batmış olsa bile ışığı yakalayacak kadar yüksektedir.</p>
<ul>
<li>Birbirinden ayrı beyaz lifler, dar bantlar veya parçalar</li>
<li>Saç teli gibi ya da ipeksi bir parlaklık</li>
<li>Güneşi hiç karartmadan ışığını geçiren incecik öğeler</li>
<li>Alçak bulutlar geçip giderken neredeyse yerinde duran çizgiler</li>
</ul>
<h2>Türler ve çeşitler</h2>
<p>Uluslararası Bulut Atlası birkaç tür tanımlar. <b>Cirrus uncinus</b> kanca ya da virgül biçimli uçlara sahiptir; bunlar klasik "kısrak kuyrukları"dır: buz kristalleri küçük bir baş kısmından düşer ve değişen rüzgârlarla yana doğru savrulur. <b>Cirrus fibratus</b> kancasız, neredeyse düz veya hafif kıvrık liflerden oluşur. <b>Cirrus spissatus</b> güneşe karşı gri görünecek kadar yoğundur ve çoğu zaman bir oraj bulutunun örsünden gelir. <b>Cirrus castellanus</b> ve <b>floccus</b> küçük kuleler veya püsküller gösterir. <b>Radiatus</b> gibi çeşitler ise ufukta birleşiyormuş gibi görünen bantları tanımlar.</p>
<h2>Cirrus ve hava durumu</h2>
<p>Masmavi bir gökyüzünde birkaç dağınık cirrus genellikle güzel hava demektir. Dikkat etmen gereken şey <b>zaman içindeki değişimdir</b>. Cirrus çoğalır, kalınlaşır ve ardından sütlü bir cirrostratus örtüsü, sonra da gri altostratus gelirse büyük olasılıkla bir sıcak cephe yaklaşıyordur ve yaklaşık 12 ila 24 saat içinde yağmur ya da kar gelebilir. Denizcilerin "kısrak kuyruğu ve uskumru pulu, büyük gemilere yelken indirtir" sözü bu sıralamayı anlatır. Bu bir ipucudur, garanti değil: Cirrus'lu pek çok gökyüzü hiç yağmur getirmeden geçer.</p>
<p>Uzaktaki oraj bulutlarından sürüklenen yoğun cirrus, kendi gökyüzün açık kalsa bile rüzgârın geldiği yönde bir yerde derin konveksiyon olduğunu gösterir.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<ul>
<li><b>Uçak izleri</b> düzdür, bir uçağın arkasında başlar ve cirrus benzeri örtülere yayılabilir. Eski, yayılmış uçak izlerini doğal cirrustan ayırmak zor olabilir.</li>
<li><b>Cirrostratus</b> ayrı çizgiler değil, kesintisiz bir örtüdür; güneşin çevresinde hale ara.</li>
<li><b>Cirrocumulus</b> lif değil, minik taneler veya dalgacıklar gösterir.</li>
<li><b>Altostratus</b> daha gri ve daha alçaktır; güneşi net parlatmak yerine karartır.</li>
</ul>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Cirrus tropiklerden kutup bölgelerine kadar her mevsimde ve her iklimde görülür; kutuplarda hava daha soğuk olduğu için daha alçakta oluşabilir. Hava sistemlerinin önünde ve oraj bulutlarının rüzgâr altında sık rastlanır.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Cirrus soluk bir buluttur; pozlamayı yere değil gökyüzüne göre yap, kontrastı artırmak için polarize filtre kullan veya mavi gökyüzünün kenarından yararlan. En çok renk gün doğumu ve gün batımında olur. Baktığın şeyin cirrus mu, cirrostratus mu yoksa eski bir uçak izi mi olduğundan emin değilsen Cloud Identifier ile bir fotoğraf çek; uygulama türü söyler ve genellikle getirdiği havayı açıklar.</p>""",
     faq=[("Cirrus bulutları hava için ne anlama gelir?", "Dağınık cirrus genellikle şimdilik güzel hava demektir. Çoğalıp kalınlaşarak bir örtüye dönüşen cirrus, yaklaşan bir sıcak cepheyi ve yaklaşık bir gün içinde yağmur ya da karı haber verebilir."),
          ("Cirrus bulutları ne kadar yüksektedir?", "Orta enlemlerde genellikle yaklaşık 5 ila 13 km (16.500 ila 43.000 ft); tropiklerde daha yüksek, kutuplara yakın yerlerde daha alçaktır."),
          ("Cirrus bulutları neden tüy gibidir?", "Yavaşça düşen buz kristallerinden oluşurlar ve yükseklikle hızı ve yönü değişen rüzgârlar bu kristalleri uzatır; böylece çizgiler ve kancalar oluşur."),
          ("Kısrak kuyruğu ile cirrus aynı şey mi?", "Evet. Kısrak kuyruğu, kanca veya virgül biçimli uçları olan cirrus uncinus türünün halk arasındaki adıdır.")],
     related=["cirrostratus", "contrails", "clouds-and-weather-forecast"]),

dict(key="cirrocumulus", kind="k1", lang="tr", path="/tr/bulut-turleri/cirrocumulus/",
     title="Cirrocumulus (Saçak-Küme Bulutu): Uskumru Gökyüzü",
     desc="Cirrocumulus, yüksekte minik beyaz dalgacıklardan oluşan uskumru gökyüzüdür. Nasıl tanınır, altocumulus'tan nasıl ayrılır ve hava için ne demektir, öğren.",
     h1="Cirrocumulus (saçak-küme bulutu)",
     intro="Cirrocumulus, dalgacıklar veya taneler halinde dizilmiş minik beyaz bulutçuklardan oluşan yüksek ve ince bir katmandır: klasik uskumru gökyüzü. Türkçede saçak-küme bulutu denir; daha az görülen bulut türlerindendir ve nadiren uzun süre kalır.",
     facts=[("Kısaltma", "Cc"), ("Yükseklik", "Yüksek: yaklaşık 5–12 km (16.500–40.000 ft)"),
            ("Yapısı", "Çoğunlukla buz kristalleri, bazen aşırı soğumuş damlacıklar"),
            ("Görünüm", "Gölgesiz minik beyaz taneler veya dalgacıklar"),
            ("Yağış", "Yok"), ("Hava", "Açık; yükseklerde artan nemin işareti olabilir")],
     body="""<h2>Cirrocumulus nasıl tanınır?</h2>
<p>Cirrocumulus, "cirrus" (yüksek, buzlu) ve "cumulus" (yığın) kelimelerini birleştirir. <b>Çok küçük bulutçuklardan</b> oluşan ince bir örtü veya parça olarak görünür: taneler, dalgacıklar ya da minik yuvarlak püsküller, çoğu zaman düzenli sıralar halinde. Belirleyici özellikler boyut ve gölgedir. Her öğe minicik olur ve cirrocumulus'un alt yüzünde <b>gri gölge yoktur</b>; baştan sona beyaz ya da soluktur.</p>
<ol class="checks">
<li><b>Boyut testi:</b> kolunu uzat. Her bulutçuk serçe parmağından daha dar olmalı. Öğeler bir ila üç parmak genişliğindeyse büyük olasılıkla altocumulus'a bakıyorsun.</li>
<li><b>Gölge:</b> cirrocumulus her yerinden beyazdır. Altocumulus'ta genellikle daha koyu gölgeli kısımlar bulunur.</li>
<li><b>Doku:</b> çoğu zaman balık pulu, kum dalgacıkları veya ince bir bal peteği gibi görünür.</li>
</ol>
<h2>Türler ve çeşitler</h2>
<p>Yaygın türler şunlardır: <b>stratiformis</b> (geniş bir örtü), <b>lenticularis</b> (genellikle dağların yakınında görülen pürüzsüz mercek biçimleri), <b>castellanus</b> (küçük kuleler) ve <b>floccus</b> (küçük, dağınık püsküller). <b>Undulatus</b> çeşidi paralel dalgalar gösterir, <b>lacunosus</b> ise küçük yuvarlak deliklerden oluşan bir ağdır. Bulutçuklar küçük ve aynı boyda damlacıklar içerebildiği için güneşin yakınında pastel renkler, yani yanardönerlik (irizasyon) bazen görülebilir.</p>
<h2>Neden kısa ömürlüdür?</h2>
<p>Cirrocumulus çoğu zaman yüksekteki ince ve nemli bir hava katmanı hafifçe kararsızlaşıp minik hücreler halinde devrildiğinde oluşur. Aşırı soğumuş su damlacıkları hızla donma eğilimindedir ve bulut ardından cirrus ya da cirrostratus'a dönüşür. Bu yüzden uskumru gökyüzünü, bir örtüye ya da çizgilere dönüşmeden önce yalnızca kısa bir süre görebilirsin.</p>
<h2>Cirrocumulus ve hava durumu</h2>
<p>Cirrocumulus tek başına yağmur getirmez. Yükseklerde nem ve bir miktar kararsızlık olduğunu gösterir. Yayılan cirrus ve cirrostratus ile birlikte göründüğünde sıcak cephenin önündeki yüksek bulut kalkanının parçası olabilir; bu durumda hava bir gün içinde bozabilir. Halk arasındaki "uskumru gökyüzü, yirmi dört saat kuru kalmaz" sözündeki uskumru gökyüzü cirrocumulus da olabilir, altocumulus da; bunu bir ipucu olarak gör ve tahmine bak.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<div class="table-scroll"><table>
<tr><th>Bulut</th><th>Öğe boyutu</th><th>Gölge</th><th>Yükseklik</th></tr>
<tr><td>Cirrocumulus</td><td>Serçe parmağından küçük</td><td>Yok</td><td>Yüksek</td></tr>
<tr><td>Altocumulus</td><td>Yaklaşık 1–3 parmak</td><td>Genellikle biraz gri</td><td>Orta</td></tr>
<tr><td>Stratocumulus</td><td>Yumruktan büyük</td><td>Gri, çoğu zaman koyu</td><td>Alçak</td></tr>
</table></div>
<p>Cirrus'ta taneler değil lifli teller vardır; cirrostratus ise öğeleri seçilemeyen pürüzsüz bir örtüdür.</p>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Cirrocumulus dünyanın her yerinde ve her mevsimde görülür, ancak cirrus veya altocumulus'tan daha nadirdir ve genellikle gökyüzünün yalnızca bir kısmını kaplar. Onu yüksek bulut örtülerinin kenarlarında, çoğu zaman cirrus veya cirrostratus ile karışık halde ara ve birkaç dakika sonra yeniden bak; desen hızla değişir.</p>
<h2>Fotoğraf ipuçları</h2>
<p>İnce deseni göstermek için zum yap veya kırp; ölçek için güneşle aydınlanmış bir kenarı ya da daha alçak bir bulutu kadraja al. Şafakta ve alacakaranlıkta alçak güneş dokuyu ortaya çıkarır. Gökyüzünün cirrocumulus mu altocumulus mu olduğundan emin değilsen Cloud Identifier'daki bir fotoğraf sana türü, tipik yüksekliği ve neye işaret ettiğini söyler.</p>""",
     faq=[("Uskumru gökyüzü nedir?", "Balık pulunu andıran, düzenli dizilmiş küçük bulutçuklarla dolu bir gökyüzü. Genellikle cirrocumulus ya da altocumulus'tur."),
          ("Cirrocumulus yağmur geleceği anlamına mı gelir?", "Tek başına hayır. Sıcak cephenin önündeki bulut dizisinin parçası olabilir; bu yüzden yüksek bulutların kalınlaşmaya devam edip etmediğini izlemekte fayda var."),
          ("Cirrocumulus'u altocumulus'tan nasıl ayırırım?", "Cirrocumulus öğeleri minicik (kol uzunluğunda bir parmaktan dar) ve gölgesizdir. Altocumulus öğeleri daha büyüktür ve genellikle kısmen gridir.")],
     related=["altocumulus", "cirrus", "how-to-identify-clouds"]),

dict(key="cirrostratus", kind="k1", lang="tr", path="/tr/bulut-turleri/cirrostratus/",
     title="Cirrostratus (Saçak-Katman Bulutu): Güneş Halesi ve Anlamı",
     desc="Cirrostratus, güneş ve ayın çevresinde hale oluşturan ince, sütlü bir buz bulutu örtüsüdür. Nasıl tanınır ve neden çoğu zaman yağmur ya da kardan önce gelir?",
     h1="Cirrostratus (saçak-katman bulutu)",
     intro="Cirrostratus, bütün gökyüzünü kaplayabilen saydam, beyazımsı bir buz bulutu örtüsüdür. Türkçede saçak-katman bulutu denir; en bilinen işareti güneşin ya da ayın çevresindeki ışık halkası, yani 22° halesidir.",
     facts=[("Kısaltma", "Cs"), ("Yükseklik", "Yüksek: yaklaşık 5–12 km (16.500–40.000 ft)"),
            ("Yapısı", "Buz kristalleri"), ("Görünüm", "İnce, sütlü beyaz örtü; pürüzsüz veya hafif lifli"),
            ("Yağış", "Yok"), ("Hava", "Çoğu zaman bir sıcak cepheden 12–24 saat önce")],
     body="""<h2>Cirrostratus nasıl tanınır?</h2>
<p>Cirrostratus o kadar incedir ki gözden kaçması kolaydır. Gökyüzü yalnızca açık maviden daha soluk ve sütlü görünür, güneş yine de gölge yapar. Şu işaretlere bak:</p>
<ul>
<li>Gökyüzünün bir kısmını veya tamamını kaplayan, belirgin öğeleri olmayan <b>beyazımsı bir örtü</b></li>
<li>Güneş veya ay açıkça görünür, kenarları keskindir</li>
<li>Bir <b>hale</b>: güneşten ya da aydan yaklaşık 22° uzakta (aşağı yukarı açılmış bir el karışı kadar) bir ışık halkası</li>
<li>Bazen örtünün içinde ince lifler veya çizgiler</li>
</ul>
<p>Haleler, güneş ışığı altıgen buz kristallerinden geçerken kırıldığında oluşur. Bir hale görmek, bulutun cirrostratus olduğuna dair güçlü bir ipucudur. Aynı kristallerden kaynaklanan yalancı güneşleri (güneşin iki yanındaki parlak noktalar) ve yayları da görebilirsin.</p>
<h2>Türler</h2>
<p><b>Cirrostratus fibratus</b> ince çizgili, lifli bir örtü gösterir. <b>Cirrostratus nebulosus</b> pürüzsüz, özelliksiz bir örtüdür; bazen o kadar soluktur ki onu yalnızca hale ele verir. <b>Duplicatus</b> ve <b>undulatus</b> çeşitleri katmanlı veya dalgalı örtüleri tanımlar.</p>
<h2>Cirrostratus ve hava durumu</h2>
<p>Cirrostratus, sıcak cephenin önündeki bulut dizisinin klasik orta aşamasıdır. Önce dağınık cirrus gelir, sonra yayılan bir cirrostratus örtüsü, ardından güneşi karartan gri altostratus ve sonunda sürekli yağmur ya da kar getiren alçak, kalın nimbostratus. "Güneşin ya da ayın etrafında halka, yağmur ya da kar yolda" türünden halk kuralları bunu yansıtır: Bu düzende hale çoğu zaman yağıştan yaklaşık 12 ila 24 saat önce görünür. Yine de pek çok haleyi, özellikle örtü kalınlaşmazsa, yağmur izlemez. Gidişatı izle ve resmî tahmine bak.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<ul>
<li><b>Altostratus</b> daha gri ve kalındır; güneş buzlu camın arkasındaymış gibi görünür, keskin bir kenarı yoktur ve hale oluşmaz.</li>
<li><b>Cirrus</b>, aralarında mavi gökyüzü olan ayrı tellerden oluşur.</li>
<li><b>Pus veya duman</b> da gökyüzünü beyazlatabilir, ama hale oluşturmaz ve ufka yakın yerlerde çoğu zaman kahverengimsi veya sarımsı görünür.</li>
</ul>
<h2>Hale nasıl kontrol edilir?</h2>
<p>Güneş gizlenecek şekilde bir binanın gölgesinde dur ve çevresine bak. Açılmış bir el karışı uzaklıkta, iç tarafı kırmızımsı soluk bir halka buz bulutunu doğrular. Geceleri parlak ayın çevresindeki hale de aynı şekilde işe yarar.</p>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Cirrostratus dünyanın her yerinde ve her mevsimde görülür. Orta enlemlerde en çok batıdan gelen cephe sistemlerinin önünde görülür. Büyük oraj bulutlarının örslerinden de yayılabilir.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Bir haleyi fotoğraflamak için güneşi bir bina, ağaç veya elinle kapat ve geniş açılı bir lens kullan; 22° halesi çoğu insanın sandığından büyüktür. Doğrudan güneşe bakma. Cloud Identifier'da örtünün fotoğrafını çekersen cirrostratus mu yoksa daha kalın altostratus mu olduğunu öğrenir, sohbette hale hakkında ek sorular sorabilirsin.</p>""",
     faq=[("Güneşin etrafındaki hale ne anlama gelir?", "İnce bir buz bulutunun, genellikle cirrostratus'un bulunduğunu gösterir. Çoğu zaman bir sıcak cephenin önünde görülür; bu yüzden bir gün içinde yağmur ya da kar gelebilir, ama her zaman değil."),
          ("Cirrostratus'u altostratus'tan nasıl ayırırım?", "Cirrostratus'un arkasında güneş keskin görünür, gölge yapar ve çoğu zaman hale vardır. Altostratus'un arkasında güneş sönük ve bulanıktır, hale yoktur."),
          ("Cirrostratus yağmur yağdırır mı?", "Hayır. Çok ince ve çok yüksektir. Bir cephe gelirse yağmur daha sonra, daha alçak ve kalın bulutlardan yağar.")],
     related=["cirrus", "altostratus", "clouds-and-weather-forecast"]),

dict(key="altocumulus", kind="k1", lang="tr", path="/tr/bulut-turleri/altocumulus/",
     title="Altocumulus (Orta-Küme Bulutu): Nasıl Tanınır, Ne Anlama Gelir?",
     desc="Altocumulus, yuvarlak beyaz ve gri bulutçuklardan oluşan orta seviye bir buluttur. Altocumulus'u, türlerini ve hava durumu için ne söylediğini öğren.",
     h1="Altocumulus (orta-küme bulutu)",
     intro="Altocumulus, beyaz ve gri gölgeli yuvarlak parçalar, rulolar veya dalgacıklardan oluşan orta seviye bir buluttur. Türkçede orta-küme bulutu denir; en yaygın ve özellikle gün doğumu ve batımında en fotojenik bulutlardan biridir.",
     facts=[("Kısaltma", "Ac"), ("Yükseklik", "Orta: yaklaşık 2–7 km (6.500–23.000 ft)"),
            ("Yapısı", "Çoğunlukla su damlacıkları, sıklıkla aşırı soğumuş"),
            ("Görünüm", "Parça veya örtü halinde yuvarlak bulutçuklar, rulolar ya da dalgalar"),
            ("Yağış", "Nadiren; bazen virga"), ("Hava", "Genellikle açık; castellanus ileride oraj habercisi olabilir")],
     body="""<h2>Altocumulus nasıl tanınır?</h2>
<p>Altocumulus ("yüksek yığın", aslında orta seviye bir bulut olsa da) birçok ayrı öğeden oluşan katmanlar veya parçalar oluşturur: yuvarlak kütleler, rulolar, pullar veya dalgalar. Genellikle beyazdırlar, biraz <b>gri gölge</b> taşırlar ve çoğu zaman sıralar veya bantlar halinde dizilirler.</p>
<ol class="checks">
<li><b>Boyut:</b> kol uzunluğunda öğelerin çoğu yaklaşık bir ila üç parmak genişliğindedir. Daha küçükse cirrocumulus, daha büyükse stratocumulus'tur.</li>
<li><b>Gölge:</b> saf beyaz cirrocumulus'un aksine her bulutçuğun bir kısmı gridir.</li>
<li><b>Boşluklar:</b> öğelerin arasından çoğu zaman mavi gökyüzü veya daha yüksek bulutlar görünür.</li>
<li><b>Alacakaranlıkta renk:</b> altocumulus gün doğumu ve batımında muhteşem turuncu ve pembe tonlara bürünür.</li>
</ol>
<h2>Türler ve çeşitler</h2>
<ul>
<li><b>Altocumulus stratiformis:</b> bulutçuklardan oluşan geniş bir örtü; en yaygın biçimdir.</li>
<li><b>Altocumulus lenticularis:</b> dağların üzerindeki hava dalgalarıyla oluşan pürüzsüz mercek veya badem biçimleri. Mercek bulutlarına bak.</li>
<li><b>Altocumulus castellanus:</b> ortak bir tabandan yükselen küçük kuleler. Sıcak ve nemli bir sabahta orta seviyelerde kararsız hava olduğunu gösterir ve öğleden sonraki orajların erken bir işareti olabilir.</li>
<li><b>Altocumulus floccus:</b> çoğu zaman altından virga sarkan dağınık püsküller.</li>
<li>Çeşitler arasında <b>undulatus</b> (dalgalar), <b>radiatus</b> (sıralar), <b>lacunosus</b> (delikler) ve <b>translucidus</b>/<b>opacus</b> (ince veya kalın) bulunur.</li>
</ul>
<p>İnce altocumulus'ta damlacıklar küçük ve birbirine yakın boyda olduğu için güneşin ya da ayın hemen çevresinde renkli halkalar olan <b>korona</b> ve <b>yanardönerlik</b> sık görülür.</p>
<h2>Altocumulus ve hava durumu</h2>
<p>Altocumulus'lu gökyüzlerinin çoğu durgun ya da değişken ama kuru havayla gelir. Yine de dikkat etmeye değer birkaç düzen var. Kalınlaşıp gri bir katmana dönüşen altocumulus yaklaşan bir cephenin parçası olabilir. Sıcak bir yaz sabahında castellanus veya floccus, atmosferin kararsız olduğunu ve gün içinde oraj gelişebileceğini düşündürür. Lentiküler altocumulus ise tepeler ya da dağlar üzerinde yükseklerde kuvvetli rüzgâr demektir. Her zaman olduğu gibi bunlar tahmin değil, ipucudur.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<div class="table-scroll"><table>
<tr><th>Bulut</th><th>Yükseklik</th><th>Kol uzunluğunda öğe boyutu</th></tr>
<tr><td>Cirrocumulus</td><td>Yüksek</td><td>Serçe parmağından küçük, gölgesiz</td></tr>
<tr><td>Altocumulus</td><td>Orta</td><td>Yaklaşık 1–3 parmak, biraz gölgeli</td></tr>
<tr><td>Stratocumulus</td><td>Alçak</td><td>Yumruk boyunda veya daha büyük, gri</td></tr>
</table></div>
<p>Bu sitedeki örnekler arasında gün batımında çekilmiş gerçek bir Altocumulus sonucu da var; uygulamanın tür, hava ve yükseklik açıklamasıyla birlikte.</p>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Altocumulus her mevsimde ve her iklimde yaygındır. Orta enlemlerde çoğu zaman cepheler arasındaki değişken havada, orajlardan önceki yaz sabahlarında ve dağların rüzgâr altında mercek bulutu olarak görülür. Neredeyse her bulut türüyle birlikte bulunabilir; bu yüzden orta yükseklikte, alçak cumulus veya stratocumulus'un üstünde ve tüy gibi cirrus'un altında duran yuvarlak parçalı katmanı ara. Küçük damlacıklardan oluştuğu için gün doğumu ve batımında çoğu zaman tüm bulutların en parlak renklerini verir.</p>
<h2>Fotoğraf ipuçları</h2>
<p>En iyi altocumulus fotoğrafları, alt yüzün aydınlandığı gün doğumu ve batımı çevresindeki 20 dakikada çekilir. Deseni gökyüzü boyunca göstermek için geniş açı kullan ve ölçek için ufku kadraja al. Cloud Identifier tek bir fotoğrafla altocumulus'u benzerlerinden ayırabilir.</p>""",
     faq=[("Altocumulus bulutları nasıl bir hava getirir?", "Genellikle açık ya da değişken hava. Kalınlaşan altocumulus bir cepheden önce gelebilir; sıcak bir sabahta kuleli castellanus ise ilerleyen saatlerde oraj anlamına gelebilir."),
          ("Altocumulus bulutları ne kadar yüksektedir?", "Enleme ve mevsime göre yaklaşık 2 ila 7 km (6.500 ila 23.000 ft)."),
          ("Altocumulus ile cirrocumulus arasındaki fark nedir?", "Altocumulus daha alçaktır; bulutçukları daha büyüktür (kol uzunluğunda bir ila üç parmak) ve kısmen gridir. Cirrocumulus daha yüksektir ve minik beyaz tanelerden oluşur.")],
     related=["cirrocumulus", "stratocumulus", "lenticular"]),

dict(key="altostratus", kind="k1", lang="tr", path="/tr/bulut-turleri/altostratus/",
     title="Altostratus (Orta-Katman Bulutu): Gri Gök ve Yaklaşan Yağmur",
     desc="Altostratus, güneşi buzlu camın arkasındaymış gibi gösteren gri, orta seviye bir örtüdür. Nasıl tanınır ve neden çoğu zaman sürekli yağmurdan önce gelir?",
     h1="Altostratus (orta-katman bulutu)",
     intro="Altostratus, gökyüzünün büyük kısmını ya da tamamını kaplayan gri veya mavimsi bir bulut örtüsüdür; güneş arkasından buzlu camdan bakar gibi görünür. Türkçede orta-katman bulutu denir ve genellikle bir hava sisteminin geldiğinin işaretidir.",
     facts=[("Kısaltma", "As"), ("Yükseklik", "Orta: taban yaklaşık 2–7 km (6.500–23.000 ft), çoğu zaman birkaç km kalınlıkta"),
            ("Yapısı", "Su damlacıkları ve buz kristalleri"), ("Görünüm", "Tekdüze gri veya mavimsi örtü; sönük güneş"),
            ("Yağış", "Hafif yağmur veya kar olabilir, sıklıkla virga"), ("Hava", "Sık sık sürekli yağmur veya kardan önce gelir")],
     body="""<h2>Altostratus nasıl tanınır?</h2>
<p>Altostratus en gösterişsiz bulutlardan biridir, ama havayı okumak için en faydalılarındandır. Ufka kadar uzanabilen <b>özelliksiz gri veya mavimsi gri bir katmandır</b>. Asıl testi güneştir:</p>
<ul>
<li>Güneş veya ay yalnızca <b>sönük, bulanık bir disk</b> olarak, "buzlu camın arkasından" görünür.</li>
<li>Yerdeki nesneler <b>belirgin gölge yapmaz</b>.</li>
<li><b>Hale yoktur</b>; hale için cirrostratus'un daha ince buz örtüsü gerekir.</li>
<li>Daha kalın kısımlar güneşi tamamen gizleyebilir.</li>
</ul>
<h2>Çeşitler</h2>
<p>Altostratus'un türü yoktur, yalnızca çeşitleri vardır: <b>translucidus</b> (güneşi gösterecek kadar ince), <b>opacus</b> (gizleyecek kadar kalın), <b>duplicatus</b> (birden fazla katman), <b>undulatus</b> (dalgalı) ve <b>radiatus</b> (bantlı). Alt yüzünde çoğu zaman <b>virga</b> (yere ulaşmadan buharlaşan yağış) veya <b>mamma</b> gibi ek özellikler bulunur.</p>
<h2>Nasıl oluşur?</h2>
<p>Altostratus, büyük bir hava kütlesi geniş bir alanda yavaşça yükseldiğinde oluşur; tipik olarak sıcak ve nemli havanın soğuk havanın üzerine kaydığı bir sıcak cephe boyunca. Yükselme yumuşak ve geniş alanlı olduğu için bulut yığınlar değil, bir örtü oluşturur. Çoğu zaman kalınlaşan cirrostratus'tan gelişir, daha da kalınlaşıp alçalarak nimbostratus'a dönüşebilir.</p>
<h2>Altostratus ve hava durumu</h2>
<p>Orta seviye bulutlar içinde yaklaşan yağışla en yakından ilişkili olan altostratus'tur. Klasik sıcak cephe dizisinde gökyüzü cirrus'tan cirrostratus'a (hale), ardından altostratus'a (sönük güneş) ve sonra sürekli yağmur ya da kar getiren nimbostratus'a geçer; bu bazen birkaç saat içinde olur. Altostratus'un kendisinden de hafif yağmur veya kar düşebilir. Güneşin kalınlaşan gri bir örtünün arkasında solduğunu ve bulut tabanının alçaldığını fark edersen tahmine bakmanın tam zamanıdır. Altostratus bir oraj bulutunun yayılan örsünden de oluşabilir veya bir cephenin arkasında pek bir şey getirmeden kalabilir.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<ul>
<li><b>Cirrostratus:</b> daha ince ve beyazdır; güneş keskindir, gölgeler görünür, çoğu zaman hale vardır.</li>
<li><b>Nimbostratus:</b> daha koyu ve alçaktır; tabanı yırtık görünür ve yağış süreklidir; güneş tamamen gizlenir.</li>
<li><b>Stratus:</b> daha alçaktır ve çoğu zaman tepeleri gizler; yağmur yerine çisenti verir. Alçak stratus'lu bir günde bulut yakın gibi görünür; altostratus ise uzak ve tekdüze görünür.</li>
</ul>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Altostratus orta enlemlerde en çok, cephe sistemlerinin en sık geçtiği sonbahar, kış ve ilkbaharda görülür. Binlerce kilometrekareyi kaplayabilir; bu yüzden birkaç saat içinde bütün gökyüzü tekdüze griye dönerse altostratus güçlü bir adaydır.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Altostratus'u tek başına ilginç kılmak zordur. Sönük güneşi (dikkatle; ona uzun süre bakma) ve loş ışığı gösterecek yerden bir şeyi kadraja al. Gökyüzünün cirrostratus'tan altostratus'a dönüşünü gösteren bir hızlandırılmış çekim, yaklaşan bir cepheyi belgelemenin harika bir yoludur. Cloud Identifier'da çekeceğin bir fotoğraf, altostratus mu yoksa nimbostratus mu altında olduğunu ve sırada ne beklemen gerektiğini söyler.</p>""",
     faq=[("Altostratus yağmur demek mi?", "Çoğu zaman evet. Sıklıkla yaklaşan bir cephenin sürekli yağmur ya da karından birkaç saat önce gelir ve kendisinden doğrudan hafif yağış da düşebilir."),
          ("Altostratus'un arkasında güneş neden bulanık görünür?", "Bulut ışığın çoğunu saçacak kadar kalındır; bu yüzden güneş, buzlu camın arkasından bakıyormuş gibi keskin kenarı olmayan sönük bir disk olarak görünür."),
          ("Altostratus ile nimbostratus arasındaki fark nedir?", "Nimbostratus daha alçak, koyu ve kalındır; güneşi tamamen gizler ve sürekli yağış getirir. Altostratus ise güneşin hâlâ soluk biçimde görünmesine izin verir.")],
     related=["cirrostratus", "nimbostratus", "rain-clouds"]),
]

PAGES += [
dict(key="nimbostratus", kind="k1", lang="tr", path="/tr/bulut-turleri/nimbostratus/",
     title="Nimbostratus (Yağmur-Katman Bulutu): Gri Yağmur Bulutu",
     desc="Nimbostratus, uzun süren sürekli yağmur ve karın ardındaki kalın, koyu gri buluttur. Nasıl tanınır, kümülonimbüsten farkı nedir ve ne kadar sürer, öğren.",
     h1="Nimbostratus (yağmur-katman bulutu)",
     intro="Nimbostratus, saatlerce sürekli yağmur ya da kar getiren kalın, koyu gri katmandır. Türkçede yağmur-katman bulutu denir; tepende olduğunda bütün gökyüzü donuk görünür ve güneş tamamen gizlenir.",
     facts=[("Kısaltma", "Ns"), ("Yükseklik", "Taban genellikle alçak (yaklaşık 2 km'nin altında), tepe çoğu zaman 3–6 km veya daha yüksek"),
            ("Yapısı", "Su damlacıkları, yağmur damlaları, kar taneleri ve buz kristalleri"),
            ("Görünüm", "Yırtık, dağınık tabanlı, koyu gri, özelliksiz katman"),
            ("Yağış", "Sürekli yağmur veya kar"), ("Hava", "Uzun süreli, sürekli yağış")],
     body="""<h2>Nimbostratus nasıl tanınır?</h2>
<p>Nimbostratus ("yağmur katmanı") ders kitaplarındaki yağmurlu gün bulutudur. Bütün gökyüzünü, güneşi tamamen gizleyecek kalınlıkta <b>koyu gri, tekdüze</b> bir katmanla kaplar. Tabanı dağınıktır, çoğu zaman düşen yağmur ya da karla bulanıklaşır ve altında sık sık alçak bulutların yırtık parçaları (pannus veya halk arasında "scud") sürüklenir.</p>
<ol class="checks">
<li><b>Güneş hiç yok:</b> güneşin nerede olduğunu anlayamazsın.</li>
<li><b>Sürekli yağış:</b> kısa sağanaklar halinde değil, düzenli yağan yağmur ya da kar.</li>
<li><b>Yapı yok:</b> kule, rulo veya parça yok, yalnızca düz bir gri.</li>
<li><b>Loş ışık:</b> gün, öğlen bile kasvetli hissettirir.</li>
</ol>
<h2>Nasıl oluşur?</h2>
<p>Nimbostratus, derin bir nemli hava katmanı geniş bir alanda yavaşça yükseldiğinde oluşur; tipik olarak bir sıcak cephe boyunca ya da orta enlem alçak basınç sisteminin merkezinde. Genellikle kalınlaşıp alçalan altostratus'tan gelişir. Kullanılan sınıflandırmaya göre alçak ya da orta bulut sayılsa da dikeyde kalındır: Birkaç kilometre yukarı uzanabilir; bu kadar çok yağış üretebilmesinin nedeni de budur.</p>
<h2>Nimbostratus ve hava durumu</h2>
<p>Nimbostratus altında birkaç saat, bazen günün büyük bölümü boyunca sürebilen <b>düzenli, orta şiddette yağmur ya da kar</b> bekleyebilirsin. Genellikle şimşek, gök gürültüsü veya dolu eşlik etmez. Cephe geçtiğinde yağmur kesilme eğilimindedir, gökyüzü açılabilir ve rüzgâr çoğu zaman yön değiştirir. Kışın pek çok uzun kar yağışının sorumlusu nimbostratus'tur; yükseklerde sıcak bir katman varsa donan yağmur da getirebilir, bu yüzden resmî uyarıları takip et.</p>
<h2>Nimbostratus ile kümülonimbüs karşılaştırması</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Nimbostratus</th><th>Cumulonimbus</th></tr>
<tr><td>Biçim</td><td>Düz, özelliksiz katman</td><td>Dev kule, çoğu zaman örslü</td></tr>
<tr><td>Yağış</td><td>Düzenli, orta şiddette, uzun süreli</td><td>Şiddetli sağanaklar, kısa patlamalar</td></tr>
<tr><td>Gök gürültüsü ve dolu</td><td>Tipik değil</td><td>Yaygın</td></tr>
<tr><td>Süre</td><td>Saatler</td><td>Bir yerde genellikle bir saatten az</td></tr>
</table></div>
<p>Orajlar zaman zaman bir nimbostratus katmanının içine gömülü ve gözden gizli olabilir. Gri bir gökyüzü altında gök gürültüsü duyarsan bunu oraj kabul et ve sığınacak bir yer bul.</p>
<h2>Karıştırılabilecek diğer bulutlar</h2>
<ul>
<li><b>Altostratus</b> daha ince ve daha yüksektir; güneş arkasından soluk biçimde görünür.</li>
<li><b>Stratus</b> da gri ve alçaktır, ama daha incedir, çoğu zaman daha açık gridir ve yağmur yerine çisenti verir.</li>
<li><b>Stratocumulus</b>'ta seçilebilen topaklar ve boşluklar vardır.</li>
</ul>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Nimbostratus en çok orta ve yüksek enlemlerde, özellikle cephe sistemlerinin sık olduğu yılın serin yarısında görülür. Aynı anda çok geniş alanları, çoğu zaman yüzlerce kilometreyi kaplar; yağmurlu bir günde nereye gidersen git her yerin gri olmasının nedeni budur.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Nimbostratus biçimle değil atmosferle ilgilidir. Daha koyu bir arka plana karşı yağmur çizgilerini, alçaktan sürüklenen yırtık bulutları veya ıslak sokaklardaki yansımaları ara. Telefonunu yağmurdan koru. Gri gökyüzünün nimbostratus mu altostratus mu olduğundan emin değilsen Cloud Identifier bir fotoğraftan bunu söyleyip neler bekleyebileceğini açıklayabilir.</p>""",
     faq=[("Nimbostratus bulutları nasıl bir hava getirir?", "Çoğu zaman birkaç saat süren, genellikle gök gürültüsü veya dolu olmadan sürekli ve düzenli yağmur ya da kar."),
          ("Nimbostratus alçak bulut mu, orta bulut mu?", "Tabanı genellikle alçaktır, ama orta seviyeler boyunca uzanan kalın bir buluttur. Farklı kaynaklar onu alçak ya da orta bulut olarak listeler; WMO, tabanı çoğu zaman alçak seviyelere inen orta seviye bir cins olarak kabul eder."),
          ("Nimbostratus oraj üretebilir mi?", "Kendi başına hayır, ama orajlar bir nimbostratus katmanının içinde gizli olabilir. Gök gürültüsü duyarsan sığınacak bir yer bul.")],
     related=["altostratus", "rain-clouds", "stratus"]),

dict(key="stratocumulus", kind="k1", lang="tr", path="/tr/bulut-turleri/stratocumulus/",
     title="Stratocumulus (Katman-Küme Bulutu): Tanıma ve Hava Anlamı",
     desc="Stratocumulus Dünya'nın en yaygın bulutudur: aralıklı, alçak gri ve beyaz topaklar ve rulolar. Nasıl tanınır, altocumulus'tan farkı ve ne anlama gelir?",
     h1="Stratocumulus (katman-küme bulutu)",
     intro="Stratocumulus, gri ve beyaz topaklardan, rulolardan veya parçalardan oluşan, çoğu zaman aralarından mavi gökyüzü görünen alçak bir katmandır. Türkçede katman-küme bulutu denir; özellikle okyanuslar üzerinde Dünya'nın en yaygın bulut türüdür.",
     facts=[("Kısaltma", "Sc"), ("Yükseklik", "Alçak: taban yaklaşık 0,5–2 km (1.500–6.500 ft)"),
            ("Yapısı", "Su damlacıkları"), ("Görünüm", "Bir katman halinde gri-beyaz topaklar, rulolar veya parçalar"),
            ("Yağış", "Genellikle yok; bazen hafif çisenti, yağmur veya kar"), ("Hava", "Çoğunlukla kuru, sıklıkla kapalı; durgun havada yaygın")],
     body="""<h2>Stratocumulus nasıl tanınır?</h2>
<p>Stratocumulus ("katmanlı yığın") düz stratus ile kabarık cumulus arasında yer alır. Genellikle birbirine bitişik ya da dar boşluklarla ayrılmış, beyazdan koyu griye <b>büyük, yuvarlak kütleler veya rulolardan</b> oluşan bir katman ya da parçalar oluşturur.</p>
<ul>
<li><b>Büyük öğeler:</b> kol uzunluğunda her topak üç parmaktan büyüktür, çoğu zaman yumruk kadar veya daha büyük.</li>
<li><b>Gri gölge:</b> bulutun bazı kısımları, özellikle her topağın ortası, daha koyu gridir.</li>
<li><b>Düz tepeli katman:</b> cumulus'un aksine öğeler kule gibi yükselmez; bulut tepelerinin hepsi aşağı yukarı aynı yüksekliktedir.</li>
<li><b>Boşluklar:</b> rulolar arasından mavi gökyüzü veya güneş ışınları sızabilir.</li>
</ul>
<h2>Türler ve çeşitler</h2>
<p><b>Stratocumulus stratiformis</b> geniş bir örtüdür. <b>Lenticularis</b>, tepelerin yakınındaki dalgalı havada pürüzsüz mercek biçimleri oluşturur. <b>Castellanus</b> küçük kuleler gösterir ve cumulus'a dönüşebilir. <b>Volutus</b> uzun, alçak, yatay bir rulo buluttur. Çeşitler arasında <b>opacus</b> (kalın, güneşi gizler), <b>translucidus</b> (ince), <b>perlucidus</b> (boşluklu), <b>undulatus</b> ve <b>radiatus</b> bulunur. Bu sitedeki örnekler arasında uygulamadan gerçek bir Stratocumulus sonucu da var.</p>
<h2>Nasıl oluşur?</h2>
<p>Stratocumulus çoğu zaman nemli bir hava katmanı bir sıcaklık inversiyonunun, yani sıcaklığın yükseklikle arttığı ve havanın daha fazla yükselmesini durduran bir katmanın altında kaldığında oluşur. İnversiyonun altındaki hafif karışma topaklı deseni yaratır. Ayrıca akşamları cumulus bulutları yayıldığında ya da stratus gün içinde yükselip dağıldığında da oluşur. Subtropikal okyanusların bazı bölümlerini dev stratocumulus örtüleri kaplar; bunlar güneş ışığını yansıtarak gezegenin serinlemesine yardımcı olur.</p>
<h2>Stratocumulus ve hava durumu</h2>
<p>Stratocumulus genellikle <b>kuru ama gri</b> hava demektir. Sonbahar ve kışın yüksek basınç altında günlerce sürebilir; bu duruma bazen "antisiklonik kasvet" denir. Kalınsa hafif çisenti, hafif yağmur veya kar serpintisi verebilir. Bir yaz gününde ayrı cumulus'lara bölünen stratocumulus havanın ısınıp karıştığını düşündürür. Tek başına bir fırtına bulutu değildir.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<ul>
<li><b>Altocumulus</b> benzer görünür ama daha yüksektir ve öğeleri daha küçüktür (yaklaşık bir ila üç parmak).</li>
<li><b>Cumulus</b> bulutları birbirinden ayrıdır; tabanları düz, tepeleri kubbeli ve büyüyendir.</li>
<li><b>Stratus</b> topaksız, tekdüze gri bir katmandır.</li>
<li><b>Nimbostratus</b> daha koyu ve özelliksizdir, sürekli yağmur getirir.</li>
</ul>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Stratocumulus neredeyse her yerde ve her mevsimde görülebilir. Özellikle okyanuslar ve kıyılar üzerinde, kışın yüksek basınç altında ve akşamları gündüz oluşan cumulus'lar yayılıp yassılaştığında yaygındır.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Stratocumulus en güzel, güneş araya girip bulut boşluklarından yayılan ışık hüzmeleri, yani krepüsküler ışınlar oluşturduğunda görünür. Alçak güneş ruloların kabartmasını ortaya çıkarır. Stratocumulus mu altocumulus mu olduğundan emin değil misin? Cloud Identifier'da bir fotoğraf çek ve farkı sohbette sor.</p>""",
     faq=[("Stratocumulus bulutları yağmur getirir mi?", "Genellikle hayır. Kalın stratocumulus hafif çisenti, hafif yağmur veya kar serpintisi verebilir, ama şiddetli yağış vermez."),
          ("Stratocumulus neden bu kadar yaygın?", "Okyanuslar üzerinde ve yüksek basınç altında sık görülen sıcaklık inversiyonlarının altında kolayca oluşur; bu yüzden dünyanın geniş alanlarını kaplar."),
          ("Stratocumulus'u altocumulus'tan nasıl ayırırım?", "Stratocumulus daha alçaktır ve topakları daha büyük görünür: kol uzunluğunda üç parmaktan geniş. Altocumulus öğeleri daha küçüktür.")],
     related=["altocumulus", "stratus", "cumulus"]),

dict(key="stratus", kind="k1", lang="tr", path="/tr/bulut-turleri/stratus/",
     title="Stratus (Katman Bulutu): Alçak Gri Katman, Çisenti ve Sis",
     desc="Stratus, tepeleri gizleyip çisenti getirebilen alçak, tekdüze gri bir bulut katmanıdır. Stratus nasıl tanınır, sisle ilişkisi nedir ve ne anlama gelir?",
     h1="Stratus (katman bulutu)",
     intro="Stratus, yere yakın, düz, gri ve özelliksiz bir bulut katmanıdır; kasvetli bir sabahta tepeleri ve yüksek binaları gizleyen bulut. Türkçede katman bulutu denir; sis ise aslında yere değen stratus'tur.",
     facts=[("Kısaltma", "St"), ("Yükseklik", "Alçak: taban yere yakın seviyeden yaklaşık 0,5 km'ye (1.500 ft) kadar"),
            ("Yapısı", "Su damlacıkları"), ("Görünüm", "Tekdüze gri katman, bazen yırtık parçalar"),
            ("Yağış", "Çisenti, hafif kar taneleri"), ("Hava", "Kasvetli, nemli; gün ısındıkça çoğu zaman açılır")],
     body="""<h2>Stratus nasıl tanınır?</h2>
<p>Stratus ("katman") ana bulut türlerinin en alçağıdır. Yere çok yakın, oldukça düzgün tabanlı, <b>tekdüze gri bir örtü</b> oluşturur. Şunlara bak:</p>
<ol class="checks">
<li><b>Alçak taban:</b> yüksek binalar, kuleler veya tepeler bulutun içinde kaybolur.</li>
<li><b>Yapı yok:</b> topak, rulo veya boşluk yok, yalnızca düz gri bir katman.</li>
<li><b>Güneşin çevresi:</b> stratus inceyken güneşin çevresi arkasından net görülebilir, ama hale olmaz.</li>
<li><b>Çisenti:</b> yağmur damlaları yerine ince, minicik damlacıklar.</li>
</ol>
<h2>Türler ve çeşitler</h2>
<p><b>Stratus nebulosus</b> pürüzsüz, özelliksiz katmandır. <b>Stratus fractus</b> yırtık parçalardan oluşur; bunlar yağmur bulutlarının altında sürüklendiğinde çoğu zaman "scud" diye anılır. Çeşitleri <b>opacus</b>, <b>translucidus</b> ve <b>undulatus</b>'tur.</p>
<h2>Nasıl oluşur?</h2>
<p>Stratus, yüzeye yakın hava fazla dikey hareket olmadan çiy noktasına kadar soğuduğunda oluşur. Yaygın nedenler şunlardır:</p>
<ul>
<li><b>Sisin yükselmesi:</b> sakin bir sabahta sis alttan ısınır ve bir stratus katmanına yükselir.</li>
<li><b>Adveksiyon:</b> pek çok kıyıda olduğu gibi nemli havanın soğuk bir deniz veya soğuk kara üzerinden akması.</li>
<li><b>Yamaç akışı:</b> nemli havanın bir yamaçtan yavaşça yukarı itilmesi.</li>
<li><b>Yağmurla soğuma:</b> nimbostratus altındaki nemli havada stratus fractus oluşması.</li>
</ul>
<h2>Stratus ve hava durumu</h2>
<p>Stratus <b>gri, nemli ve çoğu zaman serin</b> hava demektir, ama şiddetli yağmur değil. Çisenti, hafif kar taneleri ya da hiçbir şey tipiktir. Sabah stratus'u, güneş yeri ısıttıkça çoğu zaman öğleye doğru veya öğleden sonra erken saatlerde dağılır; önce stratocumulus ya da cumulus'a bölünür. Kıyı stratus'u, özellikle ilkbahar sonu ve yaz başında bütün gün sürebilir. Alçak stratus havacılık için önemlidir, çünkü görüşü ve bulut tavanını çok düşük seviyelere indirebilir.</p>
<h2>Stratus ve sis</h2>
<p>Sis ile stratus aynı tür buluttur. Tek fark tabanın nerede olduğudur: Bulut yere değiyor ve görüş 1 km'nin altına düşüyorsa sistir; taban yerin üzerindeyse stratus'tur. Alçak bulutların içine doğru bir tepeye araba ile çıkarken tependeki stratus'tan etrafını saran sise geçersin.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<ul>
<li><b>Nimbostratus</b> daha koyu ve kalındır, sürekli yağmur ya da kar getirir.</li>
<li><b>Altostratus</b> daha yüksektir, daha uzak görünür ve güneşi bulanık gösterir.</li>
<li><b>Stratocumulus</b>'ta seçilebilen topaklar ve boşluklar vardır.</li>
</ul>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Stratus soğuk denizlere sahip kıyılarda, sisli gecelerden sonra vadilerde ve nemli havaya sahip tepelik bölgelerde yaygındır. Sonbahar ve kış sabahlarında ve ilkbahar sonu ile yaz başında kıyı bölgelerinin "deniz katmanında" sık görülür.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Stratus en çarpıcı halini tepelerin, köprülerin ya da gökdelenlerin çevresini sardığında alır. Katmanın üzerindeki bir tepeden bir "bulut denizi" yakalayabilirsin. Düz gri günlerde siluetlere ve yumuşak ışığa odaklan. Cloud Identifier'daki bir fotoğraf stratus'u altostratus ve nimbostratus'tan ayırır ve neler bekleyebileceğini söyler.</p>""",
     faq=[("Stratus yağmur demek mi?", "Stratus en fazla çisenti verir, gerçek yağmur vermez. Sürekli yağmur daha kalın olan nimbostratus'tan gelir."),
          ("Sis bir stratus bulutu mu?", "Evet. Sis, tabanı yerde olan stratus türü bir buluttur. Sis yükseldiğinde çoğu zaman alçak bir stratus katmanına dönüşür."),
          ("Stratus ne zaman açılır?", "İç kesimlerde sabah stratus'u, yer ısındıkça çoğu zaman öğleye doğru veya öğleden sonra erken saatlerde dağılır. Kıyı stratus'u bütün gün sürebilir.")],
     related=["fog", "nimbostratus", "stratocumulus"]),

dict(key="cumulus", kind="k1", lang="tr", path="/tr/bulut-turleri/cumulus/",
     title="Kümülüs Bulutu (Cumulus): Pamuk Gibi Güzel Hava Bulutları",
     desc="Kümülüs bulutları, düz tabanlı kabarık beyaz bulutlardır. Kümülüs nasıl oluşur, humilis'ten congestus'a türleri neler ve ne zaman fırtınaya dönüşür, öğren.",
     h1="Kümülüs bulutu (cumulus)",
     intro="Cumulus, yani kümülüs ya da küme bulutu, düz gri tabanlı ve karnabahar gibi yuvarlak tepeli klasik kabarık beyaz bulutlardır. Küçükleri güzel hava demektir; uzun boylu ve büyüyenleri ise sağanağa ve oraja dönüşebilir.",
     facts=[("Kısaltma", "Cu"), ("Yükseklik", "Taban alçak, yaklaşık 0,5–2 km (1.500–6.500 ft); tepeler 1 km'den 6 km'nin üzerine"),
            ("Yapısı", "Su damlacıkları (uzun boylu olanların tepesinde buz)"),
            ("Görünüm", "Düz tabanlı, kubbe tepeli, birbirinden ayrı beyaz yığınlar"),
            ("Yağış", "Küçük kümülüsten yok; congestus'tan sağanak"), ("Hava", "Açık; dikey büyüme ilerleyen saatlerde sağanak demek olabilir")],
     body="""<h2>Kümülüs nasıl tanınır?</h2>
<p>Cumulus ("yığın") çocukların çizdiği buluttur. Tümsekler, kubbeler veya kuleler halinde yukarı doğru büyüyen, <b>keskin hatlı, ayrık ve yoğun bir buluttur</b>. Güneşin vurduğu yerler pırıl pırıl beyazdır; <b>tabanı oldukça düz ve daha koyudur</b>. Tipik bir günde bütün tabanlar aşağı yukarı aynı yükseklikte durur; sanki görünmez bir rafın üzerine oturmuş gibi.</p>
<h2>Kümülüs nasıl oluşur?</h2>
<p>Güneş yeri ısıttığında sıcak hava kabarcıkları (termikler) yükselir. Yükseldikçe soğurlar ve belirli bir yükseklikte su buharı damlacıklara yoğunlaşır; düz taban burada oluşur. Yükselme yoğunlaşma seviyesi denen bu yükseklik, sıcaklık ve çiy noktasından tahmin edilebilir; bulut tabanı hesaplama aracını dene. Kümülüs genellikle öğleye doğru belirir, öğleden sonra boyunca büyür ve akşam ısınma durunca dağılır.</p>
<h2>Türler: güzel havadan sağanağa</h2>
<div class="table-scroll"><table>
<tr><th>Tür</th><th>Görünüm</th><th>Hava</th></tr>
<tr><td>Cumulus humilis</td><td>Küçük, basık, boyundan geniş</td><td>Güzel hava</td></tr>
<tr><td>Cumulus mediocris</td><td>Orta boy, eni kadar uzun</td><td>Genellikle açık</td></tr>
<tr><td>Cumulus congestus</td><td>Uzun, karnabahar benzeri kuleler</td><td>Sağanak olabilir; kümülonimbüse dönüşebilir</td></tr>
<tr><td>Cumulus fractus</td><td>Yırtık, parçalanmış kırıntılar</td><td>Oluşan veya dağılan bulut ya da yağmur altında "scud"</td></tr>
</table></div>
<p>Çeşitler arasında <b>radiatus</b> (bulut caddeleri denen sıralar halinde dizilmiş) bulunur. Ek özellikler arasında <b>pileus</b> (hızla büyüyen bir tepenin üstündeki pürüzsüz başlık) ve <b>arcus</b> (kümülüs bir fırtınaya dönüştüğünde tabandaki raf) vardır.</p>
<h2>Kümülüs ve hava durumu</h2>
<p>Güneşli bir günde küçük, dağınık cumulus humilis güzel havanın işaretidir: Hava karışıyordur ama yukarıdaki kararlı bir katman bulutların büyümesini engeller. Asıl önemli olan <b>dikey büyümeyi</b> izlemektir. Öğlene kadar bulutlar eninden uzun hale gelmiş ve sert, keskin, karnabahar gibi tepeler (congestus) oluşturmuşsa sağanaklar gelişebilir. Tepeler lifli görünmeye ve bir örse doğru yayılmaya başlarsa bulut kümülonimbüse dönüşmüştür; gök gürültüsü, şimşek, şiddetli yağmur veya dolu mümkündür. Gök gürültüsü duyduğunda içeri gir.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<ul>
<li><b>Stratocumulus</b> ayrı kubbeler değil, düz tepeli bitişik topaklardan bir katman oluşturur.</li>
<li><b>Altocumulus</b> daha yüksektir ve öğeleri çok daha küçüktür.</li>
<li><b>Cumulonimbus</b>, lifli veya örs biçimli tepesiyle tam bir oraja dönüşmüş bir kümülüstür.</li>
</ul>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Kümülüs en çok ilkbahar ve yazın sıcak, güneşli günlerde kara üzerinde, sıcak denizler üzerinde ise her zaman görülür. Kıyılarda, deniz meltemi sayesinde gündüz plaj açık kalırken kümülüs çoğu zaman iç kesimlerde oluşur.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Koyu mavi gökyüzüne karşı parlak beyaz tepeler için kümülüsü güneş arkanda olacak şekilde çek ya da polarize filtre kullan. Hızlandırılmış çekim, nasıl büyüyüp dağıldıklarını gösterir. Bu sitedeki örnekler arasında Cloud Identifier'dan gerçek bir Cumulus sonucu da var; kendi fotoğrafını çek ve bulutların büyümeye eğilimli görünüp görünmediğini sohbette sor.</p>""",
     faq=[("Kümülüs bulutları ne anlama gelir?", "Küçük, basık kümülüsler güzel hava demektir. Uzun boylu, büyüyen kümülüsler (congestus) sağanak getirebilir ve gün içinde oraja dönüşebilir."),
          ("Kümülüs bulutlarının altı neden düzdür?", "Yükselen hava, bölge genelinde aşağı yukarı aynı yükseklikte yoğunlaşma seviyesine ulaşır; bulut oradan yukarı doğru oluşur ve tabanlar aynı hizaya gelir."),
          ("Kümülüs bulutları ne kadar yüksektir?", "Tabanları genellikle yerden yaklaşık 0,5 ila 2 km yüksektedir; küçükleri birkaç yüz metre kalınlıktadır, congestus ise 6 km veya daha yükseğe ulaşabilir."),
          ("Kümülüs bulutları yağmur yağdırır mı?", "Küçük güzel hava kümülüsleri yağdırmaz. Cumulus congestus sağanak verebilir; kümülonimbüse dönüşen kümülüs ise şiddetli yağmur ve gök gürültüsü getirir.")],
     related=["cumulonimbus", "stratocumulus", "pileus"]),

dict(key="cumulonimbus", kind="k1", lang="tr", path="/tr/bulut-turleri/cumulonimbus/",
     title="Kümülonimbüs (Cumulonimbus): Oraj Bulutu, Örs ve Güvenlik",
     desc="Kümülonimbüs oraj bulutudur: şimşek, şiddetli yağmur, dolu ve sert rüzgâr getiren, örs tepeli dev bir kule. Nasıl tanınır ve nasıl güvende kalırsın, öğren.",
     h1="Kümülonimbüs (cumulonimbus)",
     intro="Cumulonimbus, yani kümülonimbüs, bulutların kralıdır: yere yakın seviyeden troposferin tepesine kadar uzanabilen dev bir kütle. Şimşek ve gök gürültüsü üreten tek buluttur; şiddetli yağmur, dolu ve hasar verici rüzgârlar getirebilir.",
     facts=[("Kısaltma", "Cb"), ("Yükseklik", "Taban alçak (çoğu zaman 0,5–2 km); tepeler genellikle 10–15 km veya daha yüksek"),
            ("Yapısı", "Altta su damlacıkları, üst kısımda buz kristalleri"),
            ("Görünüm", "Dev kule, çoğu zaman düz, yayılan örs biçimli tepe"),
            ("Yağış", "Şiddetli sağanak, dolu, bazen kar veya kar grezili"), ("Hava", "Oraj; sığınacak yer bul")],
     body="""<h2>Kümülonimbüs nasıl tanınır?</h2>
<p>Cumulonimbus ("yığın yağmur bulutu"), tepesi buza dönüşecek kadar uzamış bir kümülüstür. Uzaktan bakınca koyu, çoğu zaman yırtık bir tabanı ve lifli hale gelip yayılan bir üst kısmı olan <b>bulut dağı</b> gibi görünür. Tepe, tropopozdaki kararlı katmana çarptığında meşhur <b>örs</b> biçiminde yassılaşır.</p>
<ol class="checks">
<li><b>Boyut:</b> diğer bulutlardan çok daha uzundur, çoğu zaman gökyüzünün büyük bir kısmını doldurur.</li>
<li><b>Tepe:</b> büyüyen bir kümülüs gibi keskin değil; pürüzsüz, lifli veya örs biçimlidir.</li>
<li><b>Taban:</b> koyudur; çoğu zaman yağmur sütunları, bir raf bulutu veya alçalmış bir bölge görülür.</li>
<li><b>Gök gürültüsü veya şimşek:</b> gök gürültüsü duyuyorsan yakında bir kümülonimbüs var demektir.</li>
</ol>
<h2>Türler ve ek özellikler</h2>
<p><b>Cumulonimbus calvus</b>'un tepesi keskin karnabahar biçimini yeni yeni kaybetmeye başlamıştır. <b>Cumulonimbus capillatus</b>'un tepesi belirgin biçimde lifli ve buzludur, çoğu zaman bir örs (<b>incus</b>) taşır. Pek çok ek özellik kümülonimbüsle bağlantılıdır: <b>mamma</b> (örsün altındaki keseler), <b>arcus</b> (raf bulutu), <b>pileus</b> (başlık), <b>praecipitatio</b> (yağmur sütunları), <b>virga</b>, <b>murus</b> (duvar bulutu) ve <b>tuba</b> (huni bulutu).</p>
<h2>Kümülonimbüs ve hava durumu</h2>
<p>Bir kümülonimbüs, çoğu zaman kısa sürede şunları üretebilir:</p>
<ul>
<li>Şimşek ve gök gürültüsü</li>
<li>Çok şiddetli yağmur ve ani sel</li>
<li>Dolu, bazen iri</li>
<li>Çoğu zaman yağmurdan önce gelen ani, kuvvetli hamleler (çıkış akışı ve ani aşağı akışlar)</li>
<li>Bazı bölgelerde ve koşullarda hortum</li>
</ul>
<p>Tek hücreli bir oraj bir yerde bir saatten kısa sürebilir; organize çok hücreli orajlar, squall hatları ve süper hücreler ise çok daha uzun sürüp geniş alanları kapsayabilir. Oraj gelirken hava genellikle serinler ve rüzgâr hamleli esmeye başlar.</p>
<h2>Güvenlik</h2>
<p>Yaklaşan bir kümülonimbüs görürsen ya da gök gürültüsü duyarsan <b>bir binaya veya kapalı tavanlı bir araca gir</b>. Yıldırım, yağmurun birkaç kilometre önüne düşebilir. Açık arazilerden, tepelerden, sudan ve tek başına duran ağaçlardan uzak dur ve son gök gürültüsünden sonra bir süre bekleyip öyle dışarı çık. Her zaman ulusal meteoroloji servisini ve resmî uyarıları takip et; bir bulut fotoğrafı asla bunların yerini tutmaz.</p>
<h2>Karıştırılabilecek bulutlar</h2>
<ul>
<li><b>Cumulus congestus</b>'un sert, keskin, karnabahar gibi tepeleri vardır. Tepe pürüzsüzleşir veya lifli hale gelirse kümülonimbüstür.</li>
<li><b>Nimbostratus</b> da yağmur yağdırır, ama düz bir katman olarak, düzenli yağışla ve genellikle gök gürültüsü olmadan.</li>
</ul>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Kümülonimbüs en çok yazın kara üzerinde sıcak ve nemli öğleden sonralarında, tropiklerde yıl boyunca ve her mevsimde soğuk cepheler boyunca görülür. En iyi manzara, bütün kuleyi ve örsü görebileceğin 30 ila 100 km uzaklıktan izlenir.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Orajları güvenli bir mesafeden, tercihen oraj senden uzaklaşırken fotoğrafla. Geniş açı örsü yakalar; hızlandırılmış çekim patlayıcı büyümeyi gösterir. Bir fotoğraf için asla kendini tehlikeye atma. Sonrasında Cloud Identifier, fotoğrafının kümülonimbüs mü yoksa uzun bir kümülüs mü olduğunu doğrulayabilir; yakaladığın ayrıntıları da sorabilirsin.</p>""",
     faq=[("Kümülonimbüs bulutu nasıl bir hava getirir?", "Oraj: şimşek, şiddetli yağmur, hamleli rüzgâr ve bazen dolu. Şiddetli orajlar hasar verici rüzgârlar, iri dolu, ani sel veya hortum üretebilir."),
          ("Kümülonimbüs bulutlarının neden örsü olur?", "Yükselen hava tropopoz yakınındaki kararlı bir katmana ulaşır ve daha fazla yükselemez; bu yüzden yanlara yayılarak düz, buzlu bir örs oluşturur."),
          ("Kümülonimbüs bulutları ne kadar uzayabilir?", "Genellikle 10 ila 15 km; güçlü tropikal fırtınalarda yaklaşık 18 km'ye veya daha yükseğe kadar."),
          ("Yıldırım bir orajdan ne kadar uzağa düşebilir?", "Yıldırım, ana orajdan 10 km'nin çok ötesine düşebilir. Gök gürültüsünü duyabiliyorsan çarpılacak kadar yakınsın demektir; sığınacak bir yer bul.")],
     related=["storm-clouds", "shelf-cloud", "mammatus"]),
]

# ---------------------------------------------------------------- k2: özel bulutlar
PAGES += [
dict(key="mammatus", kind="k2", lang="tr", path="/tr/ozel-bulutlar/mammatus/",
     title="Memeli Bulut (Mammatus): Anlamı, Oluşumu ve Tehlikesi",
     desc="Memeli bulut (mammatus), çoğu zaman fırtına örsünün altında sarkan kese gibi şişkinliklerdir. Ne anlama gelir, nasıl oluşur, tehlikeli midir? Hepsi burada.",
     h1="Memeli bulut (mammatus)",
     intro="Mammatus, Türkçede memeli bulut, bir bulutun alt yüzünden ters çevrilmiş yumurta kolisi gibi sarkan yuvarlak keselerdir. Ürkütücü görünür ve çoğunlukla gök gürültülü fırtınaların yakınında çıkar, ama kendisi tehlikeli değildir.",
     facts=[("Resmî adı", "Mamma (tamamlayıcı özellik)"), ("Görüldüğü bulutlar", "Çoğunlukla kümülonimbüs örsleri; ayrıca altocumulus, altostratus, cirrus, stratocumulus"),
            ("Görünüm", "Bulut tabanından aşağı sarkan pürüzsüz, yuvarlak keseler"),
            ("Süre", "Kese alanı genellikle 10–30 dakika"), ("Hava", "Çoğu zaman fırtına sırasında ya da sonrasında")],
     body="""<h2>Memeli bulut nedir?</h2>
<p>Mammatus (resmî adıyla <b>mamma</b>, Latincede "meme" ya da "inek memesi") kendi başına bir bulut türü değildir. WMO sınıflandırmasında bir <b>tamamlayıcı özelliktir</b>: başka bir bulutun alt yüzünde beliren bir desen. Keseler pürüzsüz ya da yumrulu olabilir; birkaç yüz metreden bir kilometreyi aşan genişliğe ulaşır ve gökyüzünün büyük bölümünü kaplayabilir.</p>
<h2>Nasıl tanırsın?</h2>
<ul>
<li>Bulut tabanından <b>aşağı doğru</b> sarkan yuvarlak, sarkık şişkinlikler</li>
<li>Çoğu zaman bir kümülonimbüsün yayılan <b>örsünün</b> altında, fırtına çekirdeğinin önünde ya da arkasında</li>
<li>Alçak güneş yandan aydınlattığında en çarpıcı hâlini alır, turuncu ya da pembe parlar</li>
</ul>
<h2>Memeli bulut nasıl oluşur?</h2>
<p>Bulutların çoğu yükselen havada oluşur. Mammatus ise bulutlu havanın <b>alçaldığı</b> yerde oluşur. Fırtına örsünün altında buz kristalleri ve damlacıklarla yüklü hava, bu parçacıklar alttaki daha kuru havaya buharlaşıp süblimleştikçe soğur. Soğuyan ve ağırlaşan hava cepler hâlinde çöker, bulutu aşağı taşır ve keseleri oluşturur. Bilim insanları buharlaşmayla soğuma, ağır havanın çökmesi ve dalga hareketleri gibi süreçlerin tam payını hâlâ tartışıyor; ama işin özünde alçalan, soğuyan hava var.</p>
<h2>Memeli bulut ne anlama gelir?</h2>
<p>Mammatus kendisi bir fırtına değildir; hortum, dolu ya da şimşek üretmez. Ancak genellikle güçlü gök gürültülü fırtınaların örslerinde oluştuğu için <b>yakınlarda büyük bir fırtına olduğunu ya da olduğunu</b> gösterir. Örs fırtınanın önüne yayıldıkça fırtına gelmeden önce de, fırtına geçtikten sonra da görülebilir. Mammatus görürken batıda kararan bir gökyüzü, gök gürültüsü ya da sert rüzgâr da fark edersen bunu bir fırtına say ve sığınak ara. Fırtına açıkça uzaklaştıysa yalnızca muhteşem bir manzaradır.</p>
<p>Mammatus altostratus, altocumulus, stratocumulus ya da cirrus bulutlarından, hatta zaman zaman volkanik kül bulutlarından da sarkabilir. Bu durumlarda genellikle daha sığdır ve fırtınayla bağlantısı yoktur.</p>
<h2>Memeli bulut tehlikeli mi?</h2>
<p>Keselerin kendisi zararsızdır. Uçaklar için çevresi türbülanslı olabilir; pilotların fırtına örslerinden kaçınmasının bir nedeni de budur. Yerdeki insanlar için risk, bulutun bağlı olduğu fırtınadan gelir. Resmî uyarıları takip et.</p>
<h2>Benzer görünümler</h2>
<ul>
<li><b>Asperitas</b> bulut tabanında dalgalı, karmaşık kıvrımlar oluşturur; ayrı ayrı sarkan keseler değildir.</li>
<li><b>Cumulus fractus ya da parçalı alçak bulutlar</b> bir bulutun altında sürüklenen yırtık parçalardır, ona bağlı pürüzsüz şişkinlikler değil.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>En iyi mammatus fotoğrafları gün batımına yakın, alçak güneş örsün altına sızıp keseleri yandan aydınlattığında çekilir. Geniş açılı bir objektif kullan ve ölçek için manzarayı da kadraja al. Mammatus'un hangi buluttan sarktığını görmek için Cloud Identifier ile fotoğraf çek, fırtına hakkında ne söylediğini de sohbette sor.</p>""",
     faq=[("Memeli bulut ne anlama gelir?", "Genellikle yakınlarda güçlü bir gök gürültülü fırtına olduğunu ya da olduğunu gösterir, çünkü çoğunlukla kümülonimbüs örslerinin altında oluşur. Kendisi bir fırtına değildir."),
          ("Mammatus hortum habercisi midir?", "Hayır. Hortum üreten şiddetli fırtınaların yakınında görülebilir, ama hortuma neden olmaz ve hortumu önceden haber vermez."),
          ("Memeli bulut ne kadar sürer?", "Tek tek keseler dakikalar içinde değişir; bir mammatus alanı genellikle 10 ila 30 dakika sürer.")],
     related=["cumulonimbus", "storm-clouds", "asperitas"]),

dict(key="lenticular", kind="k2", lang="tr", path="/tr/ozel-bulutlar/mercek-bulutu/",
     title="Mercek Bulutu (Lentiküler): Anlamı ve Nasıl Oluşur?",
     desc="Mercek bulutu (lentiküler), dağların yakınında görülen pürüzsüz, UFO biçimli buluttur. Ne anlama gelir, dağ dalgaları onu nasıl oluşturur, neden yerinde durur?",
     h1="Mercek bulutu (lentiküler bulut)",
     intro="Mercek bulutları, çoğu zaman dağların yakınında neredeyse hareketsiz duran pürüzsüz, mercek ya da tabak biçimli bulutlardır. Bazen UFO sanılırlar ve rüzgârdaki görünmez dalgaları ortaya çıkarırlar.",
     facts=[("Resmî adı", "Lenticularis türü (Altocumulus, Cirrocumulus, Stratocumulus)"), ("Yükseklik", "Çoğunlukla orta seviye; alçak ya da yüksek de olabilir"),
            ("Görünüm", "Pürüzsüz mercek, badem ya da tabak biçimi, bazen üst üste"),
            ("Oluştuğu yer", "Tepe ve sıradağların rüzgâraltındaki dağ dalgaları"), ("Hava", "Yukarıda kuvvetli rüzgâr; türbülans; bazen artan nem")],
     body="""<h2>Mercek bulutu nedir?</h2>
<p>WMO sınıflandırmasında lentiküler, lenticularis adlı bir <b>türdür</b>. En çok <b>altocumulus lenticularis</b> (orta seviyedeki klasik "uçan daire") olarak görülür; stratocumulus ve cirrocumulus lenticularis de vardır. Adı, mercek biçimi nedeniyle Latincede mercimek anlamına gelen <i>lenticula</i> sözcüğünden gelir.</p>
<h2>Nasıl tanırsın?</h2>
<ul>
<li>Çok <b>pürüzsüz hatlar</b>, çoğu zaman keskin kenarlar</li>
<li>Mercek, badem, puro ya da tabak biçimleri; bazen tabak yığını gibi <b>üst üste</b></li>
<li>Rüzgâr içlerinden geçerken <b>yerlerinde dururlar</b></li>
<li>Çoğu zaman bir sıradağın rüzgâraltında sıralar hâlinde ya da bir zirvenin üstünde şapka gibi</li>
<li>Kenarlarda yanardöner renkler sık görülür</li>
</ul>
<h2>Mercek bulutu nasıl oluşur?</h2>
<p>Kuvvetli ve düzenli bir rüzgâr bir dağın ya da tepenin üzerinden estiğinde hava yukarı itilir, sonra öbür yamaçta alçalır ve rüzgâraltında, derede bir kayanın arkasındaki dalgacıklar gibi bir dizi dalga oluşturur. Bunlara <b>dağ dalgaları</b> ya da rüzgâraltı dalgaları denir. Nemli hava dalga tepesinde yükseldiği yerde soğur ve yoğuşarak bulut olur; yeniden alçaldığı yerde bulut buharlaşır. Hava hareket etmeye devam eder ama dalga deseni araziye bağlı kalır, bu yüzden bulut yerinde duruyormuş gibi görünür. Farklı yüksekliklerdeki birkaç nemli katman üst üste mercekler oluşturur.</p>
<p>Doğrudan bir zirvenin üzerine oturan buluta <b>şapka bulutu</b> denir; rüzgâraltındaki dalga desenindeki bulutlar ise dalga bulutlarıdır. Güçlü dalgaların altında, daha aşağıda türbülanslı bir <b>rotor</b> bulutu oluşabilir.</p>
<h2>Mercek bulutu ne anlama gelir?</h2>
<p>Mercek bulutları, kendi seviyelerinde yüksek arazinin üzerinden <b>kuvvetli rüzgârların</b> estiğini ve havanın nemli bir katmanla birlikte kararlı olduğunu gösterir. Vadide yerdeki insanlar için genellikle zararsızdırlar, ama şunlara işaret edebilirler:</p>
<ul>
<li>Uçaklar için <b>türbülans</b>, özellikle dalgaların altındaki rotor bölgesinde. Planör pilotları aynı dalgaları tırmanmak için kullanır.</li>
<li>Zirvelerde ve sırtlarda <b>rüzgârlı koşullar</b>; yürüyüşçüler ve dağcılar için önemlidir.</li>
<li>Bazı dağlık bölgelerde bir hava sisteminin önünde artan nem. Kalınlaşan ve alçalan mercek bulutları ileride havanın bozacağını gösterebilir, ama bu bölgeden bölgeye değişir.</li>
</ul>
<h2>Nerede görülür?</h2>
<p>Mercek bulutları büyük dağların ve sıradağların yakınında yaygındır: Rocky Dağları ve Sierra Nevada, And Dağları, Alpler, Yeni Zelanda'nın Güney Alpleri, Fuji ve Rainier gibi volkanlar; rüzgâr kuvvetliyse daha küçük tepelerin rüzgâraltında da görülürler. Yılın her döneminde ortaya çıkabilirler.</p>
<h2>Benzer görünümler</h2>
<ul>
<li><b>Sıradan altocumulus</b> çok sayıda küçük bulutçuktan oluşur ve rüzgârla sürüklenir.</li>
<li><b>Pileus</b>, büyüyen bir kümülüsün tepesindeki pürüzsüz başlıktır; bir dağa bağlı değildir.</li>
<li><b>Uçak izleri</b> uzun, düz çizgilerdir.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>Gün doğumu ve gün batımındaki alçak açılı ışık, pürüzsüz yüzeyleri ve renkleri ortaya çıkarır. Bulutun araziye nasıl bağlı olduğunu göstermek için dağı da kadraja al. Hızlandırılmış çekim, diğer bulutlar hızla geçerken bulutun yerinde durduğunu gösterir. Cloud Identifier bir mercek bulutunu doğrulayıp hangi cinse ait olduğunu söyleyebilir.</p>""",
     faq=[("Mercek bulutu ne anlama gelir?", "Kararlı, nemli bir katmanda tepelerin ya da dağların üzerinden kuvvetli rüzgârların estiğini gösterir. Çoğu zaman yukarıda türbülans ve yüksek arazide rüzgârlı hava demektir."),
          ("Mercek bulutları neden hareket etmez?", "Hava içlerinden akar, ama onları oluşturan dağ dalgası araziye bağlıdır; bu yüzden bulut rüzgârüstü tarafta sürekli oluşur, rüzgâraltı tarafta buharlaşır."),
          ("Mercek bulutları tehlikeli mi?", "Yerde değil; ama uçaklar için türbülansa, sırtlardaki ve zirvelerdeki dağcı ve yürüyüşçüler için kuvvetli rüzgâra işaret ederler.")],
     related=["altocumulus", "pileus", "kelvin-helmholtz"]),

dict(key="shelf-cloud", kind="k2", lang="tr", path="/tr/ozel-bulutlar/raf-bulutu/",
     title="Raf Bulutu: Ne Anlama Gelir, Görünce Ne Yapmalısın?",
     desc="Raf bulutu, gök gürültülü fırtınanın ön kenarındaki alçak, kama biçimli buluttur. Ne anlama gelir, duvar bulutundan farkı nedir, güvenlik için ne yapmalısın?",
     h1="Raf bulutu",
     intro="Raf bulutu, bir gök gürültülü fırtınanın ya da fırtına hattının ön kenarı boyunca uzanan uzun, alçak, kama biçimli buluttur. Hamle cephesini gösterir; kuvvetli rüzgâr ve şiddetli yağmur genellikle dakikalar içinde gelir.",
     facts=[("Resmî adı", "Arcus (tamamlayıcı özellik)"), ("Görüldüğü bulutlar", "Kümülonimbüs, bazen büyük kümülüs"),
            ("Yükseklik", "Alçak, fırtınanın tabanına bağlı"), ("Görünüm", "Koyu, katmanlı, kama ya da raf biçimli şerit"),
            ("Hava", "Ani hamleler, sıcaklık düşüşü, şiddetli yağmur, şimşek")],
     body="""<h2>Raf bulutu nedir?</h2>
<p>WMO sınıflandırmasında raf bulutu, kümülonimbüsün (ve zaman zaman kümülüsün) tamamlayıcı özelliklerinden biri olan <b>arcus</b>'un bir çeşididir. Fırtınadan dışarı hücum eden soğuk havanın, önündeki ılık ve nemli havanın altına girdiği sınır olan <b>hamle cephesi</b> boyunca oluşur. Ilık hava yukarı kaldırılır ve yoğuşarak sana doğru süpürülüyormuş gibi görünen uzun, alçak bir raf oluşturur.</p>
<h2>Nasıl tanırsın?</h2>
<ol class="checks">
<li><b>Konum:</b> fırtınanın ön kenarında, şiddetli yağmurun önünde.</li>
<li><b>Biçim:</b> kama ya da raf; üstü pürüzsüz ya da katmanlı, altı çoğu zaman yırtık ve çalkantılı.</li>
<li><b>Uzunluk:</b> bir fırtına hattı boyunca tüm ufku kaplayabilir.</li>
<li><b>Renk:</b> koyu griden mavimsi siyaha, bazen daha açık renkli, katmanlı bir üst yüzeyle.</li>
</ol>
<h2>Ne anlama gelir?</h2>
<p>Raf bulutu, bir fırtınanın soğuk çıkış akımının sana ulaşmak üzere olduğunu gösterir. Tependen geçerken <b>ani bir rüzgâr hamlesi</b> (bazen hasar verecek kadar kuvvetli), belirgin bir <b>sıcaklık düşüşü</b> ve ardından çoğu zaman şimşekle, bazen dolu ile birlikte <b>şiddetli yağmur</b> bekle. Çarpıcı raf bulutlu fırtına hatları için sık sık şiddetli fırtına uyarıları yayımlanır, çünkü rüzgârları hasar verebilir.</p>
<h2>Güvenlik</h2>
<p>Yaklaşan bir raf bulutu görürsen <b>hemen içeri gir</b> ya da kapalı tavanlı bir araca bin. Uçabilecek eşyaları sabitle, ağaçlardan ve sudan uzaklaş. Yağmurun başlamasını bekleme: en kuvvetli hamleler çoğu zaman tam hamle cephesinde gelir ve şimşek yağmurdan önce çakabilir. Meteoroloji Genel Müdürlüğü'nün ve resmî kurumların uyarılarını takip et.</p>
<h2>Raf bulutu ile duvar bulutu farkı</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Raf bulutu</th><th>Duvar bulutu</th></tr>
<tr><td>Konum</td><td>Fırtınanın ön kenarı</td><td>Ana yükselici akımın altında, genellikle yağış alanının arka tarafına doğru</td></tr>
<tr><td>Hava hareketi</td><td>Çıkış akımı: fırtınadan dışarı akan hava</td><td>Giriş akımı: fırtınaya akan hava</td></tr>
<tr><td>Biçim</td><td>Uzun, kama biçimli, eğimli</td><td>Tabanın altında tek başına, alçalmış bir blok</td></tr>
<tr><td>Dönme</td><td>Genellikle kalıcı dönme yok</td><td>Dönebilir; hortumdan önce görülebilir</td></tr>
</table></div>
<p>Dönen bir duvar bulutu, hortum üretebilecek bir süper hücrenin işaretidir; raf bulutu genellikle öyle değildir, ama ikisi de tehlikeli fırtınalara aittir.</p>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Raf bulutları en çok sıcak mevsimdeki gök gürültülü fırtınalarda ve fırtına hatlarında, çoğu zaman soğuk cepheler boyunca görülür; ama güçlü çıkış akımı üreten her fırtınada oluşabilir. Düz araziler ve kıyılar en net görüntüyü sunar.</p>
<h2>Diğer benzer görünümler</h2>
<ul>
<li><b>Rulo bulutu</b> (volutus), fırtına tabanından ayrı, yatay olarak yuvarlanıyormuş gibi görünen tüp biçimli bir buluttur.</li>
<li><b>Alçak stratocumulus</b> koyu görünebilir, ama bir fırtınaya bağlı değildir ve gök gürültüsü eşlik etmez.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>Raf bulutları en çok fotoğraflanan fırtına özelliklerindendir, ama hızlı hareket ederler. Bir sığınaktan ya da kaçış yolu olan güvenli bir noktadan, geniş açıyla çek ve hamle cephesi gelmeden ayrıl. Sonrasında Cloud Identifier'da bir fotoğraf, gördüğünü doğrulamana ve sohbette daha fazlasını öğrenmene yardım eder.</p>""",
     faq=[("Raf bulutu ne anlama gelir?", "Bir fırtınanın hamle cephesinin yaklaştığını gösterir: ani kuvvetli rüzgâr, sıcaklık düşüşü ve şiddetli yağmur genellikle dakikalar içinde gelir."),
          ("Raf bulutu hortum mudur?", "Hayır. Raf bulutu dönmeyi değil çıkış akımını gösterir. Yine de hasar verici düz rüzgârlarla gelebilir, bu yüzden sığınak ara."),
          ("Raf bulutu ile duvar bulutu arasındaki fark nedir?", "Raf bulutu fırtınanın ön kenarındaki uzun bir kamadır; duvar bulutu ise fırtınanın yükselici akımının altındaki alçalmış, bazen dönen bir bloktur.")],
     related=["cumulonimbus", "storm-clouds", "mammatus"]),

dict(key="contrails", kind="k2", lang="tr", path="/tr/ozel-bulutlar/ucak-izleri/",
     title="Uçak İzleri (Kondens İzi): Neden Oluşur, Ne Anlama Gelir?",
     desc="Uçak izleri, soğuk ve nemli havada motor egzozunun oluşturduğu çizgi biçimli bulutlardır. Neden bazıları kaybolur, bazıları yayılır ve hava hakkında ne söyler?",
     h1="Uçak izleri (kondens izleri)",
     intro="Uçak izleri, yani kondens (yoğuşma) izleri, uçakların arkasında oluşan çizgi biçimli bulutlardır. Saniyeler içinde kaybolmaları ya da gökyüzüne yayılmaları, yukarıdaki havanın ne kadar nemli olduğunu söyler.",
     facts=[("Resmî adı", "Cirrus homogenitus (uçak kaynaklı bulut)"), ("Yükseklik", "Seyir seviyesi, genellikle yaklaşık 8–12 km (26.000–40.000 ft)"),
            ("Yapısı", "Buz kristalleri"), ("Görünüm", "Düz beyaz çizgiler, bazen tabakalara yayılır"),
            ("Hava", "Kalıcı, yayılan izler yukarıda nemli hava demektir")],
     body="""<h2>Uçak izleri nedir?</h2>
<p>Uçak motorları yakıt yakar ve su buharı ile çok küçük parçacıklar içeren sıcak, nemli bir egzoz çıkarır. Seyir yüksekliğinde hava son derece soğuktur, çoğu zaman yaklaşık −40 °C'nin altındadır; bu yüzden su buharı hızla yoğuşur ve parçacıkların üzerinde donarak bir buz kristali izi oluşturur. WMO Uluslararası Bulut Atlası'nın 2017 baskısı bunları insan etkinliğiyle oluşan bulutlar olan <b>homogenitus</b> bulutları olarak sınıflandırır; kalıcı bir uçak izi cirrus homogenitus'tur.</p>
<h2>Neden bazı izler kaybolur, bazıları kalır?</h2>
<ul>
<li><b>Kısa ömürlü izler</b> saniyeler ya da bir dakika içinde kaybolur. Çevredeki hava kurudur, buz kristalleri hızla süblimleşir.</li>
<li><b>Kalıcı izler</b> dakikalarca, hatta saatlerce sürer. Hava buza göre doymaya yakındır, kristaller hayatta kalır.</li>
<li><b>Yayılan izler</b> cirrus benzeri tabakalara genişler. Üst hava buzun büyümesine yetecek kadar nemlidir ve rüzgâr kesmesi onları gerer. Artık iz gibi görünmeyen cirrus'a dönüştüklerinde Bulut Atlası bunlara cirrus homomutatus der.</li>
</ul>
<h2>Uçak izleri hava hakkında ne söyler?</h2>
<p>Uçak izleri yukarıdaki nemi görmenin kullanışlı bir yoludur. Uçaklar uzun süre kalan, yayılan izler bırakıyorsa üst atmosfer nemlidir; bu, bir cephe sistemi yaklaşırken olabilir. İzler hızla kayboluyorsa üst hava kurudur, bu da çoğu zaman yerleşik havayla birlikte görülür. Bu yalnızca bir ipucudur: yağmurun gelip gelmeyeceği ve zamanlaması tek bir gözlemden çok daha fazlasına bağlıdır.</p>
<h2>Uçak izlerini nasıl tanırsın?</h2>
<ol class="checks">
<li><b>Düz çizgiler,</b> yoğun uçuş rotalarının yakınında çoğu zaman birbirini ızgara gibi keser.</li>
<li>Ön ucunda <b>bir uçak</b> ya da hiçlikten başlayıp aniden biten bir iz.</li>
<li>Motorların hemen arkasında, egzozun yoğuşacak kadar soğumadığı <b>boşluklar</b>.</li>
<li><b>Sonraki aşamalarda</b> iz dağılırken boyunca küçük topaklar ya da "halkalar" görülebilir.</li>
</ol>
<h2>Dağılma izleri ve diğer etkiler</h2>
<p>Bazen ince bir bulut katmanından geçen bir uçak, iz yerine <b>açık bir kanal</b> bırakır; buna dağılma izi (distrail) denir. Aşırı soğumuş bir bulutun içinden tırmanan ya da alçalan uçaklar bulutu delebilir; bu da bir düşme çizgisi deliği ya da "delik bulut" oluşturabilir.</p>
<h2>Uçak izleri ve iklim</h2>
<p>Kalıcı uçak izleri ve iz kaynaklı cirrus, özellikle geceleri dışarı giden ısının bir kısmını hapseder ve araştırmacılar bunları havacılığın iklim etkisinin bir parçası olarak inceler. Bazı havayolları ve hava trafik projeleri, kalıcı izlerin oluştuğu nemli katmanlardan kaçınan rotaları test ediyor.</p>
<h2>Benzer görünümler</h2>
<ul>
<li><b>Doğal cirrus</b> kusursuz düz çizgiler değil, çizgiler ve kancalar oluşturur; uçuş rotalarını izlemez.</li>
<li><b>Cirrostratus</b> düzgün bir örtüdür; eski, yayılmış izler onunla karışabilir.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>Batan güneşin aydınlattığı izler, yer çoktan kararmışken altın ve pembe renge bürünür. Uzun bir objektif uçağın kendisini de yakalayabilir. Bir çizginin uçak izi mi yoksa doğal cirrus mu olduğundan emin değilsen fotoğrafını Cloud Identifier'a sor.</p>""",
     faq=[("Neden bazı uçaklar iz bırakır, bazıları bırakmaz?", "Uçağın içinden geçtiği havaya bağlıdır. Çok soğuk ve nemli havada egzoz kalıcı buz bulutları oluşturur; kuru havada ise iz saniyeler içinde buharlaşır."),
          ("Uçak izleri yağmur geleceğini mi gösterir?", "Uzun süre kalan, yayılan izler üst havanın nemli olduğunu gösterir; bu bir cephenin önünde olabilir. Zayıf bir ipucudur, hava tahmini değildir."),
          ("Uçak izleri bulut mudur?", "Evet. Uçakların oluşturduğu buz bulutlarıdır. WMO bunları insan etkinliğiyle oluşan homogenitus bulutları olarak sınıflandırır.")],
     related=["cirrus", "cirrostratus", "clouds-and-weather-forecast"]),

dict(key="fog", kind="k2", lang="tr", path="/tr/ozel-bulutlar/sis/",
     title="Sis: Sis Türleri, Nasıl Oluşur ve Ne Zaman Dağılır?",
     desc="Sis, yere değen bir buluttur. Radyasyon, adveksiyon, yamaç ve buhar sisi gibi türlerini, nasıl oluştuklarını, ne zaman dağıldığını ve sürüş güvenliğini öğren.",
     h1="Sis",
     intro="Sis, yere değen bir buluttur: havada asılı duran ve görüşü 1 km'nin altına düşüren çok küçük su damlacıkları. Yüzeye yakın hava çiy noktasına kadar soğuduğunda ya da yeterince nem kazandığında oluşur.",
     facts=[("Resmî tanım", "Asılı damlacıklar nedeniyle görüş 1 km'nin altında"), ("Bulut türü", "Yer seviyesinde stratus"),
            ("Pus", "Aynısı, ama görüş 1 km veya daha fazla"), ("Sık görüldüğü zaman", "Açık, rüzgârsız geceler ve sabah erken saatler; soğuk denizler"),
            ("Hava", "Durgun, nemli; çoğu zaman öğleye doğru dağılır")],
     body="""<h2>Sis nedir?</h2>
<p>Sis, bir stratus bulutuyla aynı küçük damlacıklardan oluşur. Tek fark, tabanının yerde olmasıdır. Meteorologlar görüş 1 km'nin altındaysa buna <b>sis</b>, hava damlacıklarla bulanık ama görüş 1 km veya daha fazlaysa <b>pus</b> der. Sis, hava çiy noktasına kadar soğuduğunda ya da doyana kadar nem eklendiğinde oluşur.</p>
<h2>Sis türleri</h2>
<div class="table-scroll"><table>
<tr><th>Tür</th><th>Nasıl oluşur</th><th>Tipik yer ve zaman</th></tr>
<tr><td>Radyasyon sisi</td><td>Açık, rüzgârsız bir gecede zemin ısı kaybeder ve üstündeki havayı soğutur</td><td>Vadiler ve çukur alanlar, sonbahar ve kış sabahları</td></tr>
<tr><td>Adveksiyon sisi</td><td>Ilık, nemli hava soğuk bir yüzeyin üzerine akar</td><td>Soğuk akıntılı kıyılar, soğuk denizler, karla kaplı zemin</td></tr>
<tr><td>Yamaç sisi</td><td>Nemli hava bir yamaçtan yukarı itilir ve yükseldikçe soğur</td><td>Dağ eteği ve dağ yamaçları</td></tr>
<tr><td>Buhar (buharlaşma) sisi</td><td>Soğuk hava çok daha sıcak bir suyun üzerinden geçer</td><td>Soğuk sabahlarda göller ve nehirler, "deniz dumanı"</td></tr>
<tr><td>Cephe sisi</td><td>Yağmur soğuk havanın içine düşer ve onu doyurur</td><td>Sıcak cephelerin önünde</td></tr>
<tr><td>Donan sis</td><td>0 °C'nin altındaki sis damlacıkları temas edince donar</td><td>Kış; ağaçlarda ve yüzeylerde kırağı oluşturur</td></tr>
</table></div>
<h2>Sis ne zaman dağılır?</h2>
<p>Radyasyon sisi genellikle güneş zemini ısıttıkça <b>sabah içinde dağılır</b>: sis kenarlardan incelir, alçak bir stratus katmanına yükselir, sonra stratocumulus ya da kümülüse bölünür. Kışın, zayıf güneş ve güçlü bir enversiyon altında sis bütün gün sürebilir. Adveksiyon sisi rüzgâra ve deniz sıcaklığına bağlıdır; bu yüzden kıyı sisi günlerce kalabilir ya da deniz meltemiyle gelip gidebilir.</p>
<h2>Sis hava hakkında ne söyler?</h2>
<p>Radyasyon sisi açık gökyüzü ve hafif rüzgâr altında oluşur, bu da genellikle yüksek basınç demektir; sis dağıldıktan sonra gün çoğu zaman güzel geçer. Öte yandan yağmur ya da çiseleme ile gelen sis büyük olasılıkla bir cepheyle bağlantılıdır. Bunlar ipucudur, hava tahmini değil.</p>
<h2>Güvenlik</h2>
<p>Sis yollarda, denizde ve havada gerçek bir tehlikedir. Siste araç kullanırken yavaşla, kısa farları ve izin verilen yerlerde sis farlarını kullan, takip mesafeni artır ve ani frenden kaçın. Donan sis yolları buzlandırabilir. Resmî sis uyarılarını ve trafik bilgilerini takip et.</p>
<h2>Benzer görünümler</h2>
<ul>
<li><b>Kuru pus</b> toz ya da kirlilik gibi kuru parçacıklardan kaynaklanır; hava nemli değildir ve gökyüzü kahverengimsi ya da mavimsi görünür.</li>
<li><b>Alçak stratus</b> aynı buluttur, ama tabanı yerin üzerindedir.</li>
<li><b>Duman</b> kokar ve çoğu zaman sarımsı ya da kahverengi bir tonu vardır.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>Sis en atmosferik fotoğraflardan bazılarını sağlar. Erken çek; bir "sis denizi" yakalamak için vadinin yukarısından ya da ağaçların arasından süzülen ışık huzmeleri için sisin içinden. Sisin beyaz kalması için pozu makinenin önerdiğinden biraz daha parlak ayarla. Cloud Identifier'daki bir fotoğraf sisi alçak stratustan ayırabilir ve nasıl oluştuğunu açıklayabilir.</p>""",
     faq=[("Sis ile pus arasındaki fark nedir?", "İkisi de havada asılı su damlacıklarıdır. Görüş 1 km'nin altındaysa sis, 1 km veya daha fazlaysa pus denir."),
          ("Sis bir bulut mudur?", "Evet. Sis, tabanı yerde olan stratus tipi bir buluttur."),
          ("Sis neden geceleri oluşur?", "Açık, rüzgârsız gecelerde zemin ısı kaybeder ve hemen üstündeki havayı soğutur. Hava çiy noktasına kadar soğuyunca damlacıklar yoğuşur ve sis oluşur."),
          ("Sabah sisi ne zaman dağılır?", "Genellikle güneş zemini ısıttıkça öğleye doğru. Kışın güçlü bir enversiyon altında bütün gün sürebilir.")],
     related=["stratus", "stratocumulus", "clouds-and-weather-forecast"]),

dict(key="noctilucent", kind="k2", lang="tr", path="/tr/ozel-bulutlar/gece-parlayan-bulutlar/",
     title="Gece Parlayan Bulutlar: Ne Zaman ve Nerede Görülür?",
     desc="Gece parlayan bulutlar (noctilucent), yaz gecelerinde mavi parlayan en yüksek bulutlardır. Ne olduklarını, ne zaman görüldüklerini ve çekim ipuçlarını öğren.",
     h1="Gece parlayan bulutlar (noctilucent)",
     intro="Gece parlayan bulutlar (noctilucent), Dünya atmosferinin yaklaşık 80 km yükseklikteki en yüksek bulutlarıdır. Yaz gecelerinde, güneş battıktan çok sonra alacakaranlık gökyüzünde gümüşi mavi parlarlar.",
     facts=[("Diğer adı", "Kutupsal mezosfer bulutları"), ("Yükseklik", "Yaklaşık 76–85 km, mezosferde"),
            ("Yapısı", "Çok küçük buz kristalleri"), ("Görünüm", "Alacakaranlıkta elektrik mavisi ya da gümüşi tüyler, şeritler ve dalgalar"),
            ("Mevsim", "Kuzeyde kabaca mayıs sonu–ağustos başı; güneyde kasım sonu–şubat"), ("Enlem", "Çoğunlukla yaklaşık 50–70°")],
     body="""<h2>Gece parlayan bulutlar nedir?</h2>
<p>On ana bulut türünün hepsi, atmosferin en alt katmanı olan ve yaklaşık 12 ila 18 km'ye kadar uzanan troposferde oluşur. Gece parlayan bulutlar farklıdır: yerden yaklaşık 80 km yukarıda, uzayın sınırına yakın <b>mezosferde</b> oluşurlar. Atmosferin en soğuk bölgesinde, yaz sıcaklıklarının yaklaşık −130 °C'nin altına düşebildiği yerde, belki meteor kalıntılarını da içeren toz üzerinde oluşan son derece küçük buz kristallerinden meydana gelirler. Uzaydan bakıldığında bunlara kutupsal mezosfer bulutları denir.</p>
<h2>Neden geceleri parlarlar?</h2>
<p>Gece parlayan bulutlar gündüz görülemeyecek kadar incedir. Gün batımından sonra, güneş ufkun kabaca 6 ila 16 derece altındayken alt atmosfer gölgede kalır, ama bu çok yüksek bulutlar hâlâ güneş ışığı alır. Böylece kararan alacakaranlık gökyüzüne karşı parlarlar. Bu yüzden onları gün batımından sonraki ya da gün doğumundan önceki saatlerde, gökyüzünün kuzey (kuzey yarımkürede) ya da güney (güney yarımkürede) kesiminde görürsün.</p>
<h2>Nasıl tanırsın?</h2>
<ol class="checks">
<li><b>Zaman:</b> derin alacakaranlık, çoğu zaman gün batımından 1–2 saat sonra ya da gün doğumundan önce.</li>
<li><b>Yön:</b> kutup tarafındaki ufkun alçağında, güneşin ufkun altında olduğu yönde.</li>
<li><b>Renk:</b> elektrik mavisi, gümüşi ya da beyaz; ufka yakın yerde bazen altın rengi kenarlarla.</li>
<li><b>Yapı:</b> ince şeritler, balıksırtı desenler, dalgacıklar ve girdaplar.</li>
<li><b>Aydınlanma:</b> alçak bulutlar siluet olarak karanlık görünürken onlar parlak kalır.</li>
</ol>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Kuzey yarımkürede mevsim yaklaşık mayıs sonundan ağustos başına kadar sürer ve yaz gündönümü civarında zirve yapar. Güney yarımkürede yaklaşık kasım sonundan şubata kadar sürer. En iyi enlemler kabaca 50° ile 70° arasıdır: Kanada'nın büyük bölümü, ABD'nin kuzey eyaletleri, Birleşik Krallık, İskandinavya, Kuzey Avrupa ve Rusya ile Güney Amerika'nın en güneyi. Bazı yıllarda daha düşük enlemlerden de gözlem bildirilmiştir. Kutuplara daha yakın yerlerde yaz gökyüzü onların öne çıkması için fazla aydınlıktır.</p>
<h2>Havayı etkiler mi?</h2>
<p>Hayır. Gece parlayan bulutlar hava olaylarının çok üzerindedir ve yağmur ya da fırtına hakkında hiçbir şey söylemez. Bilim insanları onları, üst atmosferdeki sıcaklığa ve su buharına duyarlı oldukları için inceler. Gözlemler, ilk kez 1885'te tanımlandıklarından bu yana daha sık ve daha parlak hâle geldiklerini düşündürüyor; bu, üst atmosferdeki değişikliklerle bağlantılı olabilir ve aktif bir araştırma alanıdır.</p>
<h2>Benzer görünümler</h2>
<ul>
<li><b>Gün batımında cirrus</b> yalnızca gün batımından kısa bir süre sonra aydınlanır ve çok geçmeden grileşir; gece parlayan bulutlar çok daha geç parlar ve mavimsidir.</li>
<li><b>Kutup ışıkları</b> gazın kendisinden, genellikle yeşil ya da kırmızı ışık yayar ve perdeler hâlinde hareket eder; gece parlayan bulutlar ise ince, sabit dokulu yansıyan güneş ışığıdır.</li>
<li><b>Roket egzoz bulutları</b> da alacakaranlıkta parlayabilir, ama genellikle kısa ömürlüdür ve çoğu zaman sarmal biçimlidir.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>Tripod kullan ve birkaç saniyelik pozlar dene; telefonun gece modu da çoğu zaman iyi sonuç verir. Odağı sonsuza ayarla, siluet hâlinde bir ön plan ekle ve kutup tarafındaki ufka doğru çek. Bir bulut gösterisini fotoğraflayıp ne olduğundan emin olamazsan Cloud Identifier, yüksek alacakaranlık cirrus'unu diğer bulutlardan ayırmana yardım eder ve sohbette sorularını yanıtlar.</p>""",
     faq=[("Gece parlayan bulutları ne zaman görebilirim?", "Kuzey yarımkürede yaklaşık mayıs sonundan ağustos başına, güney yarımkürede yaklaşık kasım sonundan şubata kadar; gün batımından sonra ya da gün doğumundan önce, derin alacakaranlıkta."),
          ("Gece parlayan bulutlar ne kadar yüksektedir?", "Yaklaşık 76 ila 85 km, mezosferde; sıradan bulutların hepsinden çok daha yüksekte."),
          ("Gece parlayan bulutlar neden mavidir?", "Ozonun kırmızı ışığın bir kısmını soğurduğu üst atmosferden geçen güneş ışığıyla aydınlanırlar ve çok küçük buz kristalleri ışığı verimli biçimde saçar.")],
     related=["cirrus", "cloud-photography-tips", "cloud-altitude-levels"]),

dict(key="kelvin-helmholtz", kind="k2", lang="tr", path="/tr/ozel-bulutlar/kelvin-helmholtz/",
     title="Kelvin-Helmholtz Bulutları: Kırılan Deniz Dalgası Gibi Bulutlar",
     desc="Kelvin-Helmholtz bulutları gökyüzünde kırılan dalgalara benzer. Rüzgâr kesmesinin onları nasıl oluşturduğunu, ne kadar nadir olduklarını ve anlamlarını öğren.",
     h1="Kelvin-Helmholtz dalga bulutları",
     intro="Kelvin-Helmholtz bulutları, bir bulut katmanının üstü boyunca kıvrılan, sıra sıra kırılan deniz dalgalarına benzer. Kısa ömürlüdürler ve iki hava katmanı arasındaki kuvvetli rüzgâr kesmesini gösterirler.",
     facts=[("Resmî adı", "Fluctus (tamamlayıcı özellik)"), ("Görüldüğü bulutlar", "Cirrus, altocumulus, stratocumulus, stratus, bazen kümülüs"),
            ("Görünüm", "Bulut kenarı boyunca eşit aralıklı, kıvrılan dalgalar ya da tepeler"),
            ("Süre", "Genellikle yalnızca birkaç dakika"), ("Hava", "Kuvvetli rüzgâr kesmesi; yukarıda olası türbülans")],
     body="""<h2>Kelvin-Helmholtz bulutları nedir?</h2>
<p>WMO bu desene <b>fluctus</b> der; 2017 Uluslararası Bulut Atlası'na eklenen bir tamamlayıcı özelliktir. Adını, arkasındaki kararsızlığın fiziğini inceleyen Lord Kelvin ve Hermann von Helmholtz'dan alır. Birçok bulut türünde, en çok da cirrus, altocumulus ve stratocumulus'ta görülebilir.</p>
<h2>Nasıl oluşur?</h2>
<p>Üst üste duran iki hava katmanı farklı hızlarda ya da farklı yönlerde hareket ettiğinde aralarındaki sınır kararsız hâle gelebilir. Daha hızlı üst katman alttaki katmanın üstünü sürükler ve bu yüzey bir dizi kıvrılan dalgaya dönüşür. Sudaki rüzgâr dalgacıklarını ve kıvrılan dalgaları oluşturan süreçle aynıdır. Alt katman bulut içerecek kadar nemliyse dalgalar Kelvin-Helmholtz kabarmaları olarak görünür hâle gelir. Bu kararsızlık için <b>kuvvetli dikey rüzgâr kesmesi</b> ve çok fazla kararlı olmayan bir katman gerekir.</p>
<h2>Nasıl tanırsın?</h2>
<ul>
<li>Hepsi aynı yöne kıvrılan, <b>eşit aralıklı tepeler</b> dizisi</li>
<li>Yandan bakılan kırılan dalgalara ya da bir sıra kancaya benzerler</li>
<li>Genellikle bir bulut katmanının üstünde ya da kenarında</li>
<li>Dakikalar içinde değişip kaybolurlar, bu yüzden hızlı olmalısın</li>
</ul>
<h2>Ne anlama gelir?</h2>
<p>Kelvin-Helmholtz bulutları o seviyede <b>kuvvetli rüzgâr kesmesi</b> olduğunu gösterir. Uçaklar için bu türbülans anlamına gelebilir; aynı süreç açık havada da yaşanır ve pilotların göremediği açık hava türbülansına yol açar. Yerde bulutların kendisi zararsızdır ve güvenilir bir hava tahmini işareti değildir. Çoğu zaman rüzgârlı günlerde, bazen cephelerin yakınında ya da dağlık arazide görülürler.</p>
<h2>Ne kadar nadirdirler?</h2>
<p>Bu kararsızlık atmosferde yaygındır, ama yalnızca doğru bulut katmanı tam doğru seviyede bulunduğunda görünür hâle gelir ve dalgalar birkaç dakika sürer. Bu yüzden net Kelvin-Helmholtz dalgaları seyrek kabul edilir ve gökyüzü gözlemcilerinin gözdesidir. Bir bulut kenarı boyunca birkaç dalgacık gibi daha kusurlu hâlleri, aradığında daha sık görülür.</p>
<h2>Nerede görülür?</h2>
<p>Rüzgârın değiştiği seviyeye yakın bir bulut katmanının olduğu rüzgârlı günlerde bak; örneğin cephelerin yakınında, dağların üzerinde ya da puslu bir katmanın üst kısmına yakın. Her mevsimde ve dünyanın her yerinde ortaya çıkabilirler.</p>
<h2>Benzer görünümler</h2>
<ul>
<li><b>Undulatus</b> bulutları paralel dalgalar ya da dalgacıklar gösterir, ama bunlar kıvrılmaz.</li>
<li><b>Mercek bulutları</b> tek bir yerde duran pürüzsüz merceklerdir.</li>
<li><b>Asperitas</b>, bir bulut katmanının karmaşık, dalgalı alt yüzüdür.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>Katmanlı bulutların olduğu rüzgârlı günlerde makineni hazır tut ve tepelerin oluştuğunu gördüğün anda seri çekim ya da kısa bir video çek. Alçak güneşin yan ışığı dalgalara derinlik verir. Cloud Identifier'daki bir fotoğraf dalgaların hangi buluta ait olduğunu söyleyebilir; fluctus'un ne anlama geldiğini sohbette sorabilirsin.</p>""",
     faq=[("Kelvin-Helmholtz bulutlarına ne sebep olur?", "Kuvvetli rüzgâr kesmesi: daha yavaş bir hava katmanının üzerinden geçen daha hızlı bir katman, alttaki bulutlu katmanın üstünü kıvrılan dalgalara çevirir."),
          ("Kelvin-Helmholtz bulutları tehlikeli mi?", "Yerde değil. Uçaklar için rüzgâr kesmesine ve olası türbülansa işaret ederler."),
          ("Kelvin-Helmholtz dalgaları ne kadar sürer?", "Dağılmadan ya da düzleşmeden önce genellikle yalnızca birkaç dakika.")],
     related=["lenticular", "asperitas", "altocumulus"]),

dict(key="virga", kind="k2", lang="tr", path="/tr/ozel-bulutlar/virga/",
     title="Virga: Yere Hiç Ulaşmayan Yağmur",
     desc="Virga, buluttan düşen ama yere ulaşmadan buharlaşan yağmur ya da kardır. Virganın neye benzediğini, neden oluştuğunu, ne anlama geldiğini ve risklerini öğren.",
     h1="Virga (yere ulaşmayan yağış)",
     intro="Virga, bir bulutun altında sarkan ve yere ulaşmadan buharlaşan yağmur ya da kar çizgileridir. Bulut tabanından sarkan gri ya da beyaz denizanası dokunaçlarına benzer.",
     facts=[("Resmî adı", "Virga (tamamlayıcı özellik)"), ("Görüldüğü bulutlar", "Altocumulus, altostratus, cirrocumulus, stratocumulus, kümülüs, kümülonimbüs, nimbostratus"),
            ("Görünüm", "Tabandan sarkan, yere varmadan silinen çizgiler ya da perdeler"),
            ("Sık görüldüğü yer", "Kurak iklimler, sıcak öğleden sonraları, cephelerin önü"), ("Hava", "Bulutun altında kuru hava; olası sert rüzgâr hamleleri")],
     body="""<h2>Virga nedir?</h2>
<p>Virga (Latincede "çubuk" ya da "çizgi") WMO sınıflandırmasında bir <b>tamamlayıcı özelliktir</b>: bir bulutun tabanından sarkan ama yüzeye ulaşmayan yağış izleri. Yağış gerçektir, ama bulutun altındaki hava o kadar kurudur ki damlalar ya da kar taneleri yolda buharlaşır ya da süblimleşir. Yağış yere ulaştığında bu özelliğe praecipitatio denir.</p>
<h2>Nasıl tanırsın?</h2>
<ol class="checks">
<li><b>Çizgiler:</b> bulut tabanından dikey ya da eğik sarkar.</li>
<li><b>Silinen uçlar:</b> çizgiler incelir ve yere varmadan kaybolur.</li>
<li><b>Kıvrık biçim:</b> rüzgâr yükseklikle değiştiği ve parçacıklar farklı hızlarda düştüğü için çoğu zaman bükülürler.</li>
<li><b>Doku:</b> yağmur virgası gri ve pürüzsüz görünür; kar virgası çoğu zaman daha beyaz ve daha liflidir.</li>
</ol>
<p>Cirrus ya da cirrocumulus'tan sarkan düşme çizgileri, yüksek bulutlardan düşen buz virgasıdır. "Düşme çizgisi deliği" ise aşırı soğumuş bir bulut katmanında buzun oluşup düştüğü bir boşluktur ve çoğu zaman bir uçak tarafından tetiklenir.</p>
<h2>Virga neden oluşur?</h2>
<p>Virga, bulut tabanıyla zemin arasındaki havanın sıcak ve kuru olduğu yerlerde yaygındır: çöllerde ve yarı kurak bölgelerde, bulut tabanının yüksek olduğu sıcak yaz öğleden sonralarında ve sıcak cephelerin önünde, ilk yağış henüz nemlenmemiş havaya düştüğünde. Düşen yağmur buharlaştıkça alttaki havayı nemlendirir; bu yüzden virga çoğu zaman sonunda yere ulaşacak yağmurun ilk aşamasıdır.</p>
<h2>Virga ne anlama gelir?</h2>
<p>Virga, bulutun altındaki havanın kuru olduğu anlamına gelir. Ayrıca şunlara işaret edebilir:</p>
<ul>
<li><b>Sert rüzgâr hamleleri:</b> buharlaşma havayı soğutur, soğuyan hava da hızla alçalabilir. Konvektif bulutlardan düşen virganın altında bu, kuru mikro patlama denen güçlü aşağı akımlar ve ani hamleler oluşturabilir; bunlar havacılık için bilinen bir tehlikedir.</li>
<li><b>Yakında yağmur:</b> virga zamanla alçalıyorsa, alttaki hava nemlendikçe yağmur yere ulaşmaya başlayabilir.</li>
<li><b>Yangın havası:</b> kurak bölgelerde virgalı fırtınalar az yağmurla birlikte şimşek ve sert rüzgâr üretebilir; bu da orman yangınlarını başlatıp yayabilir.</li>
</ul>
<p>Yükselen bulutların altında virga görürsen ani rüzgâr değişikliklerine dikkat et ve resmî uyarıları takip et.</p>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Virga dünyanın her yerinde görülür, ama en çok çöllerde, yüksek platolarda ve kurak iç bölgelerde, bulut tabanının yüksek olduğu sıcak yaz öğleden sonralarında görülür. Daha serin iklimlerde çoğu zaman yaklaşan bir cephenin önündeki altocumulus ve altostratus'tan düşer.</p>
<h2>Benzer görünümler</h2>
<ul>
<li><b>Yağmur sütunları</b> (praecipitatio) yere ulaşır; çoğu zaman manzarayı kararttıklarını görürsün.</li>
<li><b>Mammatus</b> çizgiler değil, yuvarlak keselerdir.</li>
<li><b>Hortum bulutları</b> yumuşak perdeler değil, dönen, sivrilen konilerdir. Emin değilsen sığınak ara.</li>
</ul>
<h2>Fotoğraf ipuçları</h2>
<p>Virga yandan ya da arkadan aydınlatıldığında, özellikle çizgilerin turuncu parladığı gün batımında en belirgindir. Telefoto objektif izleri gökyüzüne karşı öne çıkarır. Cloud Identifier virganın hangi buluttan düştüğünü söyleyebilir.</p>""",
     faq=[("Virga nedir?", "Buluttan düşen ama yere ulaşmadan buharlaşan, bulutun altında sarkan çizgiler olarak görülen yağmur ya da kardır."),
          ("Virga yağmur yağacağı anlamına mı gelir?", "Her zaman değil. Bulutun altında kuru hava olduğunu gösterir. Çizgiler zamanla alçalırsa yağmur yere ulaşmaya başlayabilir."),
          ("Virga tehlikeli mi?", "Olabilir. Buharlaşan yağmur havayı soğutur ve özellikle konvektif bulutların altında ani, güçlü aşağı akımlar ve hamleler oluşturabilir.")],
     related=["altocumulus", "rain-clouds", "mammatus"]),

dict(key="pileus", kind="k2", lang="tr", path="/tr/ozel-bulutlar/pileus/",
     title="Pileus (Başlık Bulutu): Büyüyen Kümülüsün Üstündeki Şapka",
     desc="Pileus, büyüyen kümülüs ya da kümülonimbüsün üstündeki pürüzsüz başlık bulutudur. Nasıl oluşur, fırtına için ne anlama gelir, mercek bulutundan nasıl ayrılır?",
     h1="Pileus (başlık bulutu)",
     intro="Pileus, hızla yükselen bir kümülüs ya da kümülonimbüsün tepesinin hemen üzerinde oluşan küçük, pürüzsüz bir başlık ya da kukuletadır. Güçlü bir yükselici akımın işaretidir ve çoğu zaman yalnızca birkaç dakika sürer.",
     facts=[("Resmî adı", "Pileus (ek bulut)"), ("Görüldüğü bulutlar", "Kümülüs (özellikle congestus) ve kümülonimbüs"),
            ("Görünüm", "Bulut tepesinin üzerinde pürüzsüz, ince başlık ya da kukuleta"), ("Süre", "Dakikalar; büyüyen bulut çoğu zaman onu deler"),
            ("Hava", "Güçlü dikey gelişme; sağanak ya da gök gürültülü fırtına olası")],
     body="""<h2>Pileus nedir?</h2>
<p>Pileus (Latincede "keçe başlık") WMO sınıflandırmasında bir <b>ek buluttur</b>: daha büyük bir "ana" bulutla bağlantılı olarak oluşan küçük bir bulut. Bir kümülüs ya da kümülonimbüsün tepesinin üzerinde ya da ona bağlı ince, pürüzsüz bir başlık veya kukuleta olarak görünür; bazen atkı ya da şapka bulutu da denir.</p>
<h2>Nasıl oluşur?</h2>
<p>Pileus, bir kümülüs kulesi çok hızlı yukarı doğru büyüdüğünde oluşur. Yükselen bulut, üstündeki havayı da yukarı iter. Üstteki bu katman nemli ve doymaya yakınsa, kalkış onu yoğuşacak kadar soğutur ve alttaki kubbenin üzerine örtülmüş ince, pürüzsüz bir bulut oluşur. Çoğu zaman kümülüs yükselmeye devam eder ve pileus'u <b>deler</b>; pileus da kulenin çevresinde bir yaka ya da etek gibi görünür. Birkaç pileus katmanı üst üste dizilebilir.</p>
<h2>Nasıl tanırsın?</h2>
<ul>
<li>Alttaki kümülüsün yumrulu karnabahar dokusunun aksine pürüzsüz ve ipeksi</li>
<li>İnce, çoğu zaman beyaz ya da pastel renklerle yanardöner</li>
<li>Büyüyen bir bulut tepesinin tam üzerinde ya da hemen yukarısında durur</li>
<li>Hızla değişir: birkaç dakika izlersen yutulabilir</li>
</ul>
<h2>Pileus ne anlama gelir?</h2>
<p>Pileus, bir kümülüsün <b>güçlü biçimde</b> büyüdüğünü ve üzerinde nemli hava olduğunu söyler. Bu, kararsız bir atmosferin işaretidir. Alttaki bulut çoğu zaman kümülonimbüse dönüşme yolundaki bir cumulus congestus'tur; bu yüzden yaklaşık bir saat içinde sağanak, gök gürültüsü ve şimşek gelebilir. Dışarıdaysan ve bulutlar büyümeye devam ediyorsa nereye sığınacağını planla, gök gürültüsü duyarsan içeri gir.</p>
<h2>Pileus ile mercek bulutu farkı</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Pileus</th><th>Mercek bulutu</th></tr>
<tr><td>Nedeni</td><td>Büyüyen bir kümülüsün yükselici akımı</td><td>Arazinin üzerinden akan rüzgâr (dağ dalgaları)</td></tr>
<tr><td>Konum</td><td>Konvektif bir bulutun tepesinde</td><td>Dağların üzerinde ya da rüzgâraltında</td></tr>
<tr><td>Ömrü</td><td>Dakikalar</td><td>Saatlerce sürebilir</td></tr>
</table></div>
<p>Bir dağ zirvesine oturan şapka bulutu farklı bir olaydır; büyüyen bir kümülüse değil araziye bağlıdır. Benzer başlıklar volkanik patlama sütunlarının ve büyük yangın dumanlarının (pyrocumulus) üzerinde de oluşur.</p>
<h2>Ne zaman ve nerede görülür?</h2>
<p>Pileus en çok, kümülüsün hızla büyüdüğü ilkbahar ve yazın sıcak, nemli günlerinde görülür. Tropiklerde de sıktır.</p>
<h2>İlgili diğer özellikler</h2>
<p><b>Velum</b>, bir kümülüsün içine doğru büyüdüğü, pileus'tan daha uzun süren geniş, ince bir örtüdür. <b>Pannus</b>, bir bulut tabanının altındaki yırtık parçalardır. Pileus ile birlikte bunlar Uluslararası Bulut Atlası'nın ek bulutlarıdır.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Pileus gelip geçicidir; bir yaz öğleden sonrası kümülüs kulelerinin hızla büyüdüğünü görünce tepeleri izlemeye devam et. Zoom objektif ve hızlandırılmış ya da seri çekim, başlığın oluşmasını ve delinmesini yakalar. Yanardönerlik sık görülür, bu yüzden başlık güneşe yakın olsa bile, doğrudan güneşe bakmadan çek. Cloud Identifier alttaki bulutu doğrulayabilir; başlığı da sohbette sorabilirsin.</p>""",
     faq=[("Pileus bulutu ne anlama gelir?", "Altındaki kümülüsün kararsız bir atmosferde hızla büyüdüğünü gösterir. Ardından sağanak ya da gök gürültülü fırtına gelebilir."),
          ("Pileus ne kadar sürer?", "Genellikle yalnızca birkaç dakika; büyüyen bulut onu delene ya da buharlaşana kadar."),
          ("Pileus bulutları neden çoğu zaman renklidir?", "İncedirler ve güneş ışığını kıran küçük, eşit boyutlu damlacıklardan oluşurlar; bu da yanardöner pastel renkler üretir.")],
     related=["cumulus", "cumulonimbus", "lenticular"]),

dict(key="asperitas", kind="k2", lang="tr", path="/tr/ozel-bulutlar/asperitas/",
     title="Asperitas Bulutu: Dalgalı, Fırtınalı Görünen Bulut",
     desc="Asperitas, alttan bakılan dalgalı bir deniz gibi çarpıcı, dalgalı bir alt yüze sahiptir. Asperitas nedir, Bulut Atlası'na nasıl girdi ve ne anlama gelir? Öğren.",
     h1="Asperitas bulutu",
     intro="Asperitas, alttan bakılan dalgalı bir denize benzeyen, dalgalı ve karmaşık bir alt yüze sahip çarpıcı bir bulut özelliğidir. 2017'de WMO Uluslararası Bulut Atlası'nda resmî olarak tanındı.",
     facts=[("Resmî adı", "Asperitas (tamamlayıcı özellik)"), ("Görüldüğü bulutlar", "Çoğunlukla stratocumulus ve altocumulus"),
            ("Görünüm", "Bulut tabanında karmaşık, dalgalı kıvrımlar"), ("Atlasa eklenişi", "Uluslararası Bulut Atlası'nın 2017 baskısı"),
            ("Hava", "Çoğu zaman konvektif havanın yakınında; kendisi genellikle şiddetli hava getirmez")],
     body="""<h2>Asperitas nedir?</h2>
<p>Asperitas (Latincede "pürüzlülük") bir bulut katmanının, çoğunlukla stratocumulus ve altocumulus'un tabanında görülen bir <b>tamamlayıcı özelliktir</b>. Alt yüzde, undulatus çeşidinin paralel dalgalarından daha karmaşık ve daha düzensiz, belirgin <b>dalga benzeri yapılar</b> bulunur. Aşağıdan bakıldığında, su altından görülen dalgalı bir deniz yüzeyine benzeyebilir.</p>
<h2>Bulut Atlası'na nasıl girdi?</h2>
<p>Asperitas, amatör gökyüzü gözlemcilerinin önerdiği bir bulut özelliğinin nadir örneğidir. Cloud Appreciation Society üyelerinin pek çok ülkeden paylaştığı fotoğraflar, önce "undulatus asperatus" adıyla yayımlanan bir öneriye yol açtı. İncelemenin ardından Dünya Meteoroloji Örgütü onu, Uluslararası Bulut Atlası'nın 2017 baskısına asperitas adlı tamamlayıcı özellik olarak ekledi; bu, onlarca yıldır ilk yeni bulut sınıflandırmasıydı.</p>
<h2>Nasıl tanırsın?</h2>
<ul>
<li>Farklı yönlerde çukurlar ve kabarıklıklarla <b>pürüzlü, dalgalı bir bulut tabanı</b></li>
<li>Güçlü kontrast ve koyu gölgeler; bu yüzden çoğu zaman fırtınalı görünür</li>
<li>Genellikle ayrı yuvarlak keseler değil, kesintisiz bir katman</li>
<li>En iyi, alçak güneşin yan ışığıyla görünür</li>
</ul>
<h2>Nasıl oluşur?</h2>
<p>Asperitas'ın fiziği hâlâ inceleniyor. Öne çıkan fikirler, bir bulut katmanının tabanındaki dalgalarla ilgilidir; bu dalgalar rüzgâr kesmesiyle, yerçekimi dalgalarıyla ya da mammatus'a benzer biçimde buluttan alçalan daha serin havayla oluşuyor olabilir. Çoğu zaman konvektif havanın yakınında, örneğin sabah fırtınaları zayıfladıktan sonra görülür.</p>
<h2>Ne anlama gelir?</h2>
<p>Asperitas tehditkâr görünür, ama genellikle kendi başına şiddetli hava getirmez. Varlığı çalkantılı, belki de kararsız bir atmosfere, bazen konvektif etkinliğin yakınlığına işaret eder. Yükselen bulutlar, gök gürültüsü, sert rüzgâr ya da raf bulutu gibi başka fırtına işaretleri de varsa bunu bir fırtına say ve resmî uyarıları takip et. Yoksa manzaranın tadını çıkar.</p>
<h2>Benzer görünümler</h2>
<div class="table-scroll"><table>
<tr><th>Özellik</th><th>Farkı</th></tr>
<tr><td>Mammatus</td><td>Kesintisiz dalgalar değil, aşağı sarkan ayrı yuvarlak keseler</td></tr>
<tr><td>Undulatus</td><td>Düzenli, paralel dalgalar ya da dalgacıklar</td></tr>
<tr><td>Kelvin-Helmholtz (fluctus)</td><td>Bir bulut kenarı boyunca kıvrılan, kırılan dalgalar</td></tr>
</table></div>
<h2>Asperitas ve güvenlik</h2>
<p>Asperitas çoğu zaman zayıflayan ya da gelişen fırtınaların yakınında görüldüğü için gökyüzünün geri kalanına da göz kulak ol. Bulut tabanı alçalıyorsa, gök gürültüsü duyuluyorsa ya da rüzgâr aniden sertleşiyorsa içeri gir. Hava durgunsa ve gökyüzünün geri kalanı sakinse genellikle yalnızca muhteşem bir bulut katmanıdır; yine de uzun süre dışarıda kalacaksan resmî tahminlere bak.</p>
<h2>Nerede ve ne zaman görülür?</h2>
<p>Asperitas her kıtada fotoğraflandı. Seyrek görülür ve çoğu zaman geniş ufuklu düz arazilerde gözlendiği için ovalar ve açık kırsal alanlar, özellikle kararsız yaz günlerinde, bakmak için iyi yerlerdir.</p>
<h2>Fotoğraf ipuçları</h2>
<p>Doğrudan yukarı çevrilmiş geniş açılı bir objektif yapıyı en iyi gösterir. Pozu bulutlara göre ayarla ve dokuyu vurgulamak için siyah beyaza çevirmeyi düşün. Asperitas olduğunu düşündüğün bir şey yakalarsan Cloud Identifier ait olduğu bulut katmanını adlandırabilir; özellik hakkında sohbette ek sorular sorabilirsin.</p>""",
     faq=[("Asperitas bulutu ne anlama gelir?", "Çoğu zaman konvektif havanın yakınında çalkantılı bir bulut katmanını gösterir. Fırtınalı görünse de kendi başına genellikle şiddetli hava getirmez."),
          ("Asperitas ne zaman tanındı?", "Amatör bulut gözlemcilerinin fotoğraflarına dayanan bir önerinin ardından, 2017'de WMO Uluslararası Bulut Atlası'na tamamlayıcı özellik olarak eklendi."),
          ("Asperitas'ın mammatus'tan farkı nedir?", "Mammatus bir buluttan aşağı sarkan ayrı yuvarlak keselerdir; asperitas ise kesintisiz, dalgalı ve karmaşık bir bulut tabanıdır.")],
     related=["mammatus", "kelvin-helmholtz", "stratocumulus"]),
]

# ---------------------------------------------------------------- k3: rehberler
PAGES += [
dict(key="how-to-identify-clouds", kind="k3", lang="tr", path="/tr/rehber/bulutlar-nasil-tanimlanir/",
     title="Bulutlar Nasıl Tanımlanır? Adım Adım Basit Yöntem",
     desc="Bulutları dört adımda tanı: yükseklik, şekil, kalınlık ve yağış. 10 bulut türünü adlandırmak için basit yöntem, boyut testleri ve sık yapılan hatalar.",
     h1="Bulutlar nasıl tanımlanır?",
     intro="Hangi ipuçlarının önemli olduğunu bildiğinde bulutları tanımak sandığından kolaydır. Bu adım adım yöntemle on ana bulut türünden herhangi birini bir dakikadan kısa sürede adlandırabilirsin.",
     facts=[],
     body="""<h2>Dört soru</h2>
<p>WMO Uluslararası Bulut Atlası'ndaki her bulut adı iki şeyi anlatır: bulutun <b>ne kadar yüksekte</b> olduğunu ve <b>hangi şekle</b> sahip olduğunu. Buna bulutun ne kadar kalın olduğunu ve ondan bir şey düşüp düşmediğini de eklersen, neredeyse her bulutu tanıyabilirsin.</p>
<ol class="checks">
<li><b>Ne kadar yüksekte?</b> Yüksek (cirro-), orta (alto-) ya da alçak.</li>
<li><b>Şekli ne?</b> Yığınlar (cumulus), katmanlar (stratus) ya da çizgiler (cirrus).</li>
<li><b>Ne kadar kalın?</b> Güneş içinden parlıyor mu, sönükleşiyor mu, yoksa tamamen gizleniyor mu?</li>
<li><b>Bir şey düşüyor mu?</b> Hiçbir şey, çisenti, sürekli yağmur ya da kuvvetli sağanak.</li>
</ol>
<h2>1. adım: Yüksekliği tahmin et</h2>
<p>Yükseklik, gözle değerlendirmesi en zor ipucudur. Şu ipuçlarından yararlan:</p>
<ul>
<li><b>Yüksek bulutlar</b> (orta enlemlerde kabaca 5–13 km) ince, beyaz ve buzdan oluşur. Lifli ya da ipeksi görünürler, asla koyu gri değildirler.</li>
<li><b>Orta bulutlar</b> (kabaca 2–7 km) gri ya da beyazdır ve tepelerin zirvelerinden daha uzakta görünür.</li>
<li><b>Alçak bulutlar</b> (yaklaşık 2 km'nin altı) yakın görünür, tepelerin ya da yüksek binaların üstünü saklayabilir ve çoğu zaman hızlı hareket eder.</li>
</ul>
<p><b>Kol boyu testi</b> parça parça bulutlarda işe yarar: kolunu uzat ve tek bir bulutçuğu parmaklarınla karşılaştır. Serçe parmağından küçükse genellikle cirrocumulus (yüksek), bir ila üç parmak genişliğindeyse altocumulus (orta), daha büyükse stratocumulus (alçak) olur.</p>
<h2>2. adım: Şekle bak</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Yığınlar</th><th>Katmanlar</th><th>Çizgiler/parçalar</th></tr>
<tr><td>Yüksek</td><td>Cirrocumulus (minik taneler)</td><td>Cirrostratus</td><td>Cirrus</td></tr>
<tr><td>Orta</td><td>Altocumulus</td><td>Altostratus</td><td></td></tr>
<tr><td>Alçak</td><td>Stratocumulus</td><td>Stratus, nimbostratus</td><td></td></tr>
<tr><td>Dikey</td><td>Cumulus, cumulonimbus</td><td></td><td></td></tr>
</table></div>
<h2>3. adım: Güneşi kontrol et</h2>
<ul>
<li>Güneş keskin, gölgeler belirgin, belki etrafında hale var: <b>cirrostratus</b>.</li>
<li>Güneş buzlu camın ardındaymış gibi bulanık: <b>altostratus</b>.</li>
<li>Güneş tamamen gizli, gökyüzü koyu gri: <b>nimbostratus</b> ya da kalın stratus.</li>
</ul>
<h2>4. adım: Yağışa dikkat et</h2>
<ul>
<li>Çisenti: <b>stratus</b>.</li>
<li>Saatlerce süren sürekli yağmur ya da kar: <b>nimbostratus</b>.</li>
<li>Kuvvetli, kısa sağanaklar, dolu, gök gürültüsü: <b>cumulonimbus</b>.</li>
<li>Yere ulaşmadan kaybolan çizgiler: orta ya da yüksek bir buluttan düşen <b>virga</b>.</li>
</ul>
<h2>Sık yapılan hatalar</h2>
<ul>
<li><b>Her kabarık buluta cumulus demek.</b> Topaklar bir katman hâlinde birleşmişse muhtemelen stratocumulus ya da altocumulus'tur.</li>
<li><b>Uçak izlerini cirrus sanmak.</b> Uçak izleri düzdür ve uçuş rotalarını izler.</li>
<li><b>Değişimi göz ardı etmek.</b> Bulutlar değişir. 15 dakika sonra tekrar bak: bir cumulus yükselip congestus kulesine dönüşmüş olabilir.</li>
<li><b>Tek bir ipucuna güvenmek.</b> Güvenilir bir sonuç için yükseklik, şekil ve kalınlığı birlikte değerlendir.</li>
</ul>
<h2>Her seferinde bir katman öğren</h2>
<p>Pratik yapmanın iyi bir yolu üç yüksek bulutla başlamaktır; ince, beyaz ve buzlu oldukları için tanınmaları en kolay olanlar onlardır. Ardından orta bulutları, en son da alçak bulutları ekle. Birkaç hafta düzenli olarak gökyüzüne baktığında çoğu gökyüzünü kolayca okuyabilirsin.</p>
<h2>Araçları kullan</h2>
<p>Beş soruluk hızlı test için bulut bulucuyu dene ya da Cloud Identifier ile bir fotoğraf çek: uygulama bulut türünü söyler, işaret ettiği havayı, yüksekliğini ve özelliklerini açıklar; sohbette ek sorular da sorabilirsin. İkisiyle birlikte pratik yapmak gözünü eğitmenin en hızlı yoludur.</p>""",
     faq=[("Bulutları tanımanın en kolay yolu nedir?", "Dört soru sor: ne kadar yüksekte, şekli ne (yığın, katman ya da çizgi), güneş içinden görünüyor mu ve ondan bir şey düşüyor mu."),
          ("Bir bulutun ne kadar yüksekte olduğunu nasıl anlarım?", "Doku ve boyuta bak. Yüksek bulutlar ince, beyaz ve liflidir. Parça parça bulutlarda tek bir parçayı kol boyu mesafede parmaklarınla karşılaştır: küçük parçalar genellikle daha yüksektedir."),
          ("Bir uygulama bulutu fotoğraftan tanıyabilir mi?", "Evet. Cloud Identifier bulut türünü fotoğraftan söyler; havasını, yüksekliğini ve özelliklerini açıklar. En iyi sonuç için kendi gözleminle birleştir.")],
     related=["cloud-types-chart", "cumulus", "cloud-altitude-levels"]),

dict(key="cloud-types-chart", kind="k3", lang="tr", path="/tr/rehber/bulut-turleri-tablosu/",
     title="Bulut Türleri Tablosu: 10 Bulut, Yükseklik, Şekil ve Hava",
     desc="10 bulut cinsinin tamamını içeren bulut türleri tablosu: yükseklik, kısaltma, görünüm, yağış, işaret ettiği hava ve isimlerin ardındaki Latince kökler.",
     h1="Bulut türleri tablosu",
     intro="Bu tablo on ana bulut türünü yan yana koyar: ne kadar yüksekte oluştuklarını, neye benzediklerini ve genellikle nasıl bir hava getirdiklerini. Gökyüzüne bakarken hızlı başvuru kaynağı olarak kullan.",
     facts=[],
     body="""<h2>On bulut cinsi</h2>
<p>Dünya Meteoroloji Örgütü'nün (WMO) Uluslararası Bulut Atlası bulutları on cinse ayırır. Aşağıdaki yükseklikler orta enlemler için tipik değerlerdir; bulutlar tropiklerde daha yüksekte, kutuplara yakın yerlerde daha alçakta oluşur.</p>
<div class="table-scroll"><table>
<tr><th>Bulut</th><th>Kısalt.</th><th>Katman</th><th>Tipik taban</th><th>Görünüm</th><th>Yağış</th></tr>
<tr><td>Cirrus</td><td>Ci</td><td>Yüksek</td><td>5–13 km</td><td>Beyaz lifli çizgiler, kancalar</td><td>Yere ulaşmaz</td></tr>
<tr><td>Cirrocumulus</td><td>Cc</td><td>Yüksek</td><td>5–12 km</td><td>Minik beyaz taneler ya da dalgacıklar</td><td>Yok</td></tr>
<tr><td>Cirrostratus</td><td>Cs</td><td>Yüksek</td><td>5–12 km</td><td>İnce süt beyazı tül, hale</td><td>Yok</td></tr>
<tr><td>Altocumulus</td><td>Ac</td><td>Orta</td><td>2–7 km</td><td>Beyaz-gri yuvarlak parçalar, rulolar</td><td>Nadir; virga</td></tr>
<tr><td>Altostratus</td><td>As</td><td>Orta</td><td>2–7 km</td><td>Gri örtü, soluk güneş</td><td>Hafif yağmur ya da kar</td></tr>
<tr><td>Nimbostratus</td><td>Ns</td><td>Orta/alçak</td><td>Genellikle 2 km'nin altı</td><td>Kalın, koyu gri katman</td><td>Sürekli yağmur ya da kar</td></tr>
<tr><td>Stratocumulus</td><td>Sc</td><td>Alçak</td><td>0,5–2 km</td><td>Katman hâlinde gri-beyaz topaklar ya da rulolar</td><td>Ara sıra hafif çisenti ya da yağmur</td></tr>
<tr><td>Stratus</td><td>St</td><td>Alçak</td><td>Yer seviyesi–0,5 km</td><td>Düz gri katman, tepeleri saklar</td><td>Çisenti</td></tr>
<tr><td>Cumulus</td><td>Cu</td><td>Alçak taban, yukarı büyür</td><td>0,5–2 km</td><td>Düz tabanlı kabarık yığınlar</td><td>Yok ya da sağanak</td></tr>
<tr><td>Cumulonimbus</td><td>Cb</td><td>Alçak taban, çok yüksek</td><td>0,5–2 km</td><td>Dev kule, örs biçimli tepe</td><td>Kuvvetli sağanak, dolu, gök gürültüsü</td></tr>
</table></div>
<h2>Her bulut neye işaret eder</h2>
<div class="table-scroll"><table>
<tr><th>Bulut</th><th>Hava ipucu</th></tr>
<tr><td>Dağınık cirrus</td><td>Şimdilik güzel hava; kalınlaşıp kalınlaşmadığını izle</td></tr>
<tr><td>Haleli cirrostratus</td><td>Yaklaşık bir gün içinde sıcak cephe olasılığı</td></tr>
<tr><td>Altostratus</td><td>Çoğu zaman saatler içinde yağmur ya da kar</td></tr>
<tr><td>Nimbostratus</td><td>Saatlerce süren sürekli yağış</td></tr>
<tr><td>Altocumulus castellanus (sabah)</td><td>Öğleden sonra gök gürültülü fırtına olasılığı</td></tr>
<tr><td>Küçük cumulus</td><td>Güzel hava</td></tr>
<tr><td>Kule gibi yükselen cumulus</td><td>Sağanak olasılığı</td></tr>
<tr><td>Cumulonimbus</td><td>Gök gürültülü fırtına: sığınak ara</td></tr>
<tr><td>Stratus, stratocumulus</td><td>Kapalı, çoğunlukla kuru ya da çisentili</td></tr>
</table></div>
<p>Bunlar genel eğilimlerdir, hava tahmini değildir. Yerel coğrafya ve mevsim önemlidir; tam resmi ulusal meteoroloji servisin (Türkiye'de MGM) verir.</p>
<h2>İsimlerin ardındaki Latince</h2>
<ul>
<li><b>Cirrus</b>: saç kıvrımı, perçem (yüksek, lifli buz bulutu)</li>
<li><b>Cumulus</b>: yığın, küme</li>
<li><b>Stratus</b>: katman, yayılmış</li>
<li><b>Nimbus</b>: yağmur bulutu</li>
<li><b>Alto</b>: <i>altum</i>, yani yüksek sözcüğünden; orta katman için kullanılır</li>
</ul>
<p>Bunları birleştirdiğinde isimler bulutu tarif eder: nimbostratus yağmur katmanıdır, stratocumulus yığınlardan oluşan bir katman, cirrostratus ise yüksek bir örtü.</p>
<h2>On türün ötesinde</h2>
<p>Her cins; <b>türler</b> (lenticularis ya da castellanus gibi şekiller), <b>çeşitler</b> (undulatus ya da translucidus gibi diziliş ve saydamlık), <b>ek özellikler</b> ve <b>yardımcı bulutlar</b> (mamma, virga, arcus ve pileus gibi) ile ayrıntılandırılabilir. Memeli bulut (mammatus), mercek bulutları ve raf bulutları gibi özel bulutlar bu şekilde tanımlanır.</p>
<h2>Başka bulutlara dönüşen bulutlar</h2>
<p>Bulutlar sık sık başka türlere dönüşür ve sınıflandırmada bunu anlatmanın bir yolu vardır: "ana bulut" eki. Örneğin yayılan cumulus'tan oluşan stratocumulus'a stratocumulus cumulogenitus, cumulonimbus örsünden oluşan cirrus'a ise cirrus cumulonimbogenitus denir.</p>
<h2>Tabloyu dışarıda kullan</h2>
<p>Önce katmana, sonra şekle bak, ardından güneşi kontrol et. İki satır da uyuyorsa her bulut rehberindeki fotoğraflara göz at. Ya da Cloud Identifier ile bir fotoğraf çek; uygulama bulut türünü, işaret ettiği havayı, yüksekliğini ve kısa bir açıklamayı verir.</p>""",
     faq=[("Kaç çeşit bulut vardır?", "WMO sınıflandırmasında on ana tür (cins) vardır; bunlar türlere, çeşitlere ve özelliklere ayrılır, böylece pek çok adlandırılmış birleşim ortaya çıkar."),
          ("Hangi bulutlar yağmur getirir?", "Çoğunlukla nimbostratus (sürekli yağmur ya da kar) ve cumulonimbus (kuvvetli sağanak ve gök gürültülü fırtına). Altostratus, stratocumulus, stratus ve cumulus congestus daha hafif yağış verebilir."),
          ("En yüksek bulutlar hangileri?", "Yüksek bulutlar cirrus, cirrocumulus ve cirrostratus'tur. Cumulonimbus tepeleri daha da yükseğe çıkabilir; gece parlayan bulutlar ise hepsinin çok üstünde, yaklaşık 80 km'de oluşur.")],
     related=["how-to-identify-clouds", "cloud-altitude-levels", "cirrus"]),
]
PAGES += [
dict(key="clouds-and-weather-forecast", kind="k3", lang="tr", path="/tr/rehber/bulutlarla-hava-tahmini/",
     title="Bulutlardan Havayı Okumak: Bulutlar Sana Ne Söyler?",
     desc="Bulutlardan hava nasıl okunur: sıcak cephe dizisi, gök gürültülü fırtına işaretleri, güzel hava bulutları, eski hava sözleri ve gökyüzü okumanın sınırları.",
     h1="Bulutlardan havayı okumak",
     intro="Hava uydularından çok önce insanlar önümüzdeki saatleri tahmin etmek için gökyüzünü okurdu. Bulutlar bugün de işe yarar ipuçları verir; yeter ki onları tahmin değil, ipucu olarak gör.",
     facts=[],
     body="""<h2>Tek bir buluta değil, gidişata bak</h2>
<p>Tek bir bulut az şey söyler. Asıl yardımcı olan, gökyüzünün bir saat ya da birkaç saat içinde <b>nasıl değiştiğidir</b>: bulutlar kalınlaşıp alçalıyor mu, yoksa incelip yükseliyor mu? Cumulus'lar yükseliyor mu, yoksa yassı mı kalıyor? Gökyüzüne sabah, öğle ve öğleden sonra bak ve karşılaştır.</p>
<h2>Sıcak cephe dizisi</h2>
<p>Orta enlemlerde birçok yağışlı dönem bir sıcak cepheyle gelir ve önündeki bulut dizisi en güvenilir gökyüzü işaretlerinden biridir:</p>
<ol>
<li><b>Cirrus</b> mavi gökyüzüne yayılır, çoğu zaman 12 ila 24 saat önceden.</li>
<li>Kalınlaşarak <b>cirrostratus</b>'a, yani süt beyazı bir tüle dönüşür; çoğu zaman güneşin ya da ayın etrafında hale görülür.</li>
<li>Tül kalınlaşıp gri <b>altostratus</b> olur; güneş buzlu camın ardındaymış gibi görünür.</li>
<li>Alçak ve koyu <b>nimbostratus</b> gelir; saatlerce sürebilen sürekli yağmur ya da kar başlar.</li>
</ol>
<p>Bu dizi sırasında rüzgâr çoğu zaman saat yönünün tersine döner (kuzey yarımkürede) ve basınç düşer. Her hale yağmura yol açmaz; bazen bulut yeniden incelir.</p>
<h2>Sağanak ve gök gürültülü fırtına işaretleri</h2>
<ul>
<li>Sıcak, nemli bir sabahta <b>altocumulus castellanus ya da floccus</b>: yukarıdaki hava kararsızdır, öğleden sonra gök gürültülü fırtınalar gelişebilir.</li>
<li>Öğleden önce <b>enine değil boyuna büyüyen cumulus</b>, sert karnabahar tepeleriyle: sağanak olasılığı var.</li>
<li><b>Tepelerin lifli hâle gelmesi ya da örs gibi yayılması</b>: bulut artık cumulonimbus'tur. Gök gürültüsü, şimşek, kuvvetli yağmur ya da dolu gelebilir.</li>
<li>Yaklaşan bir <b>raf bulutu</b>: dakikalar içinde kuvvetli hamleler ve sağanak. İçeri gir.</li>
</ul>
<h2>Durgun hava işaretleri</h2>
<ul>
<li>Öğleye doğru beliren ve akşam dağılan küçük, yassı <b>cumulus humilis</b>.</li>
<li>Vadilerde öğleye kadar dağılan sabah <b>sisi</b> ya da stratus; yüksek basıncın tipik işareti.</li>
<li>Hızla kaybolan <b>uçak izleri</b>; üst havanın kuru olduğuna dair bir ipucu.</li>
</ul>
<h2>Eski sözler: doğru mu, yanlış mı?</h2>
<div class="table-scroll"><table>
<tr><th>Söz</th><th>Hüküm</th></tr>
<tr><td>Akşam kızıllığı denizcinin sevinci, sabah kızıllığı denizcinin uyarısı</td><td>Havanın genellikle batıdan doğuya ilerlediği orta enlemlerde kısmen doğru: gün batımında açık bir batı ufku kızıl ışığı geçirir; sabah doğuda kızıl gökyüzü, batıdan gelen bulut anlamına gelebilir.</td></tr>
<tr><td>Kısrak kuyrukları ve uskumru pulları, yüksek gemilere yelken indirtir</td><td>Çoğu zaman doğru: cirrus ve cirrocumulus/altocumulus bir cepheden önce gelebilir.</td></tr>
<tr><td>Ayın etrafında hale, yakında yağmur</td><td>Bazen doğru: hale cirrostratus demektir ve cirrostratus çoğu zaman sıcak cepheden önce gelir.</td></tr>
<tr><td>Bulutlar ne kadar yüksekse hava o kadar güzel</td><td>Kabaca doğru: yüksek tabanlar yere yakın havanın daha kuru olduğunu gösterir.</td></tr>
</table></div>
<h2>Gökyüzü okumanın sınırları</h2>
<p>Bulutlar yalnızca görüş alanındaki havayı, en fazla birkaç düzine kilometreyi gösterir. Ufkun ötesindeki bir fırtına sistemini, ne kadar yağmur yağacağını ya da tam olarak ne zaman yağacağını söyleyemezler. Dağlar, kıyılar ve göller klasik kurallara uymayan yerel bulutlar oluşturur. Tropiklerde de orta enlemlere özgü dizilerin çoğu geçerli değildir. Bir yürüyüşten şiddetli hava olaylarına kadar önemli olan her şey için ulusal meteoroloji servisine (Türkiye'de MGM) bak ve resmî uyarılara uy.</p>
<h2>Pratik</h2>
<p>Küçük bir gökyüzü günlüğü tut: sabahki bulutları ve sonra neler olduğunu not et. Cloud Identifier bu konuda yardımcı olabilir: bir fotoğraf çek, bulut türünü ve işaret ettiği havayı gör, geçmişine kaydet; zamanla kendi bölgenin gökyüzünü öğrenirsin.</p>""",
     faq=[("Bulutlara bakarak hava tahmini yapılabilir mi?", "Önümüzdeki saatler için yaklaşan bir cephe ya da gelişen fırtınalar gibi faydalı ipuçları alabilirsin, ama bulutlar resmî hava tahmininin yerini tutmaz."),
          ("Hangi bulutlar yağmurun geldiğini gösterir?", "Kalınlaşan cirrostratus'un ardından gelen altostratus çoğu zaman saatler içinde yağmur demektir. Hızla yüksek kulelere dönüşen cumulus sağanak ve gök gürültülü fırtına getirebilir."),
          ("'Akşam kızıllığı' sözü doğru mu?", "Havanın genellikle batıdan doğuya ilerlediği orta enlemlerde kısmen doğru. Kural olarak değil, ipucu olarak daha iyi işler.")],
     related=["cirrostratus", "rain-clouds", "storm-clouds"]),

dict(key="rain-clouds", kind="k3", lang="tr", path="/tr/rehber/yagmur-bulutlari/",
     title="Yağmur Bulutları: Hangi Bulutlar Yağmur Getirir?",
     desc="Hangi bulutlar yağmur getirir? Sürekli yağmur için nimbostratus, sağanak için cumulonimbus, ayrıca çisenti ve virga. Yağmurun başlayacağını nasıl anlarsın?",
     h1="Yağmur bulutları",
     intro="Her gri bulut yağmur getirmez, bazı beyaz bulutlar ise getirir. Bu rehber hangi bulutların yağmur yağdırdığını, her birinden nasıl bir yağış beklenebileceğini ve yağmurun başlamak üzere olduğunu nasıl anlayacağını anlatır.",
     facts=[],
     body="""<h2>Neden yalnızca bazı bulutlar yağmur yağdırır?</h2>
<p>Bulut damlacıkları çok küçüktür, çapları kabaca milimetrenin yüzde biri kadardır ve havada asılı kalırlar. Yağmur olarak düşebilmeleri için hacimlerinin yaklaşık bir milyon kat büyümesi gerekir. Bu iki ana yolla olur: kalın ve nemli bulutlarda damlacıkların çarpışıp birleşmesiyle ya da buz kristallerinin aşırı soğumuş damlacıklar pahasına büyüyüp düşmesi ve yolda eriyerek yağmura dönüşmesiyle. İkisi de bol nemli <b>kalın bir bulut</b> ve yeterli zaman ister. Bu yüzden cirrus ya da küçük cumulus gibi ince bulutlar yağmur yağdırmaz, derin bulutlar ise yağdırır.</p>
<h2>Başlıca yağmur bulutları</h2>
<div class="table-scroll"><table>
<tr><th>Bulut</th><th>Yağış türü</th><th>Süre</th></tr>
<tr><td>Nimbostratus</td><td>Sürekli, orta şiddette yağmur ya da kar</td><td>Saatler</td></tr>
<tr><td>Cumulonimbus</td><td>Kuvvetli sağanak, dolu, gök gürültüsü</td><td>Bir noktada dakikalardan yaklaşık bir saate</td></tr>
<tr><td>Cumulus congestus</td><td>Sağanak</td><td>Kısa</td></tr>
<tr><td>Altostratus</td><td>Hafif yağmur ya da kar, çoğu zaman virga</td><td>Değişken</td></tr>
<tr><td>Stratocumulus</td><td>Ara sıra hafif yağmur ya da çisenti</td><td>Kısa aralıklar</td></tr>
<tr><td>Stratus</td><td>Çisenti</td><td>Uzun sürebilir</td></tr>
</table></div>
<h2>Sürekli yağmur ve sağanak</h2>
<p><b>Sürekli yağmur</b>, havanın geniş bir alanda yavaşça yükseldiği yerlerde, örneğin sıcak cephede oluşan katman bulutlarından, özellikle nimbostratus'tan gelir. Gökyüzü tekdüze gridir; yağmur yavaş yavaş başlar ve uzun sürer.</p>
<p><b>Sağanaklar</b>, güçlü yerel yükselici akımlarla oluşan konvektif bulutlardan, yani cumulus congestus ve cumulonimbus'tan gelir. Aniden başlar, çoğu zaman kuvvetlidir ve çabuk diner; aralarda güneşli anlar olur. "Güneşli ve sağanaklı" bir gün çoğu zaman soğuk cepheden sonra gelir.</p>
<h2>Yağmurun başlamak üzere olduğunu gösteren işaretler</h2>
<ol class="checks">
<li><b>Bulut tabanı alçalır ve koyulaşır</b>, güneş tamamen kaybolur.</li>
<li>Uzakta sana doğru ilerleyen <b>yağmur sütunları</b> görünür.</li>
<li><b>Rüzgâr değişir</b>: sağanaktan hemen önce çoğu zaman ani, serin bir hamle gelir.</li>
<li><b>Virga alçalır</b> ve çizgiler sonunda yere ulaşır.</li>
<li>Ana bulutun altında <b>yırtık parçalar</b> (stratus fractus) belirir.</li>
</ol>
<h2>Yağmur bulutları neden koyudur?</h2>
<p>İri damlacıklarla dolu kalın bulutlar güneş ışığının büyük kısmını içinden geçmeden saçar ve soğurur; bu yüzden tabanları aşağıdan koyu gri görünür. Aynı bulut yukarıdan ya da güneş ışığında yandan bakıldığında parlak beyazdır. Koyu bir taban, derin ve nemli bir bulutun iyi bir işaretidir.</p>
<h2>Çisenti, yağmur ve virga</h2>
<ul>
<li><b>Çisenti</b>: yaklaşık 0,5 mm'den küçük çok ince damlalar, genellikle stratus'tan.</li>
<li><b>Yağmur</b>: daha iri damlalar, nimbostratus'tan ya da konvektif bulutlardan.</li>
<li><b>Virga</b>: yere ulaşmadan buharlaşan yağış.</li>
</ul>
<h2>Kuvvetli yağışta güvenlik</h2>
<p>Şiddetli sağanaklar ve yavaş hareket eden gök gürültülü fırtınalar dakikalar içinde ani sele yol açabilir. Sel suyunun içinden asla yürüme ya da araç sürme ve ulusal meteoroloji servisinin resmî uyarılarına uy.</p>
<h2>Gökyüzünü kontrol et</h2>
<p>Tependeki bulutların yağmur getirip getirmeyeceğini merak ediyorsan Cloud Identifier'da bir fotoğraf çek. Uygulama bulut türünü ve genellikle getirdiği havayı söyler; sohbette bu bulutun genellikle yağmur ya da sağanak yağdırıp yağdırmadığını da sorabilirsin.</p>""",
     faq=[("Hangi bulutlar yağmur getirir?", "Başlıca nimbostratus (sürekli yağmur) ve cumulonimbus (kuvvetli sağanak ve gök gürültülü fırtına). Cumulus congestus, altostratus, stratocumulus ve stratus daha hafif yağmur ya da çisenti verebilir."),
          ("Yağmur bulutları neden gridir?", "Kalındırlar ve iri damlacıklarla doludurlar; bu damlacıklar güneş ışığını saçar ve soğurur, bu yüzden tabanları aşağıdan koyu görünür."),
          ("Bir bulutun yağmur yağdıracağını nasıl anlarım?", "Koyu, alçak ve kalınlaşan bir tabana, uzaktaki yağmur sütunlarına, ani serin rüzgâr hamlelerine ve gittikçe alçalan virgaya dikkat et.")],
     related=["nimbostratus", "cumulonimbus", "virga"]),

dict(key="storm-clouds", kind="k3", lang="tr", path="/tr/rehber/firtina-bulutlari/",
     title="Fırtına Bulutları: Gelen Fırtına Nasıl Anlaşılır?",
     desc="Fırtına bulutlarını tanı: kule gibi cumulus, örsler, raf ve duvar bulutları, yeşilimsi gökyüzü. Her işaretin anlamı ve fırtınada güvende kalmanın yolu.",
     h1="Fırtına bulutları",
     intro="Gök gürültülü fırtınalar sıradan cumulus bulutlarından, çoğu zaman bir saat içinde gelişir. Gelişen bir fırtınanın işaretlerini bilmek, güvenli bir yere geçmen için sana zaman kazandırır.",
     facts=[],
     body="""<h2>Gök gürültülü fırtına nasıl gelişir?</h2>
<p>Gök gürültülü fırtınalar üç bileşen ister: <b>nem</b>, <b>kararsız bir atmosfer</b> (yere yakın sıcak, nemli hava ve üstünde daha soğuk hava) ve havayı <b>yükseltecek</b> bir etken; gündüz ısınması, soğuk cephe, deniz meltemi ya da tepeler gibi. Tipik bir fırtına üç evreden geçer:</p>
<ol>
<li><b>Cumulus evresi</b>: cumulus, keskin karnabahar tepeli yüksek bir cumulus congestus'a dönüşür.</li>
<li><b>Olgunluk evresi</b>: tepe donar ve örs gibi yayılır; bulut artık cumulonimbus'tur. Kuvvetli yağmur, şimşek, rüzgâr hamleleri ve bazen dolu görülür.</li>
<li><b>Dağılma evresi</b>: alçalıcı akımlar baskın gelir, yağmur hafifler ve örs uzaklaşır; bazen altında memeli bulutlar (mammatus) görülür.</li>
</ol>
<h2>Gökyüzündeki uyarı işaretleri</h2>
<div class="table-scroll"><table>
<tr><th>Ne görüyorsun</th><th>Ne anlama gelir</th></tr>
<tr><td>Sabah altocumulus castellanus</td><td>Yukarıda kararsız hava; ilerleyen saatlerde fırtına olası</td></tr>
<tr><td>Hızla yükselen cumulus, pileus başlıkları</td><td>Güçlü yükselici akımlar; yakında fırtına oluşabilir</td></tr>
<tr><td>Tepende yayılan örs</td><td>Yakında, belki rüzgârın geldiği yönde bir cumulonimbus var</td></tr>
<tr><td>Ufukta raf bulutu</td><td>Hamle cephesi: dakikalar içinde kuvvetli rüzgâr ve sağanak</td></tr>
<tr><td>Alçalmış, dönen duvar bulutu</td><td>Olası süperhücre; bazı bölgelerde hortum riski</td></tr>
<tr><td>Fırtınanın altında koyu, yeşilimsi renk</td><td>Çoğu zaman çok derin fırtınalarda, bazen dolu ile görülür</td></tr>
<tr><td>Örsün altında memeli bulut</td><td>Yakında güçlü bir fırtına var ya da vardı</td></tr>
</table></div>
<h2>Gök gürültüsü ve şimşek</h2>
<p>Gök gürültüsünü duyabiliyorsan yıldırım çarpabilecek kadar yakınsın demektir; yıldırım fırtınadan 10 km'den çok daha uzağa düşebilir. Şimşekle gök gürültüsü arasındaki saniyeleri say: kilometre için 3'e, mil için 5'e böl. Kısa ve giderek kısalan bir aralık, fırtınanın yakın olduğunu ve yaklaştığını gösterir.</p>
<h2>Ne yapmalısın?</h2>
<ol class="checks">
<li>Sağlam bir binaya ya da camları kapalı, sert tavanlı bir araca <b>gir</b>.</li>
<li>Açık arazilerden, tepe zirvelerinden, sudan, tek başına duran ağaçlardan, metal çitlerden ve küçük barınaklardan <b>uzak dur</b>.</li>
<li>Son gök gürültüsünden sonra bir süre <b>içeride kal</b>; birçok meteoroloji servisi yaklaşık 30 dakika önerir.</li>
<li>Su basmış yollardan <b>asla araçla geçme</b>.</li>
<li>Hiçbir fotoğrafın yerini tutamayacağı radar ve gözlemleri kullanan ulusal meteoroloji servisinin <b>resmî uyarılarına uy</b>.</li>
</ol>
<h2>Fırtınalar nerede ve ne zaman oluşur?</h2>
<p>Gök gürültülü fırtınalar en çok sıcak, nemli mevsimlerde ve karada gündüz ısınmasının zirve yaptığı öğleden sonra ve akşam saatlerinde görülür. Denizde ise çoğu zaman geceleri zirve yapar. Dağlar ve kıyılar her gün aynı yerlerde fırtına tetikleyebilir.</p>
<h2>Şiddetli fırtınalar</h2>
<p>Bazı fırtınalar iri dolu, hasar veren rüzgârlar, ani sel ya da hortumlarla şiddetli hâle gelir. Dönen bir yükselici akıma sahip uzun ömürlü fırtınalar olan süperhücreler en tehlikelileridir. Şiddetli hava uyarılarını resmî kurumlar yayımlar; bu rehber bulutları tanımak içindir, ne zaman güvende olduğuna karar vermek için değil.</p>
<h2>Fırtınaları güvenle izlemek</h2>
<p>Fırtınanın en iyi görüntüsü uzaktan, 30 km ya da daha fazla mesafeden alınır; oradan kuleyi ve örsü bütünüyle görebilirsin. Korunaklı bir yerden fotoğraf çek, bir çıkış yolun olsun ve fırtına gelmeden ayrıl. Güvende olduktan sonra Cloud Identifier, raf bulutundan memeli buluta kadar fotoğrafladığın şeyi anlamana yardımcı olur ve sohbette ek sorularını yanıtlar.</p>""",
     faq=[("Fırtınanın geldiğini nasıl anlarım?", "Hızla yüksek kulelere dönüşen cumulus'a, tepende yayılan bir örse, kararan gökyüzüne, raf bulutuna, ani serin rüzgâr hamlelerine ve gök gürültüsüne dikkat et. Resmî uyarıları kontrol et."),
          ("Gök gürültülü fırtına bulutu hangisidir?", "Cumulonimbus. Fırtınalar cumulus congestus'tan gelişir; örsler, raf bulutları, duvar bulutları ve memeli bulutlar gibi oluşumlar onlara eşlik eder."),
          ("Fırtına ne kadar uzakta?", "Şimşekle gök gürültüsü arasındaki saniyeleri say ve kilometre için 3'e (mil için 5'e) böl. Gök gürültüsü duyuyorsan sığınak ara.")],
     related=["cumulonimbus", "shelf-cloud", "mammatus"]),
]
PAGES += [
dict(key="cloud-altitude-levels", kind="k3", lang="tr", path="/tr/rehber/bulut-yukseklik-katmanlari/",
     title="Bulut Yükseklik Katmanları: Yüksek, Orta ve Alçak Bulutlar",
     desc="Bulutlar ne kadar yüksekte? Kutup, ılıman ve tropik bölgeler için yükseklik aralıklarıyla üç bulut katmanı ve bulut yüksekliğini tahmin etmenin basit yolları.",
     h1="Bulut yükseklik katmanları",
     intro="Meteorologlar bulutları tabanlarının yüksekliğine göre üç katmana ayırır: yüksek, orta ve alçak. Cumulonimbus gibi bazı bulutlar ise üç katmanın hepsine uzanır.",
     facts=[],
     body="""<h2>Üç katman (étage)</h2>
<p>WMO Uluslararası Bulut Atlası alt atmosferi, bazen étage olarak da anılan, birbiriyle örtüşen üç katmana ayırır. Bu katmanların yüksekliği enleme bağlıdır, çünkü troposfer sıcak tropiklerin üzerinde daha derin, soğuk kutupların üzerinde daha sığdır.</p>
<div class="table-scroll"><table>
<tr><th>Katman</th><th>Kutup bölgeleri</th><th>Ilıman bölgeler</th><th>Tropik bölgeler</th></tr>
<tr><td>Yüksek</td><td>3–8 km</td><td>5–13 km</td><td>6–18 km</td></tr>
<tr><td>Orta</td><td>2–4 km</td><td>2–7 km</td><td>2–8 km</td></tr>
<tr><td>Alçak</td><td>Yer seviyesi–2 km</td><td>Yer seviyesi–2 km</td><td>Yer seviyesi–2 km</td></tr>
</table></div>
<p>Aralıklar örtüşür ve gerçek bulutlar onlara her zaman uymaz. Bunları katı sınırlar değil, tipik değerler olarak gör.</p>
<h2>Hangi bulut hangi katmanda?</h2>
<ul>
<li><b>Yüksek bulutlar:</b> cirrus, cirrocumulus, cirrostratus. Buzdan oluşur, ince ve beyazdır.</li>
<li><b>Orta bulutlar:</b> altocumulus, altostratus ve nimbostratus (tabanı genellikle alçak katmana kadar iner).</li>
<li><b>Alçak bulutlar:</b> stratocumulus, stratus.</li>
<li><b>Dikey gelişen bulutlar:</b> cumulus ve cumulonimbus'un tabanı alçaktır ama orta ve yüksek katmanlara kadar büyüyebilirler. Bir cumulonimbus tepesi 12 ila 18 km'ye ulaşabilir.</li>
</ul>
<h2>Havanın üstünde</h2>
<p>Birkaç bulut türü troposferin çok üstünde oluşur. <b>Sedefli (kutup stratosfer) bulutları</b> kutup kışlarında kabaca 15 ila 30 km yükseklikte oluşur ve sedef renkleriyle parlar. <b>Gece parlayan bulutlar</b> mezosferde yaklaşık 80 km yükseklikte oluşur ve yaz gecelerinde ışıldar.</p>
<h2>Bulut yüksekliği nasıl tahmin edilir?</h2>
<ol class="checks">
<li><b>Doku:</b> lifli, ipeksi ya da buzlu görünen bulutlar yüksektedir; keskin, topak kenarlı bulutlar daha alçaktadır.</li>
<li><b>Kol boyu testi:</b> parça parça bulutlarda tek bir parçayı parmaklarınla karşılaştır. Serçe parmağından küçükse genellikle yüksek, bir ila üç parmak genişliğindeyse orta, daha büyükse alçaktır.</li>
<li><b>Yer işaretleri:</b> tepe zirvelerini, kuleleri ya da yüksek binaları saklayan bulutlar alçaktır.</li>
<li><b>Hız:</b> benzer rüzgâr hızlarında bile alçak bulutlar yüksek bulutlardan daha hızlı hareket ediyor gibi görünür.</li>
<li><b>Gün batımı ışığı:</b> yüksek bulutlar gün batımından sonra alçak bulutlardan daha uzun süre aydınlık kalır.</li>
<li><b>Hesaplama:</b> cumulus için bulut tabanı hesaplama aracı, tabanı sıcaklık ve çiy noktasından, farkın her 1 °C'si için yaklaşık 125 m ile tahmin eder.</li>
</ol>
<h2>Yükseklik mevsime göre değişir</h2>
<p>Bulut yükseklikleri yıl boyunca da değişir. Sıcak yaz günlerinde cumulus tabanları çoğu zaman ilkbahardakinden daha yüksektir, çünkü yere yakın hava sıcaklığına göre daha kurudur. Kışın troposferin tamamı daha sığdır ve yüksek bulutlar daha alçakta oluşur.</p>
<h2>Yükseklik neden önemli?</h2>
<p>Yükseklik, bir bulutun neyden oluştuğunu ve nasıl meydana geldiğini anlatır. Yüksek bulutlar buzdan oluşur ve genellikle yere yağış bırakmaz; alçak, kalın bulutlar sudan oluşur ve çoğu zaman yağış verir. Havacılıkta en alçak önemli bulut katmanının yüksekliği, yani tavan, temel bir güvenlik değeridir ve havalimanlarında seilometre denen cihazlarla ölçülür.</p>
<h2>Uygulamada yükseklik</h2>
<p>Cloud Identifier ile gökyüzünün fotoğrafını çektiğinde yanıt, tanınan bulut türünün tipik yüksekliğini, işaret ettiği hava ve bir açıklamayla birlikte içerir. Bu, o tür için tipik bir aralıktır; fotoğrafındaki bulutun ölçümü değildir.</p>""",
     faq=[("Bulutlar ne kadar yüksekte?", "Ilıman bölgelerde alçak bulutların tabanı yaklaşık 2 km'nin altında, orta bulutlarınki kabaca 2 ila 7 km'de, yüksek bulutlarınki ise kabaca 5 ila 13 km'dedir. Cumulonimbus yerin yakınından 12 km'ye ya da daha yükseğe uzanabilir."),
          ("En yüksek bulutlar hangileri?", "Sıradan bulutlar arasında cirrus, cirrocumulus ve cirrostratus ile cumulonimbus tepeleri. Onların üstünde stratosferdeki sedefli bulutlar ve yaklaşık 80 km'deki gece parlayan bulutlar bulunur."),
          ("Bir bulutun yüksekliğini nasıl tahmin edebilirim?", "Dokuyu, kol boyu mesafedeki boyutu, yer işaretlerini ve ışığı kullan. Cumulus için sıcaklık ile çiy noktası arasındaki farkı °C başına yaklaşık 125 m ile çarp.")],
     related=["cloud-types-chart", "how-to-identify-clouds", "noctilucent"]),

dict(key="cloud-photography-tips", kind="k3", lang="tr", path="/tr/rehber/bulut-fotografi-ipuclari/",
     title="Bulut Fotoğrafçılığı İpuçları: Etkileyici Gökyüzü Fotoğrafları",
     desc="Telefon ve fotoğraf makinesi için bulut fotoğrafçılığı ipuçları: ışık, pozlama, polarize filtre, kompozisyon, time-lapse, güvenlik ve kolay tanınan fotoğraflar.",
     h1="Bulut fotoğrafçılığı ipuçları",
     intro="Bulutlar ücretsizdir, sürekli değişir ve her yerden görünür. Bu ipuçları telefonla ya da fotoğraf makinesiyle daha iyi gökyüzü fotoğrafları çekmene ve daha sonra kolayca tanınabilecek kareler elde etmene yardımcı olur.",
     facts=[],
     body="""<h2>Her şey ışıkta</h2>
<ul>
<li><b>Altın saat</b>, yani gün doğumundan sonraki ve gün batımından önceki saat, sıcak renkler ve bulutların şeklini ve dokusunu ortaya çıkaran yandan ışık verir.</li>
<li><b>Mavi saat ve alacakaranlık</b>, gün batımından sonra parlayan yüksek bulutlar ve yazın gece parlayan bulutlar için en iyisidir.</li>
<li><b>Öğle saatleri</b> daha serttir ama koyu mavinin önünde keskin beyaz cumulus için iyidir.</li>
<li><b>Yandan ışık</b> kabartmayı ortaya çıkarır; <b>ters ışık</b> gümüş kenarlar ve boşluklardan süzülen ışık huzmeleri oluşturur.</li>
</ul>
<h2>Pozlama</h2>
<p>Parlak gökyüzü kameraları yanıltır. Odak ve pozlamayı ayarlamak için telefon ekranında bulutlara dokun, sonra parlak kısımlardaki ayrıntıyı korumak için pozlamayı biraz aşağı kaydır. Fotoğraf makinesinde pozlama telafisini kullan ya da histogramı kontrol et. Gün batımlarında gökyüzüne göre pozla, kara siluet olarak kalsın. Cihazın destekliyorsa parlak alanları sonradan kurtarmak için RAW çek.</p>
<h2>Polarize ve diğer filtreler</h2>
<p><b>Dairesel polarize filtre</b> mavi gökyüzünü koyulaştırır ve beyaz bulutları öne çıkarır; etkisi güneşe yaklaşık 90° açıda en güçlüdür. Geniş açılı objektiflerde dikkatli kullan, gökyüzünü düzensiz gösterebilir. Bazı telefona takılan polarize filtreler iyi iş görür.</p>
<h2>Kompozisyon</h2>
<ol class="checks">
<li>Ölçek için <b>ufku ya da bir yer işaretini kadrajına al</b>; bir ağaç, bina ya da dağ bulutun ne kadar büyük ve yüksek olduğunu gösterir.</li>
<li>Gökyüzü kadrajın çoğunu doldursun diye <b>ufku alçak tut</b>.</li>
<li><b>Yönlendirici çizgiler ara</b>: bulut sokakları, uçak izleri ve altocumulus sıraları gözü yönlendirir.</li>
<li>Geniş gökyüzü ve fırtına yapısı için <b>geniş açı</b>, pileus ya da Kelvin-Helmholtz dalgaları gibi ayrıntılar için <b>zoom</b> kullan.</li>
<li>Asperitas ya da uskumru gökyüzü gibi desenler için <b>doğrudan yukarıya çek</b>.</li>
</ol>
<h2>Time-lapse</h2>
<p>Bulutlar davranışlarını zaman içinde gösterir: büyüyen cumulus, yerinde duran mercek bulutları, tepelerin üzerinden akan sis. Çoğu telefonda time-lapse modu vardır. Tripod kullan ya da telefonu sabit bir yere yasla ve en az 10 ila 20 dakika kaydet.</p>
<h2>Kolay tanınan fotoğraflar</h2>
<p>Bulutu daha sonra tanımlamak istiyorsan birkaç alışkanlık çok işe yarar:</p>
<ul>
<li>Küçük bir kırpma değil, <b>gökyüzünün geniş bir bölümünü</b> çek.</li>
<li>Boyut ve yükseklik değerlendirilebilsin diye biraz <b>ufuk</b> ekle.</li>
<li>Parlama ve karanlık bulutlara yol açan <b>güneşi doğrudan kadraja almaktan</b> kaçın.</li>
<li>Bulutun nasıl değiştiğini göstermek için <b>birkaç dakika sonra ikinci bir kare</b> çek.</li>
<li><b>Saati ve hava durumunu</b> not et: yağmur, rüzgâr, gök gürültüsü.</li>
</ul>
<p>Sonra fotoğrafı Cloud Identifier'da çek ya da yükle; bulut türünü, işaret ettiği havayı, yüksekliğini ve bir açıklamayı gör, kendi bulut koleksiyonunu oluşturmak için kişisel galerine kaydet.</p>
<h2>Güvenlik</h2>
<p>Güneşe asla doğrudan bakma, özellikle zoom objektifle ya da vizörden. Eğitimin yoksa fırtına kovalama; korunaklı bir yerden ya da kaçış yolu olan uzak bir noktadan fotoğraf çek. Yıldırım yağmurdan çok önce düşebilir. Gök gürültüsü duyarsan içeri gir.</p>""",
     faq=[("Bulut fotoğrafı çekmek için en iyi zaman ne zaman?", "Gün doğumundan sonraki ve gün batımından önceki saat; alçak güneş bulutları yandan aydınlatır ve renk katar. Yüksek, parlayan bulutlar için en iyisi alacakaranlıktır."),
          ("Bulutları fotoğrafta nasıl öne çıkarırım?", "Pozlamayı biraz düşür, güneşe yaklaşık 90° açıda polarize filtre kullan ve kontrast için koyu bir ön plan ya da ufuk ekle."),
          ("Tanımlamak için bir bulutu nasıl fotoğraflamalıyım?", "Biraz ufuk içeren geniş bir gökyüzü alanı çek, güneşi kadrajın dışında tut ve birkaç dakika sonra ikinci bir fotoğraf çek.")],
     related=["how-to-identify-clouds", "noctilucent", "cumulus"]),

dict(key="cloud-classification-history", kind="k3", lang="tr", path="/tr/rehber/bulut-siniflandirma-tarihi/",
     title="Bulut Sınıflandırmasının Tarihi: Luke Howard'dan WMO'ya",
     desc="Bulutlar isimlerini nasıl aldı: Luke Howard'ın 1803 Latince sınıflandırması, 1896'daki ilk Uluslararası Bulut Atlası ve WMO'nun asperitas'lı 2017 güncellemesi.",
     h1="Bulut sınıflandırmasının tarihi",
     intro="Bulutlara 19. yüzyılın başına kadar bilimsel isimler verilmedi. Bugün kullanılan sistem, bir amatörün Latince isimlerinden Dünya Meteoroloji Örgütü'nün yürüttüğü uluslararası bir atlasa dönüştü.",
     facts=[],
     body="""<h2>İsimlerden önce</h2>
<p>İnsanlar havayı tahmin etmek için her zaman bulutları izlemiştir ve birçok kültürün onlar için kendi sözcükleri vardı. Ancak tarihin büyük bölümünde bulutlar sınıflandırılamayacak kadar değişken görüldü. 1802 civarında Fransız doğa bilimci Jean-Baptiste Lamarck Fransızca bir dizi bulut adı önerdi, ama bunlar tutmadı.</p>
<h2>Luke Howard, 1803</h2>
<p>1802 ve 1803'te İngiliz kimyager ve amatör meteorolog <b>Luke Howard</b>, bulutların değişimleri üzerine bir deneme sundu. Temel fikri şuydu: bulutlar sürekli değişse de, tıpkı Linnaeus sistemindeki bitkiler ve hayvanlar gibi adlandırılabilecek birkaç temel biçimde ortaya çıkar. Howard, isimler her yerde kullanılabilsin diye dönemin uluslararası bilim dili olan <b>Latince</b>yi seçti.</p>
<ul>
<li><b>Cirrus</b>: lifler ya da saç kıvrımları</li>
<li><b>Cumulus</b>: yığınlar</li>
<li><b>Stratus</b>: katmanlar</li>
<li><b>Nimbus</b>: yağmur bulutu</li>
</ul>
<p>Geçiş biçimlerini tarif etmek için bunları birleştirdi: cirrocumulus, cirrostratus ve cumulostratus gibi. İsimleri hızla yaygınlaştı; Alman yazar Goethe de çalışmasının hayranları arasındaydı.</p>
<h2>Uluslararası bir sisteme doğru</h2>
<p>19. yüzyılda hava gözlem ağları büyüdü ve meteorologlar farklı ülkelerdeki gözlemcilerin bulutları aynı şekilde tarif etmesine ihtiyaç duydu. İsveçli meteorolog <b>Hugo Hildebrandsson</b> ve İngiliz meteorolog <b>Ralph Abercromby</b>, yükseklik katmanları ile altocumulus ve altostratus gibi yeni cinsler ekleyen bir sınıflandırma üzerinde çalıştı. Çalışmaları, Uluslararası Meteoroloji Komitesi için 1896'da renkli fotoğraf ve çizimlerle yayımlanan ilk <b>Uluslararası Bulut Atlası</b>'na yol açtı.</p>
<h2>WMO Uluslararası Bulut Atlası</h2>
<p>20. yüzyılda, özellikle 1932, 1956 ve 1975'te (1987'de fotoğraflardan oluşan II. ciltle) yeni baskılar geldi. 1950'de kurulan Dünya Meteoroloji Örgütü atlasın sorumluluğunu üstlendi. Örgütün belirlediği sistem hâlâ kullanılıyor:</p>
<div class="table-scroll"><table>
<tr><th>Düzey</th><th>Örnekler</th></tr>
<tr><td>Cinsler (10)</td><td>Cirrus, altocumulus, cumulonimbus…</td></tr>
<tr><td>Türler</td><td>Lenticularis, castellanus, congestus…</td></tr>
<tr><td>Çeşitler</td><td>Undulatus, radiatus, translucidus…</td></tr>
<tr><td>Ek özellikler ve yardımcı bulutlar</td><td>Mamma, virga, arcus, pileus…</td></tr>
<tr><td>Ana bulutlar</td><td>Başka bir buluttan oluşan bulut, ör. stratocumulus cumulogenitus</td></tr>
</table></div>
<h2>2017 çevrim içi baskısı</h2>
<p>WMO 2017'de tamamen çevrim içi yeni bir Uluslararası Bulut Atlası yayımladı. Atlas, aralarında şunların da bulunduğu birkaç yeni terim ekledi:</p>
<ul>
<li><b>Asperitas</b>: amatör bulut gözlemcilerinin fotoğraflarından sonra önerilen bir ek özellik</li>
<li><b>Fluctus</b>: Kelvin-Helmholtz dalgaları için</li>
<li><b>Murus</b> (duvar bulutu) ve <b>cauda</b> (kuyruk bulutu)</li>
<li><b>Cavum</b>: düşme çizgisi deliği ya da "delik zımbası" bulutu</li>
<li><b>Volutus</b>: bir rulo bulutu türü</li>
<li><b>Homogenitus</b> ve uçak izleri ile sanayiden, yangınlardan (flammagenitus) ve şelalelerden oluşan bulutlar gibi diğer "özel bulutlar"</li>
</ul>
<p>Bu güncelleme, fotoğrafçılığın ve gökyüzünü fotoğraflayan pek çok insanın bulut biliminin bir parçası hâline geldiğini gösterdi.</p>
<h2>Bugün bulutları adlandırmak</h2>
<p>Howard'ın Latince kökleri sayesinde bir bulut adı kısa bir tariftir: altostratus undulatus, dalgalı bir orta katman örtüsüdür. Birkaç kök öğrenmek duyduğun her ismi anlamana yardımcı olur. Cloud Identifier bu standart sınıflandırmayı kullanır; bu yüzden gökyüzünün fotoğrafını çektiğinde verdiği tür adı, dünya genelinde meteorologların kullandığıyla aynıdır.</p>""",
     faq=[("Bulutlara isimlerini kim verdi?", "İngiliz kimyager ve amatör meteorolog Luke Howard, 1802–1803'te bulutlara Latince isimlerini (cirrus, cumulus, stratus, nimbus) verdi."),
          ("Uluslararası Bulut Atlası nedir?", "Bulut adlarını ve sınıflandırmasını tanımlayan başvuru eseri. İlk baskısı 1896'da çıktı; bugün Dünya Meteoroloji Örgütü tarafından yürütülüyor ve 2017'den beri tamamen çevrim içi bir baskısı var."),
          ("Yeni bulut türleri en son ne zaman eklendi?", "Asperitas, fluctus, murus, cauda, cavum ve volutus gibi terimler ile homogenitus gibi özel bulutları ekleyen 2017 baskısında.")],
     related=["cloud-types-chart", "asperitas", "how-to-identify-clouds"]),
]
