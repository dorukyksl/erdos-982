# (8,7,5) dalının tamamında en az on uzaklık

**(a, d) Teorem.** Merkezi içlerinde tutan üç çevreleyen çember desteği arasında 8, 7 ve 5 çokgen kenarı bulunan her sıkı dışbükey 20-genin bir köşesi en az on farklı uzaklık görür. Adlandırmada A=0, B=8, C=15 alınır. AB, BC, CA sırasıyla 8, 7, 5 kenarlık kapların kirişleridir. En büyük desteğin açısına ilişkin bir normalizasyon gerekmez.

| Sertifika | Karşıörnek için ele alınan ek koşul | Boolean değişken | Madde |
|---|---|---:|---:|
| `side2.brat.gz` | CA ≥ AB ve CA ≥ BC | 10.640 | 275.750 |
| `F12.brat.gz` | BC ≥ CA ≥ AB | 10.859 | 175.474 |
| `T10.brat.gz` | BC ≥ AB ≥ CA | 20.093 | 329.660 |
| `T02.brat.gz` | AB > CA ≥ BC | 20.093 | 329.661 |
| `R01.brat.gz` | AB > BC > CA | 20.093 | 358.630 |

**(a) Ayrımın eksiksizliği.** CA veya BC en uzun kirişler arasındaysa ilk üç satırdan biri uygulanır. Aksi halde AB her ikisinden de kesin büyüktür. Kalan iki kirişin CA ≥ BC ve BC > CA durumları son iki satıra girer. Bu nedenle eşitlikler dahil tüm destek üçgenleri kapsanır.

**(a) Geometri.** Her satırda söz konusu gerçek çokgenin her köşesi en çok dokuz uzaklık görseydi artan uzaklık sıraları 0–8 ile temsil edilebilirdi. `GEOMETRI.md` bu sıraları taşıyan bütün çokgenlerin neden modellere dahil olduğunu açıklar. Çevreleyen diskler içindeki kaplar özyinelemeli olarak üçgenlenir, üçüncü köşe için tüm seçenekler korunur. Açısal orta noktaların ve kapalı çap disklerinin kesin karşılaştırmaları uzaklık sıralarıyla bağlanır. Son satırda `IKIUCLU.md` içindeki kiriş aktarımı eklenir. Her etkin, yeterince uzun kapta, sadece seçili üçüncü destekle sınırlı kalmadan karşı zincirdeki dar açı gören köşelerin tümü kullanılabilir. Bu, uzun kirişin iki kısa komşu kirişten de büyük olduğu son durumun ispatını verir.

**(a, d) Çelişki ve tekrar.** Her satırın bütün madde çoklu kümesi bağımsız bir ikinci programla geometriden yeniden kurulur. Madde ve literal sıraları değiştirilir. DRAT-trim bu formülde ispat çekirdeğini boş maddeye kadar denetler; üretilen LRAT'ta birim ve çelişki gerekçeleri açıkça verilir. Ayrı `lrat-check` programı gerekçeleri doğrular. İlk satır tümüyle RUP'tur. Diğer izlerde RAT adımlarında pivotun tersini içeren etkin maddelerle oluşan çözümleyiciler de denetlenir. Böylelikle yalnızca soyut bir uzaklık tablosu ve çözücü çıkış kodu kullanılarak sonuç çıkarılmaz.

- `python3 -B dogrula.py` ile beş sertifika, `python3 -B dogrula.py R01` ile yalnızca son dal denetlenir. Python standart kütüphanesi ve bir C derleyici yeterlidir. Bir üst dizindeki devir ve devam kodları ortak temel modeldir.
- `python3 -B uret.py R01 ilk.cnf` ve `python3 -B uret.py R01 ikinci.cnf --bagimsiz` iki formülü üretir. Yeni bir ham iz için `kissat ilk.cnf ham.brat` kullanılabilir. İlk satırın izini CaDiCaL 1.9.5, diğerlerini Kissat 4.0.4 üretti. Çözücü süreleri ve birincil girdi özetleri `arama.log` içindedir.
- `python3 -B fdt_kontrol.py`, iki düzgün üçgenlemede ve rasyonel bir çokgende son modelin geometri maddelerini kontrol eder. Rasyonel çokgenin bütün çevreleyen üçgenleri hem çember merkezlerinden hem çember determinantlarından hesaplanır. Bu örnekler genel kapsama ispatını tamamlayan pozitif kontrollerdir.
