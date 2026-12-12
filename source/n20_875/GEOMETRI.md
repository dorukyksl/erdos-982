# 20 köşede (8,7,5) için geometrik kısıtlar

**(a)** En küçük çevreleyen çemberin üç desteğini çevrimsel sıralamada A=0, B=8, C=15 alalım. Bir karşıörnekte her köşe en fazla dokuz uzaklık görür. Bunların artan sıra numaraları 0 ile 8 arasındadır. `../devam/GEOMETRI.md` içindeki kap, kesişen köşegen, üçgen, 60° sektör ve komşu kap karşılaştırmaları bu gerçek sıralar için geçerlidir. Aşağıdaki ek koşullar yeni sertifikaların geometrik temelidir.

## Dört kenarlı karşılaştırma döngüleri

**(a)** Dört ayrı köşeyi herhangi bir sıra ile gezelim. Elde edilen dört kenarın gerçek uzunlukları döngü çevresinde hep zayıf artarken bir adımda kesin artamaz. Her dört köşe kümesinin üç yönsüz çevriminin iki yönü ve sıkı adımın dört konumu sınanır. Aynı kural ikinci uygulamada karşılaştırılan kenarların ortak ucundan yeniden kurulur. 5'lik kirişin en uzun olduğu, beraberlikleri içeren dalda bu kural yeterlidir.

## Bütün çokgeni örten çemberlerle üçgenleme

**(a)** Üç kök kapın her birinde U,V uçları bir kapsayan diskin çemberinde bulunur. İçeride köşe varsa U=(−s,0), V=(s,0), kap tarafı y>0 seçilsin. Bu iki noktadan geçen diskin merkezi (0,t)'dir. Y=(x,y) noktasını kapsama koşulu

\[
 x^2+y^2-s^2\le 2ty
\]

olur. t'yi, kap içindeki köşeler için \((x^2+y^2-s^2)/(2y)\) değerlerinin en büyüğüne indirelim. Önceki disk geçerli olduğundan bu hareket mümkündür. Karşı taraftaki köşelerin koşulları bu yönde zayıflar. En büyük değeri gerçekleştiren K için U,K,V aynı çemberde ve bütün P yeni disktedir. UK ve KV alt aralıkları aynı özelliğe sahiptir. Tümevarımla her kap üçgenlenir. Birden fazla azami nokta varsa herhangi biri seçilebilir. Kök kapların bütün sıralı altüçlülerinde orta açı 90°'den kesin büyüktür. Çünkü seçili asıl destek üçgeninin merkezi içindedir; kökte orta açı en az π eksi karşı dar destek açısıdır. U,K,V üçgeninin öbür iki açısı dardır.

Kod her aralık (U,V) için bir etkinlik değişkeni ve her iç K için bir ayırma değişkeni kullanır. Etkin aralığın tam bir ayırıcısı ve onun iki alt aralığı vardır. Uzunluğu bir olan aralıkta seçim gerekmez. Her iç köşe tam bir kez ayırıcı olur. Kök dışındaki her etkin aralık bir üst ayırmanın çocuğudur. İki etkin kiriş kesişemez. Bunlar yukarıdaki gerçek özyinelemeli üçgenlemenin özellikleridir. Doğru üçgenlemeyi modele vermek yeterlidir; üreteç geçerli seçimin hangi köşe olacağını varsaymaz.

**(a) Ayırıcıdan dış yaya uzaklık aktarımı.** UKV seçili olsun. X açık KU kapında, Z ise K'den uzak kalan yönde U'dan V'ye giden sınır yolunda U hariç bir köşe olsun. |KV|≥|KU| ise

\[
 |UZ|\le |UX|\quad\Longrightarrow\quad |KZ|>|KX|.
\]

KU küçük yayı görür, çünkü ∠KVU dardır. X'in çevreleyen diskte ve KU'nun dış kap tarafında bulunmasından ∠KXU≥π−∠KVU, dolayısıyla φ=∠KUX<∠KVU gelir. U'daki ışın sırası θ=∠KUZ≥∠KUV verir. |KV|≥|KU| ile ∠KUV≥∠KVU, böylece θ>φ olur. L=|KU|, r=|UX|, t=|UZ| için ∠KXU≥90° nedeniyle r≤L cos φ bulunur.\[|KZ|^2-|KX|^2=(r-t)(2L\cos\phi-r-t)+2Lt(\cos\phi-\cos\theta)>0.\] U ve V yer değiştirebilir. Ayrıca |KU|≤|KV| ise ∠KVU≤∠KUV ve bu ikisinin toplamı 90°'den azdır. Bu nedenle ∠KVU<45°. KU kapındaki her altüçlünün orta açısı 135°'den büyüktür. Ortadaki köşede ilk ve son 60° sektörlerinden birer ışın gerekir.

