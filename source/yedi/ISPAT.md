# 18 köşede (7,7,4) durumunun elenmesi

**(a, d)** En küçük çevreleyen çemberde, ardışık seçili destekleri arasında 7, 7 ve 4 çokgen kenarı bulunan her sıkı dışbükey 18-genin bir köşesinden en az dokuz farklı uzaklık görülür. Bu iddia, çember üzerinde üçten fazla köşe bulunduğunda da aynı seçili destekler için geçerlidir.

## (a) İki komşu kap arasındaki uzaklık karşılaştırması

Çemberin merkezini içinde tutan destek üçgenini alalım. Her iki dolaşım yönünden birinde ardışık desteklere \(U,V,W\) diyelim. \(X\), \(U\) ve \(V\) arasındaki açık kapta bir köşe olsun. \(Z\) ise \(V\)'den sonra \(W\)'ye kadar gelen köşelerden biri olsun. \(Z=W\) olabilir. Aşağıdaki önerme gerçek uzaklıklar için geçerlidir.

\[
 |UW|\ge |UV|\ \land\ |VZ|\le |VX|\quad\Longrightarrow\quad |UZ|>|UX|.
\]

\(\alpha=\angle UWV\), \(\beta=\angle UVW\), \(\phi=\angle UVX\), \(\theta=\angle UVZ\) yazalım. Desteğin \(U,V\) arasındaki kısa çember yayı üzerinde duran her nokta \(UV\)'yi \(\pi-\alpha\) açısıyla görür. \(UX\) ışınını çembere kadar uzatarak \(X'\) elde edelim. \(X\) içteyse \(\angle UXV\), \(XX'V\) üçgeninin dış açısıdır ve \(\angle UX'V\)'den büyüktür. \(X\) çemberdeyse iki açı eşittir. Böylece \(\angle UXV\ge\pi-\alpha>\pi/2\) ve \(\phi<\alpha\). Son sıkı eşitsizlik \(UVX\) üçgeninin \(U\) açısının pozitif olmasındandır. Merkez üçgenin içinde olduğu için bütün destek açıları dik açıdan küçüktür.

\(|UW|\ge|UV|\) koşulundan \(\beta\ge\alpha\) gelir. Dışbükey köşedeki ışın sırasından \(\theta\ge\beta\) çıkar. Dolayısıyla \(\theta>\phi\). \(L=|UV|, r=|VX|, s=|VZ|\) olsun. \(\angle UXV\ge\pi/2\) eşitsizliği \((U-X)\mathbin{\cdot}(V-X)\le0\) ile ifade edilince \(r\le L\cos\phi\) bulunur. Kosinüs teoremi şimdi

\[
 |UZ|^2-|UX|^2=(r-s)(2L\cos\phi-r-s)+2Ls(\cos\phi-\cos\theta)>0
\]

verir. İlk terim \(0<s\le r\le L\cos\phi\) nedeniyle negatif olamaz. İkinci terim pozitiftir. Bu, çemberdeki ek temaslarda ve karşılaştırmalardaki eşitliklerde de sıkı sonucu korur.

## (a) Bütün (7,7,4) çokgenlerinin modele girişi

Köşeleri çokgen sınırı boyunca numaralayalım. Destekler \(A=0\), \(B=7\), \(C=14\) olsun. İki uzun kap \(B\)'de birleşir. Sınırı tersten okuyup \(i\mapsto14-i\pmod {18}\) ile yeniden etiketlemek \(A,C\)'yi değiştirir. Böylece \(|BA|\ge|BC|\) alınabilir. Eşitlik de bu tek formüle girer. Başka yan koşul kullanılmadı.

Her köşenin en fazla sekiz uzaklık gördüğü varsayılır. Köşeden uzaklıkların artan sıraları 0 ile 7 arasında seçilebilir. \(L(p,x,y)\) harfi \(|px|<|py|\) demektir. Temel model şu zorunlulukları kullanır.

