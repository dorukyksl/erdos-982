# 20 köşede iki sekiz kenarlı kap

**(a, d)** Üç seçili destek arasındaki kenar sayıları \((8,8,4)\) olan her sıkı dışbükey 20-gende bir köşeden en az on farklı uzaklık görülür. Ortak destekten çıkan iki uzun zincirle belirlenen 45 yaprağın tamamında, en çok dokuz uzaklık varsayımı boş maddeyle çelişir.

## (a) Her gerçek çokgen neden bir yaprağa girer?

Sınır sırasıyla desteklere \(A=0, B=8, C=16\) diyelim. \(1\le i\le8\) için \(L_i=8-i\), \(R_i=8+i\). Bütün köşelerin en küçük çevreleyen diskte olması, her seçili kapta aradaki köşede açının en az dik olmasını verir. Gerçekten kap, uç kirişinin çap olduğu disktedir ve bir altüçlüdeki orta açı uçlara bakan açıyı içerir. Her iki listede de \(B\)'den uzaklık bu yüzden sıkı artar.

Bir köşedeki dokuz olası uzaklık sırasını \(0,\ldots,8\) ile kodlayalım. Gerçekte yalnız sekiz farklı uzaklık varsa bunlar için \(0,\ldots,7\) kullanmak yeterlidir. Sekiz terimli kesin artan bir liste, dokuz sıradan birini atlar. Sol zincirde atlanan sıra \(g\), sağda \(h\) olsun. \(i\)'nci terimin sırası, atlanan sıraya kadar \(i-1\), sonrasında \(i\)'dir. Bu nedenle \(g\le h\) ise her \(i\) için \(|BL_i|\ge |BR_i|\). Ters durumda \(v\mapsto16-v\pmod {20}\) yansıması \(B\)'yi sabit tutar, kapları ve iki listeyi değiştirir. Dolayısıyla bütün durumlar

\[
 0\le g\le h\le8
\]

ile kapsanır. Eşit uç uzaklıklarına sahip çokgenler de kapsama girer. Toplam \(9+8+\cdots+1=45\) vardır. İkinci kod, dokuz sayının bütün sekizli altkümelerinin sıralı çiftlerini tek tek üretip iki diziyi bileşen bazında karşılaştırarak aynı 45 çifti doğrular.

**(a) Boyuttan bağımsız biçim.** \(n=2k+2\), izin verilen sıra sayısı \(k\) ve kaplar \((k-1,k-1,4)\) olduğunda aynı iki liste \(0\le g\le h<k\) ile tanımlanır. Yansıma sonrası yaprak sayısı \(k(k+1)/2\)'dir. İki listenin aynı indeksli terimleri yalnız \(g<i\le h\) aralığında farklı olabilir. \(h<k-1\) ise iki maksimum eşittir ve ortak destekli üçgen ikizkenardır. Bu sonlu ayrım, daha büyük boyutta bir yaprağın kendiliğinden kapanmasını sağlamaz.

## (a) Yaprakta hangi geometri kullanılıyor?

Temel olarak `../devam/guclu.py` ile oluşturulan ve `../devam/GEOMETRI.md` içinde çıkarılan maddeler kullanılır. Her gerçek çokgenin bir satırında eşit gerçek uzunluklara aynı sıra verilir. Eşikler sayısal sıraları, karşılaştırmalar iki sıranın sıkı düzenini belirtir. Bunlar her üçgende geçişlidir. Çevrimsel dört köşenin kesişen köşegen uzunlukları toplamı, karşılıklı iki kenar toplamından kesin büyüktür. Köşe yelpazeleri \(60^\circ\) dilimlere ayrılır ve bir üçgenin en uzun kenarı karşısındaki açı en az \(60^\circ\)'dir. Kaplar, çevreleyen çemberin destek kirişleri ve açılarının ek karşılaştırmaları önceki güçlü modelde uygulanır. İki uzun kolun simetrisi, zaten bu temel modelde bulunan \(|BA|\ge|BC|\) koşuluyla uyumludur.

Her yaprakta iki sıra listesi açıkça sabitlenir. \(r_{pv}\ge t\) eşik değişkenlerinin bir satırda basamaklar halinde sıralandığı temel modelde, bir sırayı \(t\)'ye sabitlemek için \(r_{pv}\ge t\) ve \(r_{pv}<t+1\) yeterlidir; uçtaki otomatik eşitsizlikler atlanır. Bu varsayımlar, iki tarafın bütün \(i\)'lerdeki zayıf sırası ve yukarıdaki güçlü model yaprak formülünün tamamını oluşturur.

## (a, d) Boş maddeye giden denetim

`model884.py` asıl üretimde her koldan çıkarılacak tek sırayı siler. Bağımsız üretim yayları ve temel geometri maddelerini başka kodla kurar. Sıra ikililerini altkümeleri listeleyerek elde eder. Değişkenlerin anlamları eşleştikten sonra her kök madde ve her ek birim maddenin çoklu kümesi karşılaştırılır. İspatlar, satır ve literal sırası değiştirilmiş bağımsız formül üzerinde sınanır.

CaDiCaL'in çıkardığı ikili DRAT izinden DRAT-trim, her gerekli eklemenin ters birim yayılımıyla elde edildiğini doğrular. Bir eklemenin olumsuzu geçici olarak varsayılır ve önceki maddelerle çelişki aranır. Son ekleme boş maddedir. LRAT-check, DRAT-trim'in verdiği açık birim gerekçelerini ikinci bir programla denetler. Sıkıştırılmış çekirdekler teslim için tekrar bu iki denetimden geçirilir. Bir çözücünün cevap metni veya bir sıralama tablosu sertifikanın yerine kullanılmaz.

Paket kökünden `python3 -B n20_884/dogrula.py --hepsi` bütün 45 yaprağın varlığını zorunlu kılar. `python3 -B n20_884/dogrula.py --dal 0 7` tek yaprağı tekrar oynatır. Python'un standart kütüphanesi, bir C99 derleyicisi ve önceki `devam/` ile `devir/` dizinleri yeterlidir. `uret.py` istenirse `python-sat` ile tek yaprakta yeni ham ispat arar.

**(d)** Tamamlanmış 45 aramanın ayrı ayrı ölçülen süreleri toplamı 288,47 saniyedir. En uzun arama \((g,h)=(8,8)\) için 51,217 saniye sürdü. Ham izlerin bağımsız denetimi `dogrulama.log`, aramalar `arama.log` içinde kayıtlıdır.
