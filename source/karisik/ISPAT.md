# (7,6,5) destekleri için dokuz uzaklık

**(a, d) Önerme.** En küçük çevreleyen çemberin ardışık üç desteği arasında 7, 6 ve 5 kenar olan her sıkı dışbükey 18-genin bir köşesi en az dokuz farklı uzaklık görür. Üç destek çemberin merkezini üçgenlerinin içine alır. Çemberin başka çokgen köşelerinden geçmesine izin verilir.

## (a) Geometrik karşılaştırma

Her iki yönün herhangi birinde ardışık destekler U,V,W olsun. X açık UV kapında, Z ise V hariç W dahil VW kapında bir köşe olsun. Şu çıkarım geçerlidir.

\[
 |UW|\ge|UV|,\qquad |VZ|\le|VX|\quad\Longrightarrow\quad |UZ|>|UX|.
\]

Destek üçgeni dardır. Çemberin kısa UV yayı üzerinde UV kirişini gören açı π−γ olup γ=∠UWV'dir. UX ışınının çemberdeki ikinci kesişimi bu yaydadır. X çemberin içindeyse üçgenin dış açı teoremi, çemberdeyse çevre açı eşitliği, ∠UXV≥π−γ verir. Böylece φ=∠UVX<γ. |UW|≥|UV| ise β=∠UVW≥γ. V'deki ışın sıralaması θ=∠UVZ≥β verir. Özellikle θ>φ. L=|VU|, r=|VX|, s=|VZ| için X'teki açı en az dik olduğundan skaler çarpımla r≤L cos φ elde edilir. Kosinüs teoremi iki karesel uzaklığın farkını verir.

\[
 |UZ|^2-|UX|^2=(r-s)(2L\cos\phi-r-s)+2Ls(\cos\phi-\cos\theta)>0.
\]

İlk çarpım negatif olamaz, ikinci terim kesin pozitiftir. Her dolaşım yönü ve her destek birleşimi için aynı ispat geçerlidir.

## (a) Gerçek çokgenler ve eksiksizlik

Üç destekten başlanabilmesi ve iki dolaşım yönünün seçilebilmesi, üç kap uzunluğunun her permütasyonunu verir. (7,6,5) dalının tamamında destekler 0,7,13 seçilebilir. Hangi destek açısının en büyük olduğu serbesttir. Bir karşıörnekte her köşedeki pozitif uzaklıklara küçükten büyüğe 0 ile 7 arasında sıra numarası verilir. `L(p,x,y)` tam olarak |px|<|py| olduğunu gösterir. Temel formül şu zorunlu koşulları kullanır.

- Sıra eşikleri iki uzaklık arasında sıkı ve zayıf karşılaştırmaları kodlar. Bir üçgenin üç kenarını birbirine göre sıralayan üç ayrı köşenin karşılaştırmaları geçişlidir.
- Kesişen iki köşegenin toplamı, karşılıklı iki kenarın toplamından kesin büyüktür. Kesişimdeki iki sıkı üçgen eşitsizliği bunu verir. Model bu toplamın gerektirdiği iki olası sıkı karşılaştırmanın en az birini ister.
- Bir köşeden diğerlerine giden ışınların yelpazesi π'den küçüktür ve çevrimsel sırayı korur. İlk ışından ölçülen açının π/3 genişlikli sektörü 0, 1 veya 2'dir. Üçgenin en uzun kenarına karşı açı en az π/3 olduğundan o açının sınır ışınları farklı sektörlerdedir.
- İki desteğin kirişinin merkezden uzak tarafında kalan çember parçası, çapı o kiriş olan diskte yatar. Kapta sırayla gelen A,B,C için ∠ABC≥90° olur. B'deki ışın sıralaması desteklerin gördürdüğü açıyı bu açının içine yerleştirir. Dolayısıyla |AC|>|AB|, |AC|>|BC|, B'deki sektörler de farklıdır.

Yeni çıkarım, her uygun X,Z için `L(U,W,V) ∨ L(V,X,Z) ∨ L(U,X,Z)` maddesini ekler. Üç birleşimde iki yönün tamamı alınır. Gelen ve giden kapların kenar sayıları a,b ise bu yönün katkısı (a−1)b'dir. İki yönde toplam 2ab−a−b, bütün birleşimlerde 2(7·6+6·5+5·7)−2·18=178 olur. İkinci üreteç, kalan üçüncü desteği dışlayan yaydaki köşeleri küme olarak alıp aynı maddeleri bağımsız sayar. Formüle bundan başka özel varsayım eklenmemiştir.

## (a, d) Son çelişki ve tekrar

İki ayrı üretim aynı 7.650 değişken ve aynı 101.389 maddeyi, değişken adları eşlendikten sonra madde çoklu kümesi düzeyinde verir. Düzgün kiriş adımları ve başka bir sıkı dışbükey 18-genin rasyonel koordinatları yeni 178 maddeyi ayrıca kontrol eder.

CaDiCaL 1.9.5, 241,18 saniyede boş madde ile biten bir DRAT izi verdi. DRAT-trim bu izi doğruladı ve çıkarım gerekçelerini yazdı. Ayrı `lrat-check` programı bu gerekçeleri doğruladı. Çekirdekteki 953.529 madde eklemesinin tamamı RUP türündedir. `765.rup.gz` içindeki her madde, tersini varsayarak önceki maddeler üzerinde birim yayılımla bir çelişki bulur. Son madde boştur. Her gerçek karşıörnek bu gereklilikleri sağlamak zorunda olduğundan çelişki dalın tamamını eler.

Bu dizinde `python3 -B dogrula.py` komutu iki CNF'yi geometriden yeniden kurup örtüştürür. `765.sil.gz` dosyası, birim yayılımın artık yararlanmayacağı maddelerin silme zamanlarını içerir. Silme herhangi bir yanlış çıkarımı geçerli hale getiremez. Denetleyici RUP eklemelerini bağımsız üretimin farklı sıralanmış CNF'sinde DRAT-trim ile kontrol eder ve açık LRAT gerekçelerini yazar. Ayrı C programı `lrat-check` bu gerekçeleri tekrarlar. İki denetim birlikte bu makinede 133,19 saniyede tamamlandı. `arama.log` ilk ham çalışmanın, `dogrulama.log` dağıtılan sertifikanın yeni sıralanmış formül üzerindeki tekrarının kaydıdır.

Başka bir denetimde ilk LRAT'ın madde kimlikleri ikinci formüle çevrildi ve `semantic_rup.cpp` her somut birim veya çelişki gerekçesinin literal değerlerini doğrudan sınadı. `bagimsiz-lrat.log` bu denetimin sonucudur. Aynı tür gerekçeleri sıfırdan arayan `yalin_dogrula.py` silme dizini olmadan da çalıştırılabilir ve daha uzun sürer. Sadece yeni bir çözücü izi üretmek için python-sat kurulu bir Python ile `python3 uret.py tam.drat` yeterlidir.
