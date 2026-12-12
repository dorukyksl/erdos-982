# (7,7,6) durumunda eşkenar destek üçgeni

**(a, d) Eşkenar destekli (7,7,6) 20-genlerin her birinde bir köşe en az on uzaklık görür.** 18 yaprağın tamamı bağımsız formülde boş maddeye kadar doğrulandı. Kayıt `eskenar_dogrulama.log` içindedir.

**(a)** Köşeler \(0,\ldots,19\) çevrim sırasında, üç seçili destek \((A,B,C)=(0,7,14)\) olsun. Bu not \(|AB|=|BC|=|CA|=d\) koşulunu kullanır. Çokgenin bir yansımayla kendisine gitmesini gerektirmez. Başka köşeler de aynı çevreleyen çembere değebilir.

Her köşeden en fazla dokuz uzaklık görüldüğünü varsayalım. Her satırda gerçek uzunluklara artan sırayla \(0,\ldots,8\) içinde numara verilir. Her destekten yedi kenarlı bir kap çıkar. Bu kapta artan yedi uzaklığın sonuncusu \(d\)'dir. Böylece \(h_U=r_U(d)\) için \(h_A,h_B,h_C\in\{6,7,8\}\). Etiket yansıması \(i\mapsto14-i\pmod {20}\), \(B\)'yi ve kap uzunluklarını korur, \(A,C\)'yi değiştirir. Bu yüzden \(h_A\le h_C\) seçilebilir. Altı sıralı uç çifti ve üç orta sıra, toplam 18 yaprak verir. Eşit sıralar dahil edilir.

**(a)** Her yaprak `../devam/guclu.py` ile kurulan zorunlu sıra, kesişen köşegen, üçgen, kap ve açısal sektör koşullarını içerir. Destek üçgeninin üç kenarı gerçek uzaklıklarda eşittir. Seçili \(h_U\) eşikleri de gerçek yerel sıralardır. Ek geometrik modelde her \(p\) desteğinin \(pO\) normal ekseni alınır. İki komşu kolda derinlik sıkı artar ve kollar eksenin farklı yanlarındadır. Her yatay kol izdüşümü dışa ilerlemeden içe dönüşe en fazla bir kez geçebilir. Bir adım dışa giderken karşı koldaki yüksek bir köşeden uzaklığı sıkı artırır. Eşkenar desteklerde iki uç aynı derinliktedir. Bir adım dışa gitmiyorsa karşı uç o adımın başlangıcını (d)'den daha uzakta görür. Bu çıkarımların ispatı `GEOMETRI.md` içindedir. Yaprak ispatları `primary` içinde kodlanan bu ilk koşulları kullanır.

**(a, d)** Tek yaprakta \(A,B,C\)'den \(d\)'nin görüldüğü sıraları sabitlemek, bütün diğer köşelere, gerçek koordinatlara ve aynı kaplardaki ara kirişlere ilişkin olasılıkları açık bırakır. Sayısal araçların gerçek çokgenlerden gelen atamaları dışlamaması gereken yön budur. Her yaprağın sonuç vermesi, o yapraktaki gerçek karşıörneği de eler.

**(d)** `eskenar_modeli.py` modelin asıl ve bağımsız üretimini içerir. İkinci üretim kapları destekleri atlayan iki sınır yolu olarak çıkarır. Temel model ve tüm ek maddeler çokluklarıyla karşılaştırılır. Bağımsız CNF'de birim yayılım yoluyla gerekçelendirilen DRAT çıkarımları, ardından açık LRAT gerekçeleri ayrı bir C programıyla denetlenir. Son madde boştur. `eskenar_arama.log` tamamlanmış 18 CaDiCaL aramasını listeler. Kontrol komutları bu dizinde çalıştırılabilir.

```sh
python3 -B projeksiyon_kontrol.py
python3 -B aciortay_kontrol.py
python3 -B eskenar_dogrula.py --hepsi
```

`--hepsi`, on sekiz kısa sertifikanın tamamının bulunmasını zorunlu kılar. `--dal 888` tek bir yaprak seçer. `eskenar_uret.py` ve `python-sat` ile yeniden ham ispat aranabilir. Teslim edilen çıkarımları kontrol etmek için Python'un standart kütüphanesi ve C99 derleyicisi yeterlidir.
