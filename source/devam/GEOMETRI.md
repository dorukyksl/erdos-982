# Koşu başlangıcını serbest bırakan model

**(a)** Üç destek (U,V,W) en küçük diskin sınırında, merkezi destek üçgeninin içinde olsun. Bir yönde `UV` kapında uçlar dışında bir köşeyi (X), sonraki `VW` kapında (V) dışında bir köşeyi (Z) ile gösterelim. (Z=W) olabilir. Üçgenin açıları dardır. (L=|UV|, t=|VX|, r=|VZ|, phi=\angle UVX, \theta=\angle UVZ) ve (U,V,W) destek açılarının sırasıyla (A,B,C) olduğunu yazalım. Başlangıçta her köşenin en fazla (k=n/2-1) uzaklık gördüğünü varsayıyoruz.

## Dört karşılaştırmanın kaynağı

**(a)** Temel formül, devir paketindeki `proof/model.py` ile aynıdır. Aşağıdaki ek kurallar tüm gerçek çokgenlerde geçerlidir.

1. **İki kap arasında karşılaştırma.** ( |UW|\ge |UV|, r\le t \Rightarrow |UZ|>|UX|.) Kapta (\angle UXV\ge\pi-C), dolayısıyla (\phi<C). Işınların sırasından (\theta\ge B). İlk öncül (B\ge C) verir. Ayrıca (X), çapı (UV) olan disktedir. Skaler çarpımı açınca (t\le L\cos\phi) elde edilir. (h(s)=L^2+s^2-2Ls\cos\phi) fonksiyonu ([0,t]) üzerinde azalır. (r>0) ve (\theta>\phi) ile ( |UZ|^2>h(r)\ge h(t)=|UX|^2.)
2. **Ortak desteğe uzaklık yeterince büyükse.** (t\ge|VW|\Rightarrow |UZ|>|UX|). (V)'de `UV` yayına yönelen teğet ile (VX) ışını arasındaki açı (\delta=C-\phi\in(0,\pi/2)) olsun. Diskin yarıçapı (R) ise bu ışının disk içindeki uzunluğu (2R\sin\delta)'dır. O hâlde (t\le 2R\sin\delta). Kiriş eşitliği ( |VW|=2R\sin A) ve öncül (\delta\ge A) verir. Böylece (\phi\le C-A<B\le\theta), çünkü (2C<\pi). `VW` kapında (r\le |VW|\le t). Birinci kuralın kosinüs hesabı uygulanır.
3. **Kaptan üç desteğe bakış.** ( |VW|\ge |VU|\Rightarrow |XW|>|XU|). Orijini çember merkezine taşıyalım. Kısa `UV` yayına karşılık gelen zincir üzerinde (X=sU+t'V) ve (s,t'>0). Bunun nedeni, merkezi içeren dışbükey çokgenin sınırından radyal izdüşümün çevrimsel sırayı korumasıdır. (U\cdot(U-W)>0), ayrıca (2V\cdot(U-W)=|VW|^2-|VU|^2\ge0). İstenen fark ( |XW|^2-|XU|^2=2X\cdot(U-W)>0) olur.
4. **Karşı desteğin iki uzaklığı.** ( |UX|<|UW|) veya ( |VX|<|VW|). Çap diskinden ( |UX|^2+|VX|^2\le |UV|^2), dar (W) açısından ( |UV|^2<|UW|^2+|VW|^2) gelir.

**(a)** `model_devam.py` bu dört kuralı desteklerin altı yönlendirilmiş sırası için ekler. Üç kap eşitse altı etiketleme de mümkündür. Destekleri (A_0,A_1,A_2) olarak ( |A_0A_1|\ge|A_1A_2|\ge|A_2A_0|) sırasına koyabiliriz. Eşitlikler kapsanır. Bu seçimde artan bir koşunun başlangıcı serbesttir.

## Ek açısal ve sıralı koşullar

**(a)** `guclu.py` şu sonuçları aynı formüle ekler.

- (UV) en kısa destek kenarlarından biriyse (C\le\pi/3). `UV` kapındaki her (P,X,Y) altüçlüsünde orta açı en az (\pi-C\ge 2\pi/3) olur. (X)'teki ışın yelpazesinin tamamı (\pi)'den dardır. `XY` ışını ilk (60^\circ)'lik sektörde, `XP` son sektördedir.
- (UW) en uzun destek kenarlarından biriyse (B\ge\pi/3). `VX` ışını `VU`'nun dışına taştığı için (\angle XVZ>B). Dolayısıyla ( |XZ|>\min(|XV|,|ZV|)). Aksi halde (V)'deki açı en küçük açılardan biri olurdu.
- `UV` kapında (U,P,X,V) bu sıradaysa birinci ve ikinci kuralların sonuçları ( |PZ|>|PX|) olarak da geçerlidir. Dışbükey (U,P,X,Z) dörtlüsünde kesişen köşegenlerden ( |UX|+|PZ|>|UZ|+|PX|) gelir.
- Tam iki komşu kap uzunluğu eşitse ortak destek sabit tutulup öbür iki destek yer değiştirebilir. Bu yansıtmaya karşı bir tane zayıf kenar sırası seçilir. Üç eşit kapta yukarıda verilen tam sıralama kullanılır.

**(a, d)** Her madde bu çıkarımların doğrudan Boolean yazımıdır. `bagimsiz.py`, yayları desteklerin bütün permütasyonlarından, temel formülü ise ayrı bir üreteçten kurar ve iki madde çoklu kümesini kontrol eder. Düzgün çokgenin kiriş adımları ve çemberde olmayan noktalar içeren tam rasyonel bir çokgen ek maddeleri ayrıca sınar. `dogrula.py`, ikinci formülde her sertifikayı DRAT-trim ile yalnız birim yayılımlı çıkarımlara izin vererek denetler. Sonra oluşan LRAT gerekçelerini ayrı C programı denetler. Basit ve güçlü modellerin ikisi de birer gerekli koşul sistemidir. Son boş madde her gerçekleştirim için çelişki verir.
