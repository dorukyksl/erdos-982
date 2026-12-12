# İki uzun kap arasında projeksiyon ve açıortay karşılaştırmaları

## (a) Üç desteğin herhangi birinden bakış

En küçük çevreleyen çemberin merkezini \(O\), yarıçapını \(R\) ve çevre sırasında seçilmiş üç desteği \(A,B,C\) olarak yazalım. Merkez destek üçgeninin içindedir. \(B\)'den çıkıp \(A\)'ya veya \(C\)'ye giden kapta bir köşe \(X\) için derinlik \(t_X=(X-B)\cdot (O-B)/R\) olsun. Yatay koordinat, \(BO\)'ya dik seçilir. İki koldaki iç noktaların yatay işaretleri zıttır. Bunun nedeni, \(BO\) ışınının destek üçgeninin içinde, \(BA\) ve \(BC\) arasında kalması ve aradaki kap köşelerinin uç kirişlerinin dış tarafında olmasıdır.

Kolun \(B\)'den uzağına doğru \(r_X=|BX|\) sıkı artar. \(BX\) ışınının \(BO\) ile yaptığı açı \(\phi_X\), çevrimsel ışın sırası nedeniyle sıkı azalır. Diskin \(B\)'deki teğeti, bütün diğer köşeleri açık iç yarı düzlemde tuttuğundan \(\phi_X<90^\circ\). Böylece \(t_X=r_X\cos\phi_X\) sıkı artar. Yükseklikler, iki ayrı kolun arasında eşit olabilir.

Bir kol boyunca yatay koordinatın eksenden uzaklığı sıfırdan başlayarak artabilir ve en fazla bir defa artıştan azalışa dönebilir. Dışbükey çokgenin sınırında bir doğrusal izdüşümün yerel minimum ve maksimumları küresel minimum ve maksimum kesitlerindedir. Eşit izdüşümlü komşular varsa aralarındaki kenar destek doğrusundadır. Kolun iç noktaları eksenin tek yanında, diğer kolun noktaları karşı yandadır. Bu yüzden kolun içinde bir azalışı yeniden artış izleyemez.

Örneğin \(Y,Z\) sağ kolda bu sıradaki ardışık iki köşe, \(X\) sol kolda olsun. \(t_X\le t_Y\) ve adım yatayda eksenden dışarı gidiyorsa \(|XZ|>|XY|\). Yatay ayrılık büyür, düşey ayrılık \(t_Y-t_X\)'ten \(t_Z-t_X\)'e sıkı artar. Yatay artış yoksa, \(Y\)'nin yatay uzaklığı sağ uç \(C\)'ninkinden az olamaz. Eğer \(|BA|\ge|BC|\) ise \(t_A\ge t_C\), çünkü çemberdeki bir \(U\) için \(t_U=|BU|^2/(2R)\). \(t_Y<t_C\) ve karşı işaretli yatay koordinatlar nedeniyle bu kez \(|AY|>|AC|\) zorunludur. Aynı sonuç iki kolun adları değiştirilerek de uygulanır.

Bütün \(X\)'ler diskte olduğundan \(t_X\ge |BX|^2/(2R)\). Böylece \(|BX|\ge|BU|\), diğer destek \(U\) için \(t_X\ge t_U\)'yu verir; öncül sıkıysa sonuç da sıkıdır. İki iç noktanın göreli derinliğini desteklerin yerel sıra karşılaştırmaları da belirleyebilir. \(O=\lambda_A A+\lambda_B B+\lambda_C C\), \(\sum\lambda=1\), \(\lambda_i>0\) olsun. Kareleri açınca

\[
2R(t_Y-t_X)=(\lambda_A+\lambda_C)(|BY|^2-|BX|^2)
 +\lambda_A(|AX|^2-|AY|^2)+\lambda_C(|CX|^2-|CY|^2)
\]

çıkar. Sağdaki üç fark negatif değilse \(t_X\le t_Y\); farklardan biri pozitifse \(t_X<t_Y\). `projeksiyon.py` her koldaki yatay adımları ve karşı kollardaki derinlik sıralarını bu sonuçlarla kısıtlar.

## (a) İçe dönen son ekin tükettiği sıra sayısı

\(Y\)'den sonraki sağ kol köşesi \(Z\) olsun. Yatay adım dışa gitmediğinde ve karşı koldaki \(X\) için \(t_X\ge t_Z\) olduğunda \(|XZ|<|XY|\). Yatay ayrılık artmazken düşey ayrılık sıkı azalır. Özel olarak \(|BA|\ge|BC|\) ise \(A\) yeterince derindedir. Yatayda içe giden ilk adımdan başlayarak \(A\)'ya uzaklıklar \(C\)'ye kadar sıkı azalır. \(Y\)'den \(C\)'ye \(\ell\) kenar kalıyorsa, o sırada \(|AC|\)'den daha büyük en az \(\ell\) ayrı \(A\)-uzaklığı gerekir. \(k\) seviyeli satırda \(r_A(C)\ge k-\ell\) ise bu adım zorunlu olarak dışa gider.

Aynı destek sırası altında \(|AY|\le|AC|\), \(Y\)'nin yatayda \(C\)'den daha içeride olduğunu gösterir. Yatay izdüşümün önce artıp sonra azalabilmesi ve son değerin kesin büyük olması, sonraki **her** \(Z\)'nin yatayda \(Y\)'den dışarıda kalmasını gerektirir. Dolayısıyla \(t_X\le t_Y\) olan her karşı kol noktası için \(|XZ|>|XY|\). Bu sonuçlar `tighten_projection` ile eklenir; `independent_tightening` aynı maddeleri diğer bir dolaşımla üretir. Rasyonel ve cebirsel kontrollerde serbest kapasite 19 olduğundan, yalnız kapasiteyi içeren \(k-\ell\) eşiği kontrol satırının kapasitesiyle hesaplanır.