- Tamsayı eşik değişkenleri \(L(p,x,y)\)'yi ilgili iki sıra değerinin sıkı karşılaştırmasına bağlar. Eşitlikte iki yöndeki sıkı karşılaştırma da yanlıştır.
- Aynı üçgenin üç kenarına ait karşılaştırmalar geçişlidir. Sıralı dört köşenin köşegenleri içeride kesişir. İki köşegenin uzunlukları toplamı karşılıklı bir çift kenarın toplamından büyüktür. Model bu eşitsizliğin gerektirdiği karşılaştırma ayrışımlarını uygular.
- Bir köşeden çıkan ışınlar açı sırasındadır. Açıklığı \(\pi\)'den küçük olan bu yelpazede ilk ışından itibaren \(\pi/3\) genişliğinde sektörler kullanılır. Bir üçgenin en uzun kenarının karşısındaki açı en az \(\pi/3\) olduğundan onu sınırlayan ışınlar farklı sektörlerdedir. Kapta sırayla \(P,Q,T\) için orta açı en az dik, \(PT\) ise iki yandan da uzundur. Bu, uç desteklerin kirişinin dışındaki disk parçasının, çapı kiriş olan diskin içinde kalmasından ve ışınların konveks sırasından gelir.

Yeni önerme her \(U,V,W,X,Z\) seçimine tek bir madde ekler.

\[
 L(U,W,V)\ \lor\ L(V,X,Z)\ \lor\ L(U,X,Z).
\]

Üç birleşme noktası ve her iki yön taranır. \(V=7\) için her yönde \(6\cdot7\), \(V=0\) ve \(V=14\) için ayrı ayrı \(3\cdot7+6\cdot4\) madde oluşur. Toplam \(174\) maddeyi bağımsız kod aynı çemberin iki olası açık yayı üzerinden yeniden sayar. Tüm gerçek karşıörnekler bu maddeleri, temel modeli ve simetri koşulunu sağlamalıdır.

## (a, d) Son çelişkinin denetlenmesi

Asıl kod ile bağımsız kod, değişkenlerin adları eşlendikten sonra 7.650 değişken üzerinde aynı 101.441 maddenin çoklu kümesini üretir. İlk kodda konumlar dolaşım yönüyle sayılır. İkinci kodda bütün destek permütasyonları alınır ve kalan desteği içermeyen yay doğrudan köşe kümesi olarak bulunur. Temel formül de iki ayrı kodla kurulur. Düzgün 18-genin kiriş sıraları ile rasyonel, çembersel olmayan bir 18-genin kesin karesel uzaklıkları bütün yeni geometri maddelerini sağlar. Bu pozitif kontroller yeni önermeyi ayrıca sınar.

CaDiCaL'in DRAT ispatı DRAT-trim ile doğrulandı. LRAT izindeki bütün çekirdek eklemeleri RUP türünde çıktı. LRAT-check de aynı izi kabul etti. İpuçları ve silmeler çıkarılınca `774.rup.gz` içindeki 102.718 madde kalır. Son madde boştur. Her eklemede doğrulayıcı aday maddenin bütün literallerini yanlış varsayar ve mevcut maddelerden birim yayılımla çelişki üretir. Böylece ekleme önceki formülün mantıksal sonucudur. Boş madde, karşıörnek varsayımının imkânsızlığını verir. Ayrıca Glucose 4 ayrı bir aramayla aynı formülde çelişki buldu.

Yeniden çalıştırmak için bu dizinde `python3 -B dogrula.py` yeterlidir. İlk C++17 denetleyici asıl CNF'de her RUP adımını kontrol eder. İkinci geçiş, maddeleri ve literalleri farklı sıradaki bağımsız CNF'yi kullanır. `hint_producer.cpp` somut birim gerekçelerini bulur ve `semantic_rup.cpp` her gerekçeyi kontrol eder. Koşu kayıtları `dogrulama.log` ve `arama.log` içindedir. Yeni bir DRAT izi üretmek isteyenler `python-sat` kurulu bir Python ile `python3 uret.py yeni.drat` çalıştırabilir.
