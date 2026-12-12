# Yirmi köşede $8,6,6$ ayrımı

**(a)** Destekler sınır sırasında $A=0,B=8,C=14$ olsun. Bir karşıörneğin her satırında en çok dokuz ayrı uzaklık bulunabilir. İki altı kenarlı kap birbirine çevrilebildiğinden $BC\ge CA$ seçilebilir. Tüm üçgenler aşağıdaki dört koşuldan birine girer. Eşitlikler ilk iki durumda korunur.

| Sertifika | Kenar koşulu | Temel fikir |
|---|---|---|
| `short.brat.gz` | $AB\le CA\le BC$ | Önceki güçlü kap modeli ve kısa kiriş koşulu |
| `mid.brat.gz` | $CA\le AB\le BC$ | Radyal uzaklık sırasının orta açıyı sınırlaması |
| `long_equal.brat.gz` | $AB>BC=CA$ | Tüm çokgeni örten alt kap çemberleri, çap diskleri ve açısal orta noktalar |
| `long_strict.brat.gz` | $AB>BC>CA$ | Aynı geometri, iki altı-kenarlı kirişin kesin sırası |

**(a) Orta açı leması.** $p,a,b,c$ çevrimsel sırada olsun ve $|pb|\le\min(|pa|,|pc|)$ sağlansın. $p$'den (a,c)'ye giden ışınların üzerinde $|pa'|=|pc'|=|pb|$ seç. $a',b,c'$ noktaları $p$ merkezli çemberin, genişliği $\pi$'den küçük olan aynı yayında bu sırada yer alır. $ba',bc'$ ışınları $ba,bc$ arasındadır. Çevre açıdan

$$
 \angle abc\ \ge\ \angle a'bc'=\pi-\tfrac12\angle apc>\pi/2
$$

çıkar. Eğer $p$'de ilk ve son ışının $60^\circ$'lik sektörleri arasındaki fark en çok birse $\angle apc<120^\circ$, dolayısıyla $\angle abc>120^\circ$ olur. (b\)'de bir uç ilk, diğeri son sektördedir. Her üçgenin her açısı için $90^\circ$'ye ulaşılıp ulaşılmadığına bir Boole değişkeni atanabilir. Böyle bir açı iki bitişik kenarından daha uzun bir karşı kenar verir. Daha geniş açılar aynı eşiği sağlar. Tek köşe yelpazesindeki ayrık iki alt açı, toplam yelpaze $180^\circ$'den küçük olduğu için ikisi birden bu eşiğe ulaşamaz. Her dışbükey dörtgenin en az bir açısı $90^\circ$ veya daha büyüktür.

**(a)** En az on kenarlı bir $u\to v$ zincirinin tüm iç $x$'leri için $\angle uxv\ge90^\circ$ olması olanaksızdır. Bu zincir çapı $uv$ olan diskte kalır ve $u$'dan uzaklıkların kesin artması on ayrı uzaklık verir. Bunlar `geometri.py` içindeki sonlu ek koşullardır. `denetle.py` aynı maddeleri üçgenler, kaynak köşeler ve uç çiftleri üzerinden ayrı kurar. Düzgün kiriş adımları ve rasyonel koordinatlar üzerinde ek koşulları karşılaştırır. Dokuz-uzaklık varsayımına bağlı zincir sonuçlarında, kontrol çokgeni dokuz sınırını aşarsa iddia edilen on ayrı uzaklığı iki uçtan sayar.

**(a) Uzun kenarlı iki durum.** Her asıl kapı, her yüzünün çevrel diski çokgenin tamamını içeren bir üçgenlemeye ayırmak mümkündür. $U=(-s,0), V=(s,0)$ uçları için daire merkezi $(0,t)$'dir. Zincirin $y>0$ tarafında disk koşulu $x^2+y^2-s^2\le2ty$ olur. İç noktalar arasında sol tarafın $2y$'ye oranını en büyük yapan (b)'yi seçip $t$'yi o değere indir. Öte yandaki bütün noktalar diskte kalır. $U,b,V$ artık temas noktalarıdır. İki çocuk aralıkta aynı yapım sürer. Seçimlerde tüm olası iç köşeler korunur. Orta açı (b)'de geniş olduğu için çevrel merkezin $U,b,V$'ye göre ağırlık işaretleri sırasıyla $+,-,+$'dır. Ağırlıklı karesel uzaklık özdeşliği, örneğin $Z\ne U$ ve $|bZ|\le|bU|$ için kesin $|VZ|<|VU|$ verir.

**(a)** Bu çemberlerin bir kirişi $UV$, küçük kapta bir $X$, öteki yanda $UV$'yi dar açıda gören bir $W$ seçilsin. $R_X,R_W$, $UVX,UVW$'nin çevrel yarıçapları olsun. Kapsayan çemberin iki yanında çevre açı karşılaştırmasından $\angle UXV+\angle UWV\ge\pi$. $X$'teki açı geniş, $W$'deki dar olduğundan $R_X\ge R_W$. Dolayısıyla $|UX|\le|UW|$ iken, sinüs teoreminden $\angle UVX\le\angle UVW$ çıkar. $Z$, $V$'den $W$'ye giden karşı zincirde olursa $\angle UVZ\ge\angle UVW$. Çap diskinden $|VX|\le|UV|\cos\angle UVX$. Kosinüs teoremini $VZ\le VX$ için uygularsak $|UZ|>|UX|$ elde edilir. $Z=W$ sınırında eşit uzaklık ve eşit açı kalabilmesi, $W,X$'in $UV$'ye göre birbirinin yansıması olmasını gerektirirdi. $W$ çap diskinin dışında, $X$ içindedir. Üreteç bu çıkarımı seçili alt kirişlere ve çok sayıda karşı $W$'ye uygular. [Açısal orta noktaların ayrıntısı](../n20_875/GEOMETRI.md) · [Sınırdaki çıkarımlar](../n20_875/IKIUCLU.md)

**(d)** `../n20_ortak/ucgenleme.py` uzun kirişli iki modeli bağımsız madde çoklu kümeleriyle üretir. İlk üretecin dosyası çözücüye verilen DIMACS ile bayt bayt karşılaştırıldı. Her iki modelde 20.086 değişken ve 356.261 madde vardır. Kısa kirişli iki modelde sırasıyla 10.640/159.424 ve 14.060/287.807 değişken/madde bulunur. [Arama maliyeti ve girdi özetleri](arama.log)

**(a, d) Tam sonuç.** Dört sertifikanın her biri bağımsız olarak üretilen formülde DRAT-trim ile kabul edildi. Açık LRAT çıkarımları ayrı denetleyicide son boş maddeye ulaştı. Dolayısıyla sekiz kenarlı kirişin en uzun olduğu iki olasılık dahil bu kap bölümlemesinin tamamında bir köşe en az on uzaklık görür. [İlk iki kayıt](dogrulama.log) · [İkizkenar destek](uzun_ikiz.log) · [Skalen destek](uzun_skalen.log)
