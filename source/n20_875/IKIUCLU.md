# Uzun kaptaki köşenin iki uçtan aktarımı

**(a)** U,V,W, merkezini içinde tutan destek üçgeni, X açık UV kapında olsun. Çevre açı özelliği ∠UXV≥π−∠UWV verir. Böylece \(\angle VUX+\angle UVX\le\angle UWV<\pi-\angle UWV=\angle VUW+\angle UVW\). En az bir uçta X ışını kirişe ilgili destek üçgeninin ışınından kesin daha yakındır. Örneğin ∠UVX<∠UVW ise V'den başlayıp W'ye kadar olan karşı yoldaki her Z≠V için |VZ|≤|VX|, |UZ|>|UX| sonucunu verir. İspat `GEOMETRI.md` içindeki azalan kosinüs hesabıdır. U'daki karşılaştırma ters yöndeki tüm karşı yayda aynı sonucu verir. X, U'dan V'ye doğru ilerlerken ∠VUX kesin azalır ve ∠UVX kesin artar; iki uçtan hangisinin seçildiğini bir eşikle temsil etmek mümkündür.

**(a) Uç seçiminin mesafe ile belirlenmesi.** Hatta

\[ |UX|\le |UW|\ \wedge\ |VZ|\le|VX|\quad\Longrightarrow\quad |UZ|>|UX|. \]

UVX çevrel yarıçapına \(R_X\), destek çemberininkine R diyelim. \(\sin\angle UXV\le\sin\angle UWV\) olduğundan sinüs teoremiyle \(R_X\ge R\). Öncül \(\sin\angle UVX=|UX|/(2R_X)\le|UW|/(2R)=\sin\angle UVW\) verir. Her iki açı dardır. Z≠W için ışın sırası \(\angle UVZ>\angle UVW\) verir. Z=W ise |UX|=|UW| ile |VW|≤|VX| birlikte olamaz, çünkü \(|UX|^2+|VX|^2\le |UV|^2<|UW|^2+|VW|^2\). Böylece tüm Z'ler ve öncüllerdeki eşitlikler kapsanır.

**(a) Başka bir karşı noktanın kullanımı.** U,V bütün P'yi kapsayan bir diskin temasları, X küçük kapta, W karşı tarafta ve ∠UWV dar ise aynı çıkarım sürer. U=(−s,0), V=(s,0), X üstte, W altta olsun. U,V ve bir Y=(x,y) noktasından geçen çemberin merkez yüksekliği \(t_Y=(x^2+y^2-s^2)/(2y)\)'dir. Bilinen diskin merkez yüksekliği t için \(t_X\le t\le t_W<0\) elde edilir. Son işaret W'nin dar açısındandır. Böylece \(R_X^2=s^2+t_X^2\ge s^2+t_W^2=R_W^2\). V'deki W açısı en az 90° ise X açısını zaten kesin aşar. Dar ise sinüs karşılaştırması uygulanır. ∠UWV dar olduğundan Z=W eşitlik sınırı önceki gibi korunur. Bu gözlem, çevrel üçgenlemenin her etkin kirişinde yeni W adaylarına izin verir.

**(a) Son formüldeki maddeler.** Ayırıcı K ve çocuk uç V için U=K, W=öteki ana uç alınır. Uzunluk en az dört olan her etkin alt aralıkta ve her kök aralıkta, her iki gezinme yönünde bütün karşı W'ler de denenir. Bu bir güçlendirmedir; daha kısa alt aralıkları bu ek taramanın dışında bırakmak gerçek çokgen atamalarını kaybettirmez. Alt aralık kirişinin etkinliği ve H(W;U,V)'nin yanlışlığı gerekli çıkarımın öncülleridir. Asıl destek W olan kök aralıkta dar açı zaten bilindiğinden H öncülüne gerek yoktur.

Her uygun X ve Z için \((|UW|<|UX|)\lor (|VX|<|VZ|)\lor(|UX|<|UZ|)\) eklenir. Öncül gerektiren yerde bu maddeye etkinlik seçicisinin negatifi ve/veya H(W;U,V) eklenir. Böylece eşit yarıçaplar, çember üzerinde fazladan temaslar ve çokgenin bütün seçilebilir üçgenlemeleri korunur. `son875.py` ilk programı kullanarak CNF üretir, ikinci uygulama alt aralıkların iç ve dış kümeleri ile U'yu geçmeyen V→W yolunu ayrı bir yöntemle kurar.