**(a) İşaretli ağırlıklar.** UKV çevrel diskinin merkezi O ve yarıçapı R olsun. O'nun bu üçgene göre toplamı 1 olan barysentriğinde λ_U,λ_V>0, λ_K<0'dır. Nitekim O, eldeki üçgenin geniş K açısının karşısındaki UV doğrusunun dışındadır ve öbür iki kenarın iç tarafındadır. Bu işaretler örneğin U'nun ağırlığının, karşısındaki u kenarı ve öteki v,k kenarları için \(u^2(v^2+k^2-u^2)/(16\,\mathrm{alan}^2)\) formülünden de okunur. Bu formül iki orta dikme denklemini çözerek elde edilir. Kareleri açarsak bütün Z için

\[
 \sum_{J\in\{U,K,V\}}\lambda_J\bigl(|ZJ|^2-|UJ|^2\bigr)=|ZO|^2-R^2\le0.
\]

Z≠U ve |KZ|≤|KU| ise U terimi kesin pozitif, K terimi negatif olmayan bir sayıdır. Böylece |VZ|<|VU| gerekir. U,V yer değiştirilebilir. Bu son iki katı karşılaştırma tüm köşelerde kullanılır.

## Yelpazenin açısal orta noktası

**(a)** Her asıl destekte p'den diğer köşelere giden ışınları çokgen sırasıyla, ilk ışından ölçülmüş \(\theta\) açılarıyla gösterelim. Açılar kesin artar ve genişlik π'den küçüktür. Işın sırası a,b,c ise iki Boolean işareti \(2\theta_b<\theta_a+\theta_c\) ve \(2\theta_b>\theta_a+\theta_c\)'yi gösterir. Eşitlikte ikisi de yanlıştır. a veya c bir ışın ilerlediğinde sağ taraf kesin artar. b ilerlediğinde sol taraf kesin artar. Bu değişimlerin tek yönlü zorunlu işaretleri modele girer.

Düzlemde \(r_a=|pa|,r_c=|pc|,t=|pb|\), \(\alpha=\theta_b-\theta_a,\beta=\theta_c-\theta_b\) olsun. Eş yarıçapta \(|ba|<|bc|\) tam olarak \(\alpha<\beta\)'dir. \(t\le r_a\le r_c\) iken \(\alpha\le\beta\) ise \(|ba|\le|bc|\). Yarıçap veya açısal öncülden biri sıkıysa sonuç sıkıdır. Gerçekten \(h(r)=r^2+t^2-2rt\cos\alpha\), \(r\ge t\) için kesin artar; \(\alpha>0\). Aynı r için açı arttığında karesel uzaklık kesin artar. İki dış ışının rollerini değiştirerek öteki yön elde edilir. Böylece işaretlerin gerçek uzaklık sıralarıyla bağlantısı açı eşitliklerinde de geçerlidir.

## Çap diskleri

**(a)** \(H(p;a,b)\), p'nin çapı ab olan kapalı diskte bulunması, yani \(\angle apb\ge90^\circ\) olsun. Bu durumda ab, ap ve bp'den kesin uzundur. Yelpazede bu açı büyütülürse H geçerliliğini korur. Aynı yelpazede içleri ayrık bitişik iki açı birden en az 90° olamaz. Dışbükey bir dörtlünün açılar toplamı 360° olduğundan en az bir köşesinin açısı en az 90°'dir.

Çevrimsel sıra p,a,b,c ve \(|pb|\le\min(|pa|,|pc|)\) ise \(\angle abp\ge(\pi-\angle apb)/2\) ve \(\angle pbc\ge(\pi-\angle bpc)/2\). Bunların toplamı \(\angle abc\ge\pi-\angle apc/2>90^\circ\)'dir. Son olarak \(H(q;a,b)\), \(|ap|\le|aq|\) ve \(|bp|\le|bq|\) birlikte \(H(p;a,b)\)'yi gerektirir, çünkü \(|ap|^2+|bp|^2\le|aq|^2+|bq|^2\le|ab|^2\). Kök kapların bilinen orta açıları da H olarak girilir.

**(d)** `python3 -B fdt_kontrol.py`, düzenli 20-gende iki farklı üçgenleme ve kök desteklerden başka çember teması olmayan bir rasyonel çokgen için özel koşulları denetler. Rasyonel üçgenleri hem iki orta dikmeden bulunan çevrel diskle hem de bağımsız çember determinantıyla seçer. Her gerçek karşıörneği kapsama yukarıdaki çıkarımlardan gelir. `dogrula.py` her dalda madde çoklu kümesini ikinci kodla yeniden kurar ve son boş maddeye kadar çıkarımları denetler.
