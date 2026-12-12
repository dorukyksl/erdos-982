# Son ikizkenar yüzeyin tam ispatı

**(a, d)** $A=0,B=7,C=14$, kap uzunlukları $(7,7,6)$ ve $AB=BC>CA$ olsun. Bir köşe en az on uzaklık görür. Yalnız destek üçgeninin biçimi sabittir. Diğer on yedi köşenin hiçbirinin ayna görüntüsü olarak seçilmesi gerekmez.

**(a) Dallanma.** Karşıörnek varsayımında farklı yerel uzaklıkları, gerçek sayısal büyüklükleri sırasında, 0'dan başlayarak numarala. $d=AB=BC$ için $(a,b,c)=(r_A(d),r_B(d),r_C(d))$ yaz. Her desteğin önünde (d)'ye kadar yedi kenarlı bir kap vardır. Bu yüzden üç sıra da 6, 7 veya 8'dir. Aynı uzunluktaki iki kapın etiketleri ters çevrilebilir. $a\le c$ seçimi tam 18 olasılık bırakır.

$CA$ altı kenarlı kapın kirişidir ve $CA<d$. Gerekirse $(u,v)=(r_A(CA),r_C(CA))$ ile devam edilebilir. $5\le u<a, 5\le v<c$. Yalnız $a=c$ ise $u\le v$ de seçilebilir. Bu ikinci simetri, ilk yön seçiminden bağımsız ve fazladan bir eksen varsayımı gerektirmez. Kullanılan bütün yapraklar aşağıdadır. Üç basamaklı sayılar matematiksel sayı değeri olarak değil, yan yana yazılmış üç yerel sıra olarak okunmalıdır.

| Kök sıralar $(a,b,c)$ | Tamamlayan kanıt |
|---|---|
| 666, 667, 668, 676, 678, 686, 687, 688 | Her biri için izdüşüm modeliyle bir bütün yaprak. [Sekiz doğrulama](../n20_genel/ikiz_kisa_dogrulama.log) |
| 677, 767, 768, 778, 868, 878, 888 | Her biri için tüm çokgeni içeren disklerle bir bütün yaprak. |
| 787 | $(u,v)=(5,5),(5,6),(6,6)$ |
| 788 | $(u,v)=(5,5),(5,6),(5,7),(6,5),(6,6),(6,7)$ |
| 777 | $(u,v)=(5,5),(5,6)$ doğrudan. $(6,6)$ aşağıdaki yedi durumla. |

**(a)** Son satırın son durumunda $A$'dan $B$'ye yedi uzaklık sıkı artar ve son sıra 7'dir. Bu yedi eleman, $0,\ldots,7$ arasında tek bir seviyeyi atlar. Son değer 7 olduğundan atlanan değer $h\in\{0,1,2,3,4,5,6\}$'dır. Yedi olasılığın her biri `I777_66_mh` sertifikasıyla kapanır. Karşı uçta hangi seviyenin atlandığına hiçbir koşul konmaz.

**(a, d)** İlk satırdaki sekiz yaprakta ortak destekten ölçülen izdüşümler kullanılır. Diğer yapraklarda [kap içi kiriş aktarımı](../n20_875/IKIUCLU.md), [örtücü üçgenleme](../n20_875/GEOMETRI.md) ve burada açıkça verilen yerel sıra sınırları kullanılır. `ikiz776.py` birinci modeli ve sıraları cebirsel olarak ayrı yollarla sayan ikinci modeli verir. Üç basamaklı kökler için yedi elemanlı artan listelerin olası son değerleri, iki basamaklı alt kodlar için altı elemanlı listenin olası son değeri ve `m` yaprakları için yedi elemanlı altkümelerin tümleyenleri tekrar kontrol edilir. Birinci ve ikinci üretimin madde çoklu kümeleri eşleşir. DRAT-trim'in çıkardığı açık LRAT gerekçelerinin tamamı ayrı bir programla boş maddeye kadar denetlenir. [Kapsam envanteri](../N20_ENVANTER.log)
