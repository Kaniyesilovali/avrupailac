# -*- coding: utf-8 -*-
"""Blog yazıları. build.py tarafından içe aktarılır.

Her yazı:
  slug, title (H1), seo_title, desc (meta), date (YYYY-AA-GG), cat,
  summary (yazının başındaki "Kısaca" kutusu),
  sections: [(H2 başlığı, HTML)],
  faqs: [(soru, cevap)],
  products: ilgili ürün slug'ları (build.py'deki PRODUCTS içinden).
Yazılar blog/ klasöründe yayınlandığı için ürün linkleri ../urun/... şeklindedir.
Doz bilgisi yazılmaz; tedavi kararı her zaman veteriner hekime bırakılır.
"""

POSTS = [
    dict(
        slug="kopeklerde-osteoartrit-belirtileri-ve-tedavisi",
        title="Köpeklerde Osteoartrit: Belirtiler, Tanı ve Tedavi Seçenekleri",
        seo_title="Köpeklerde Eklem Kireçlenmesi (Osteoartrit)",
        desc="Köpeklerde osteoartrit (eklem kireçlenmesi) nedir, hangi belirtilerle fark edilir, nasıl teşhis edilir? Kilo kontrolü, egzersiz ve ağrı yönetimi seçenekleri.",
        date="2026-12-10", cat="Ağrı ve Osteoartrit",
        summary="Osteoartrit, eklem kıkırdağının zamanla aşınmasıyla ilerleyen ve kronik ağrıya yol açan bir eklem hastalığıdır. Kalkarken zorlanma, merdivenden kaçınma ve yürüyüşe isteksizlik en sık belirtilerdir. Tedavi; kilo kontrolü, düzenli ve kontrollü egzersiz ile veteriner hekimin planladığı ağrı yönetiminin bir arada uygulanmasına dayanır.",
        sections=[
            ("Osteoartrit nedir?",
             "<p>Osteoartrit (halk arasında eklem kireçlenmesi), eklem yüzeylerini kaplayan kıkırdağın zamanla bozulduğu, eklem çevresinde iltihap ve kemik çıkıntılarının geliştiği ilerleyici bir hastalıktır. Kıkırdak hasarı geri dönmez; ancak ağrı ve hareket kısıtlılığı doğru yönetimle büyük ölçüde kontrol altına alınabilir.</p>"
             "<p>Köpeklerde en sık kalça, diz, dirsek ve omuz eklemlerinde görülür. Hastalık yavaş ilerlediği için belirtiler çoğu zaman “yaşlandı, ondan” diye gözden kaçar.</p>"),
            ("Hangi belirtilere dikkat etmeli?",
             "<ul><li>Yattığı yerden kalkarken zorlanma, özellikle sabahları veya uzun dinlenmeden sonra</li>"
             "<li>Merdiven çıkmaktan, arabaya ya da koltuğa atlamaktan kaçınma</li>"
             "<li>Yürüyüşlerin kısalması, geride kalma, oyuna isteksizlik</li>"
             "<li>Bir ayağını daha az kullanma veya topallama</li>"
             "<li>Eklemleri yalama, dokunulduğunda huzursuzlanma ya da hırlama</li>"
             "<li>Arka bacaklarda kas kaybı</li></ul>"
             "<p>Bu belirtilerden biri bile birkaç haftadır devam ediyorsa veteriner hekim muayenesi için yeterli bir nedendir.</p>"),
            ("Risk faktörleri",
             "<p>İleri yaş en önemli risk faktörüdür, ancak osteoartrit genç köpeklerde de görülebilir. Büyük ve dev ırklar, fazla kilolu köpekler, kalça veya dirsek displazisi olanlar ve geçmişte çapraz bağ yırtılması gibi eklem yaralanması geçirenler daha yüksek risk taşır.</p>"),
            ("Tanı nasıl konur?",
             "<p>Veteriner hekim; yürüyüşü gözlemler, eklemleri tek tek muayene ederek ağrı, şişlik ve hareket açıklığını değerlendirir. Gerekirse röntgen ile eklemdeki değişiklikler görüntülenir. Evde çektiğiniz kısa yürüyüş videoları muayenede çok işe yarar; çünkü köpekler klinikte heyecandan topallığı gizleyebilir.</p>"),
            ("Tedavide neler yapılır?",
             "<p>Osteoartrit tek bir ilaçla değil, birkaç yöntemin birlikte uygulanmasıyla yönetilir:</p>"
             "<ul><li><strong>Kilo kontrolü:</strong> Fazla kilolu köpeklerde birkaç kilonun bile verilmesi eklem yükünü ve ağrıyı belirgin şekilde azaltır.</li>"
             "<li><strong>Kontrollü egzersiz:</strong> Uzun ve yorucu tek bir yürüyüş yerine günde birkaç kısa yürüyüş; uygunsa yüzme.</li>"
             "<li><strong>Ağrı yönetimi:</strong> Veteriner hekim; non-steroid antiinflamatuvar ilaçlar (NSAİİ) veya sinir büyüme faktörünü (NGF) hedefleyen monoklonal antikorlar gibi seçenekleri köpeğin yaşına, böbrek-karaciğer durumuna ve diğer ilaçlarına göre değerlendirir.</li></ul>"
             "<p>NGF hedefli tedavilere örnek olarak <a href=\"../urun/librela.html\">Librela (bedinvetmab)</a> verilebilir. Ayda bir kez deri altına uygulanır; uygun güç köpeğin vücut ağırlığına göre veteriner hekim tarafından seçilir.</p>"),
            ("Evde nasıl destek olabilirsiniz?",
             "<ul><li>Kaygan zeminlere halı veya kaymaz paspas serin.</li>"
             "<li>Koltuk ve araba için rampa kullanın, merdivenleri sınırlayın.</li>"
             "<li>Ortopedik, kenarları alçak bir yatak tercih edin.</li>"
             "<li>Tırnakları kısa tutun; uzun tırnak basışı bozar.</li>"
             "<li>Köpeğinizin günlük hareketini not edin; tedaviye yanıtı değerlendirmede hekiminize yardımcı olur.</li></ul>"),
        ],
        faqs=[
            ("Köpeklerde osteoartrit tamamen iyileşir mi?", "Hayır, kıkırdakta oluşan hasar geri dönmez. Ancak kilo kontrolü, egzersiz düzenlemesi ve uygun ağrı tedavisiyle köpeklerin büyük kısmı rahat ve hareketli bir yaşam sürdürebilir."),
            ("Osteoartrit sadece yaşlı köpeklerde mi görülür?", "En sık yaşlı köpeklerde görülür; fakat displazisi olan, fazla kilolu veya eklem yaralanması geçirmiş genç köpeklerde de gelişebilir."),
            ("Köpeğime evdeki ağrı kesicilerden verebilir miyim?", "Hayır. İnsanlar için kullanılan bazı ağrı kesiciler köpeklerde ciddi zehirlenmelere yol açabilir. Ağrı tedavisi mutlaka veteriner hekim tarafından planlanmalıdır."),
        ],
        products=["librela", "librela"],
    ),
    dict(
        slug="kedilerde-osteoartrit-sessiz-agri",
        title="Kedilerde Osteoartrit: Sessiz Ağrıyı Nasıl Fark Edersiniz?",
        seo_title="Kedilerde Osteoartrit: Belirtiler ve Tedavi",
        desc="Kediler eklem ağrısını saklar. Yükseğe atlamama, kum kabı dışına tuvalet ve tüy bakımında azalma gibi osteoartrit belirtilerini ve yönetim yollarını öğrenin.",
        date="2026-12-10", cat="Ağrı ve Osteoartrit",
        summary="Kedilerde osteoartrit oldukça yaygındır, ancak kediler ağrıyı topallayarak değil davranış değişiklikleriyle gösterir. Yükseğe atlamayı bırakma, kum kabının dışına tuvalet yapma, tüy bakımını azaltma ve daha çok saklanma önemli işaretlerdir. Veteriner hekim muayenesiyle başlayan tedavi, ortam düzenlemesi ve ağrı yönetimini birlikte içerir.",
        sections=[
            ("Kedilerde osteoartrit neden gözden kaçar?",
             "<p>Kediler doğaları gereği ağrılarını belli etmezler ve köpekler gibi yürüyüşe çıkarılmadıkları için hareket kısıtlılığı kolay fark edilmez. Araştırmalar, ileri yaştaki kedilerin büyük çoğunluğunda eklemlerde dejeneratif değişiklik bulunduğunu, ancak bunların yalnızca küçük bir kısmının teşhis aldığını göstermektedir.</p>"),
            ("Dikkat edilmesi gereken davranış değişiklikleri",
             "<ul><li>Pencere kenarı, koltuk veya yatak gibi yüksek yerlere eskisi kadar atlamama ya da atlamadan önce tereddüt etme</li>"
             "<li>Aşağı inerken “kayarak” veya basamak basamak inme</li>"
             "<li>Kum kabının dışına tuvalet yapma (yüksek kenarlı kaba girmek ağrılı olabilir)</li>"
             "<li>Özellikle sırt ve arka bacaklarda tüy bakımının azalması, tüylerin keçeleşmesi</li>"
             "<li>Tırnak törpüleme davranışının azalması, tırnakların uzaması</li>"
             "<li>Daha fazla uyuma, saklanma, okşanmaktan veya kucağa alınmaktan hoşlanmama</li></ul>"),
            ("Tanı nasıl konur?",
             "<p>Kedilerde muayene sırasında topallık nadiren görülür. Bu yüzden sizin evde gözlemledikleriniz tanının en önemli parçasıdır. Veteriner hekim eklemleri muayene eder, gerekirse röntgen çeker. Evde kedinizin atlarken, merdivenden inerken ya da yürürken çekilmiş kısa videoları muayeneye götürmeniz faydalı olur.</p>"),
            ("Tedavi ve yönetim",
             "<p>Kediler birçok ilaca köpeklerden farklı tepki verir; bu nedenle ağrı tedavisi kediye özel olarak planlanmalıdır. Seçeneklerden biri, sinir büyüme faktörünü (NGF) hedefleyen kedi tipi monoklonal antikor <a href=\"../urun/solensia.html\">Solensia (frunevetmab)</a>dır. Ayda bir kez deri altına uygulanır ve klinikte yapılan enjeksiyonla verilir.</p>"
             "<p>Kilo fazlası olan kedilerde kontrollü kilo kaybı da ağrıyı azaltmada önemli rol oynar.</p>"),
            ("Evde yapabileceğiniz düzenlemeler",
             "<ul><li>Alçak kenarlı, girişi kolay bir kum kabı kullanın; birden fazla katlı evde her katta bir kum kabı bulundurun.</li>"
             "<li>Sevdiği yüksek noktalara basamak, puf veya rampa koyun.</li>"
             "<li>Mama ve su kaplarını kolay ulaşılabilir yerlere alın.</li>"
             "<li>Yumuşak ve sıcak bir yatak sağlayın.</li>"
             "<li>Kendi bakamadığı bölgeleri nazikçe tarayarak tüy bakımına yardım edin.</li></ul>"),
        ],
        faqs=[
            ("Kedim topallamıyor, yine de osteoartriti olabilir mi?", "Evet. Kedilerde osteoartrit çoğunlukla topallıkla değil; yükseğe atlamama, kum kabı dışına tuvalet ve tüy bakımında azalma gibi davranış değişiklikleriyle kendini gösterir."),
            ("Kedime köpek için verilen ağrı kesiciyi verebilir miyim?", "Hayır. Kediler birçok ilacı köpeklerden farklı metabolize eder; köpek veya insan ilaçları kedilerde ciddi zehirlenmelere yol açabilir. Tedaviyi veteriner hekiminiz belirlemelidir."),
            ("Solensia ne sıklıkla uygulanır?", "Solensia ayda bir kez deri altına uygulanır. Tedaviye devam kararı ve uygulama planı veteriner hekim tarafından verilir."),
        ],
        products=["solensia"],
    ),
    dict(
        slug="kopeklerde-kasinti-ve-atopik-dermatit",
        title="Köpeklerde Kaşıntı ve Atopik Dermatit: Nedenleri ve Tedavi Yolları",
        seo_title="Köpeklerde Kaşıntı ve Atopik Dermatit Tedavisi",
        desc="Köpeğiniz sürekli kaşınıyor, patilerini yalıyor mu? Pire, besin alerjisi, atopik dermatit ve kulak enfeksiyonları gibi kaşıntı nedenleri ile tedavi seçenekleri.",
        date="2026-12-10", cat="Dermatoloji ve Kulak",
        summary="Köpeklerde kronik kaşıntının en sık nedenleri pire alerjisi, besin alerjisi ve atopik dermatittir; bunlara sıklıkla bakteri veya maya (Malassezia) enfeksiyonları eşlik eder. Tanı, diğer nedenlerin sırayla elenmesiyle konur. Tedavi; kaşıntının kontrolü, enfeksiyonların giderilmesi ve deri bariyerinin desteklenmesinden oluşur.",
        sections=[
            ("Kaşıntının sık nedenleri",
             "<ul><li><strong>Pire alerjisi:</strong> Tek bir pire ısırığı bile alerjik köpekte yoğun kaşıntı yapabilir; genellikle bel ve kuyruk dibinde belirgindir.</li>"
             "<li><strong>Besin alerjisi:</strong> Mamadaki bir proteine karşı gelişir; yıl boyu süren kaşıntı ve tekrarlayan kulak sorunlarıyla görülebilir.</li>"
             "<li><strong>Atopik dermatit:</strong> Ev tozu akarı, polen gibi çevresel alerjenlere karşı gelişen kalıtsal yatkınlıklı bir deri hastalığıdır.</li>"
             "<li><strong>Enfeksiyonlar ve parazitler:</strong> Bakteriyel deri enfeksiyonları, Malassezia mayası ve uyuz gibi parazitler kaşıntıyı başlatabilir veya şiddetlendirebilir.</li></ul>"),
            ("Atopik dermatit belirtileri",
             "<ul><li>Patileri sürekli yalama veya ısırma, pati aralarında kızarıklık ve kahverengi renk değişimi</li>"
             "<li>Yüzünü yere veya mobilyalara sürtme</li>"
             "<li>Koltuk altı, kasık ve karın bölgesinde kızarıklık</li>"
             "<li>Tekrarlayan kulak iltihabı</li>"
             "<li>Zamanla deride kalınlaşma ve koyulaşma</li></ul>"
             "<p>Belirtiler genellikle 6 ay ile 3 yaş arasında başlar ve bazı köpeklerde mevsimsel olarak artar.</p>"),
            ("Tanı nasıl konur?",
             "<p>Atopik dermatit için tek bir kesin test yoktur. Veteriner hekim önce pire ve diğer parazitleri, deri ve kulak enfeksiyonlarını araştırır; gerekirse birkaç hafta süren eliminasyon diyetiyle besin alerjisini dışlar. Geriye kalan durumda atopik dermatit tanısı konur.</p>"),
            ("Tedavi seçenekleri",
             "<p>Atopik dermatit genellikle ömür boyu yönetim gerektirir. Tedavi köpeğe göre şekillenir:</p>"
             "<ul><li><strong>Kaşıntının kontrolü:</strong> Kaşıntı sinyalinde rol oynayan interlökin-31'i (IL-31) hedefleyen <a href=\"../urun/cytopoint.html\">Cytopoint (lokivetmab)</a>, deri altına tek enjeksiyonla uygulanır ve etkisi genellikle 4–8 hafta sürer.</li>"
             "<li><strong>Kulak iltihabı:</strong> Dış kulak iltihabında hekimin önerisiyle <a href=\"../urun/easotic.html\">Easotic</a> gibi kombine kulak preparatları kullanılabilir.</li>"
             "<li><strong>Deri bariyerinin desteklenmesi:</strong> Omega-3 ve omega-6 yağ asitleri içeren <a href=\"../urun/megaderm.html\">Megaderm</a> gibi tamamlayıcılar ve uygun şampuanlar deri bariyerini destekler.</li>"
             "<li><strong>Düzenli pire koruması:</strong> Alerjik köpeklerde pire koruması yıl boyu aksatılmamalıdır.</li></ul>"),
            ("Kediler için kısa not",
             "<p>Kedilerde de kronik alerjik dermatit görülür; yüz ve boyunda kaşıntı, kabuklanma ve aşırı yalamaya bağlı tüy kaybı tipik bulgulardır. Kedilerde kullanılan seçeneklerden biri siklosporin içeren <a href=\"../urun/atopica-kedi.html\">Atopica oral solüsyondur</a>. Kedilere köpek ürünleri kullanılmamalıdır.</p>"),
        ],
        faqs=[
            ("Köpeğimin kaşıntısı mevsimsel, bu atopik dermatit mi?", "Mevsimsel kaşıntı polen gibi çevresel alerjenlere bağlı atopik dermatiti düşündürür; ancak pire ve enfeksiyonlar da mevsimsel artabilir. Kesin değerlendirme için veteriner hekim muayenesi gerekir."),
            ("Cytopoint'in etkisi ne kadar sürer?", "Tek bir deri altı enjeksiyonun etkisi genellikle 4–8 hafta sürer. Tekrar uygulama zamanını veteriner hekiminiz köpeğinizin yanıtına göre belirler."),
            ("Mama değiştirmek kaşıntıyı geçirir mi?", "Yalnızca besin alerjisi olan köpeklerde. Bunu anlamak için veteriner hekim gözetiminde, birkaç hafta boyunca başka hiçbir yiyecek verilmeden uygulanan bir eliminasyon diyeti gerekir."),
        ],
        products=["cytopoint", "megaderm", "easotic"],
    ),
    dict(
        slug="kopeklerde-leishmaniasis",
        title="Köpeklerde Leishmaniasis (Kala-azar): Belirtiler, Tedavi ve İlaçlar",
        seo_title="Köpeklerde Leishmaniasis: Belirtiler ve Tedavi",
        desc="Köpeklerde leishmaniasis nasıl bulaşır, belirtileri nelerdir, nasıl tedavi edilir? Türkiye ve Kıbrıs'taki yaygınlık verileri, tedavide kullanılan ilaçlar ve korunma.",
        date="2026-12-10", updated="2026-12-11", cat="Antiparaziter",
        summary="Leishmaniasis, tatarcık (kum sineği) ısırığıyla bulaşan Leishmania infantum parazitinin neden olduğu, Türkiye ve Kıbrıs dahil Akdeniz havzasında yaygın bir köpek hastalığıdır. Tüy dökülmesi, deri yaraları, tırnak uzaması, kilo kaybı ve böbrek sorunları başlıca belirtilerdir. Tedavi edilen köpeklerin çoğu klinik olarak iyileşir; ancak parazit genellikle vücuttan tamamen temizlenmez ve ömür boyu takip gerekir.",
        sections=[
            ("Leishmaniasis nedir, nasıl bulaşır?",
             "<p>Leishmaniasis, Leishmania infantum adlı tek hücreli bir parazitin neden olduğu, köpeklerde deriyi, böbrekleri ve iç organları etkileyen kronik bir hastalıktır. Köpeğe enfekte <strong>tatarcık</strong> (kum sineği, Phlebotomus) ısırığıyla bulaşır. Sivrisinekle bulaşmaz.</p>"
             "<p>Tatarcıklar sivrisinekten küçüktür, sessiz uçar ve en çok alacakaranlıkta ve gece aktiftir. Sıcak iklim nedeniyle Türkiye'nin Ege ve Akdeniz kıyılarında ve Kıbrıs'ta ilkbahardan sonbahara kadar etkindirler.</p>"
             "<p>Hastalık zoonotiktir, yani insanlarda da görülebilir. Ancak insana da tatarcık ısırığıyla bulaşır; köpekle normal temas bulaş yolu değildir.</p>"),
            ("Türkiye ve Kıbrıs'ta ne kadar yaygın?",
             "<p>Leishmaniasis Türkiye'de ve Kıbrıs'ta endemiktir; görülme sıklığı bölgeye göre büyük farklılık gösterir. Türkiye'de yapılan çalışmalarda köpeklerde antikor pozitifliği %2,5 ile %46 arasında değişir ve ortalama yaklaşık %15,8 olarak bildirilmiştir. Kuzey Kıbrıs'ta 2016'da test edilen 281 köpeğin %3,55'i pozitif bulunmuştur.</p>"
             "<table><thead><tr><th>Bölge</th><th>Bulgu</th><th>Kaynak</th></tr></thead><tbody>"
             "<tr><td>Türkiye geneli</td><td>Çalışmalara göre %2,5–46; ortalama ~%15,8</td><td>Özbel ve ark., Türkiye Parazitoloji Dergisi'nde aktarıldığı şekliyle</td></tr>"
             "<tr><td>Muğla</td><td>131 köpeğin 49'u (%37,4) seropozitif</td><td>Türkiye Parazitoloji Dergisi, 2020</td></tr>"
             "<tr><td>İstanbul</td><td>94 sahipli köpeğin %1,06'sı seropozitif</td><td>Cumhuriyet Üniv. Sağlık Bilimleri Enst. Dergisi</td></tr>"
             "<tr><td>Kuzey Kıbrıs</td><td>281 köpeğin 10'u (%3,55) seropozitif; bunların 4'ünde belirti var</td><td>Türkiye Parazitoloji Dergisi, 2016</td></tr>"
             "<tr><td>Kuzey Kıbrıs (çalışmalar arası)</td><td>%1,9–13,2</td><td>Kıbrıs protozoon hastalıkları derlemesi, 2020</td></tr>"
             "</tbody></table>"
             "<p>Bu oranlar farklı yıllarda, farklı testlerle ve farklı köpek gruplarında ölçüldüğü için birebir karşılaştırılamaz. Ortak sonuç şudur: Ege, Akdeniz ve Kıbrıs'ta yaşayan köpekler risk altındadır ve düzenli tarama önemlidir.</p>"),
            ("Leishmaniasis belirtileri nelerdir?",
             "<p>Enfekte köpeklerin bir kısmı aylarca, hatta yıllarca belirti göstermez. Kuzey Kıbrıs çalışmasında da pozitif köpeklerin yarısından azında belirti vardı. Hastalık geliştiğinde en sık görülen bulgular şunlardır:</p>"
             "<ul><li>Göz çevresinde “gözlük” şeklinde tüy dökülmesi, kulak uçlarında ve burunda yaralar</li>"
             "<li>Kuru, kepekli deri</li>"
             "<li>Tırnakların anormal uzaması</li>"
             "<li>İştah olduğu hâlde kilo kaybı, kas erimesi, halsizlik</li>"
             "<li>Lenf düğümlerinde büyüme</li>"
             "<li>Burun kanaması, göz iltihabı</li>"
             "<li>İleri dönemde böbrek yetmezliği: çok su içme, çok idrara çıkma</li></ul>"
             "<p>Bu belirtilerin birçoğu başka hastalıklarda da görülür. Tanıyı yalnızca veteriner hekim koyabilir.</p>"),
            ("Leishmaniasis nasıl teşhis edilir?",
             "<p>Veteriner hekim kan testleriyle Leishmania antikorlarını (serolojik test) ve gerekirse PCR ile parazitin kendisini araştırır. Tanı konduktan sonra kan sayımı, biyokimya ve idrar testleriyle, özellikle böbrek değerleri ve idrarda protein kaybı ölçülerek hastalığın evresi belirlenir.</p>"
             "<p>Uluslararası LeishVet grubu hastalığı dört evrede sınıflandırır. Evre, tedavinin seçimini ve köpeğin uzun vadeli durumunu (prognoz) belirleyen en önemli bilgidir:</p>"
             "<table><thead><tr><th>Evre</th><th>Genel tablo</th><th>Prognoz</th></tr></thead><tbody>"
             "<tr><td>I — Hafif</td><td>Lenf düğümü büyümesi veya hafif deri bulguları; böbrek değerleri normal</td><td>İyi</td></tr>"
             "<tr><td>II — Orta</td><td>Yaygın deri bulguları, kilo kaybı, kan değerlerinde hafif bozukluk</td><td>İyi–orta</td></tr>"
             "<tr><td>III — Ağır</td><td>II. evre bulgularına ek olarak böbrek veya göz tutulumu</td><td>Orta–kötü</td></tr>"
             "<tr><td>IV — Çok ağır</td><td>İleri böbrek yetmezliği, ağır protein kaybı</td><td>Kötü</td></tr>"
             "</tbody></table>"),
            ("Leishmaniasis tedavisi nasıl yapılır?",
             "<p>Leishmaniasis tedavisi, parazitin çoğalmasını baskılayan iki ilacın birlikte kullanılmasına dayanır ve hastalığın evresine göre veteriner hekim tarafından planlanır. Güncel uluslararası kılavuzlar, ilk seçenek olarak meglumin antimonyat veya miltefosinin allopurinol ile birlikte kullanılmasını önerir.</p>"
             "<table><thead><tr><th>İlaç</th><th>Nasıl verilir</th><th>Tedavideki yeri</th></tr></thead><tbody>"
             "<tr><td>Meglumin antimonyat</td><td>Enjeksiyon</td><td>Allopurinol ile birlikte ilk seçenek</td></tr>"
             "<tr><td>Miltefosin (<a href=\"../urun/milteforan.html\">Milteforan</a>)</td><td>Ağızdan, yemekle</td><td>Allopurinol ile birlikte ilk seçenek; tek başına önerilmez</td></tr>"
             "<tr><td>Allopurinol</td><td>Ağızdan, uzun süreli</td><td>Parazit çoğalmasını baskılar; aylarca sürdürülür</td></tr>"
             "</tbody></table>"
             "<p>Dünya Veteriner Dermatoloji Birliği'nin (WAVD) 2025 uzlaşı raporu, miltefosin–allopurinol ve meglumin antimonyat–allopurinol kombinasyonlarını birinci basamak tedavi olarak değerlendirir ve miltefosinin tek başına kullanılmamasını önerir. Hangi kombinasyonun seçileceği; köpeğin evresine, böbrek durumuna ve ilaca erişime göre hekim tarafından belirlenir.</p>"
             "<p>Tedavi sırasında kusma ve ishal gibi sindirim sistemi yan etkileri görülebilir; allopurinol uzun kullanımda idrar yolunda kristal ve taş oluşumuna yol açabilir. Bu nedenle tedavi boyunca düzenli kan ve idrar kontrolü yapılır. İlaçların ayrıntıları için <a href=\"milteforan-nedir.html\">Milteforan nedir?</a> rehberimize bakabilirsiniz.</p>"),
            ("Leishmania ilacı nereden bulunur?",
             "<p>Miltefosin içeren Milteforan, Türkiye'de bulmakta zorlanılan veteriner ilaçlarından biridir. Avrupa İlaç'ta Milteforan'ın 60 ml ve 90 ml ambalajları için stok ve fiyatı WhatsApp'tan sorabilir, Kıbrıs'a gelmeden ayırtabilir ve Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alabilirsiniz.</p>"
             "<p>Kaç şişe gerektiği köpeğin kilosuna ve hekimin planladığı tedaviye göre değişir. Tedavinin tamamı için gereken miktarı tek seferde ayırabiliriz. Ayrıntılar için <a href=\"../urun/milteforan.html\">Milteforan ürün sayfasına</a> ve <a href=\"../turkiyede-bulunmayan-veteriner-ilaclari.html\">Türkiye'de bulunmayan veteriner ilaçları</a> sayfasına bakabilirsiniz.</p>"),
            ("Leishmaniasis tamamen iyileşir mi?",
             "<p>Tedavi edilen köpeklerin çoğu klinik olarak iyileşir: deri bulguları geriler, kilo ve enerji geri gelir. Ancak LeishVet kılavuzuna göre parazit genellikle vücuttan tamamen temizlenmez ve hastalık yıllar sonra tekrarlayabilir. Bu yüzden tedavi sonrası düzenli kontroller ömür boyu sürdürülür.</p>"
             "<p>Uzun vadeli durumu en çok böbrekler belirler. Erken evrede tanı konan ve böbrekleri sağlam olan köpekler genellikle uzun ve iyi bir yaşam sürer.</p>"),
            ("Köpeğim uyutulmak zorunda mı?",
             "<p>Hayır, leishmaniasis tanısı tek başına uyutma gerekçesi değildir. Erken ve orta evrede tanı konan köpeklerin büyük kısmı tedaviye iyi yanıt verir. Uyutma kararı yalnızca ileri böbrek yetmezliği gibi tedaviye yanıt vermeyen çok ağır durumlarda, hekim ve sahip tarafından birlikte değerlendirilir.</p>"),
            ("Leishmaniasis'ten nasıl korunulur?",
             "<p>En etkili korunma, tatarcık ısırığını önlemektir. Önlemler birlikte uygulandığında en iyi sonucu verir:</p>"
             "<ol><li><strong>Kovucu ürünler:</strong> Veteriner hekiminizin önereceği tatarcık kovucu tasma veya damla (spot-on) ürünleri, sezon boyunca aksatmadan kullanın.</li>"
             "<li><strong>Akşam saatleri:</strong> Gün batımından gün doğumuna kadar köpeğinizi mümkünse içeride tutun.</li>"
             "<li><strong>Ortam:</strong> Köpeğin yattığı alanda ince gözlü sineklik kullanın.</li>"
             "<li><strong>Aşı:</strong> Uygun köpeklerde leishmaniasis aşısı korunmaya ek destek sağlar; kovucuların yerine geçmez.</li>"
             "<li><strong>Yıllık test:</strong> Ege, Akdeniz ve Kıbrıs'ta yaşayan köpeklerde yılda bir tarama testi, tercihen sezon bittikten sonra, erken tanı sağlar.</li></ol><p>Korunma ve aşı hakkında ayrıntılı bilgi için Animare Veteriner Kliniği'nin <a href=\"https://animare.vet/tr/blog/kopeklerde-leishmaniasis/\" rel=\"noopener\">köpeklerde leishmaniasis rehberine</a> bakabilirsiniz.</p>"),
        ],
        faqs=[
            ("Leishmaniasis köpekten insana geçer mi?", "Doğrudan temasla geçmez. Hem köpeğe hem insana bulaş enfekte tatarcığın ısırığıyla olur. Köpeğinizi tatarcıklardan korumak aileniz için de koruyucudur."),
            ("Leishmaniasis sivrisinekle mi bulaşır?", "Hayır. Leishmaniasis tatarcık (kum sineği, Phlebotomus) ısırığıyla bulaşır. Tatarcıklar sivrisinekten daha küçüktür ve en çok alacakaranlıkta aktiftir. Sivrisinekle bulaşan köpek hastalığı ise kalp kurdudur."),
            ("Leishmaniasis tamamen iyileşir mi?", "Tedaviyle köpeklerin çoğunda belirtiler düzelir; ancak parazit genellikle tamamen yok edilemez ve hastalık tekrarlayabilir. Bu nedenle ömür boyu düzenli kontrol gerekir."),
            ("Milteforan tek başına kullanılır mı?", "Güncel kılavuzlar miltefosinin allopurinol ile birlikte kullanılmasını, tek başına kullanılmamasını önerir. Tedavi planını ve dozu veteriner hekiminiz belirler."),
            ("Köpeğimi ne zaman test ettirmeliyim?", "Ege, Akdeniz veya Kıbrıs'ta yaşayan köpeklerde yılda bir kez, tercihen tatarcık sezonu bittikten sonra tarama testi önerilir. Belirti görürseniz beklemeden hekiminize başvurun."),
        ],
        sources=[
            ("LeishVet guidelines for the practical management of canine leishmaniosis (Parasites & Vectors, 2011)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3125381/"),
            ("LeishVet — Directions for the diagnosis, clinical staging, treatment and prevention of canine leishmaniosis", "https://www.leishvet.org/canine-leishmaniosis-directions/"),
            ("WAVD Consensus Statement: Treatment and Prevention of Canine Leishmaniosis (2025)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12590123/"),
            ("Seroprevalence of Canine Leishmaniasis in Northern Cyprus (Türkiye Parazitoloji Dergisi, 2016)", "https://turkiyeparazitolderg.org/article/10.5152/tpd.2016.4807.pdf"),
            ("The Current Status of Protozoan Parasitic Diseases in Cyprus (Environmental Sciences Proceedings, 2020)", "https://doi.org/10.3390/environsciproc2020002061"),
            ("Muğla Yöresinde Köpek Visseral Leishmaniasis'in Moleküler ve Serolojik Prevalansı (Türkiye Parazitoloji Dergisi)", "https://turkiyeparazitolderg.org/tr/makaleler/mugla-yoresinde-kopek-visseral-leishmaniasisin-molekuler-ve-serolojik-prevalansi/doi/tpd.galenos.2020.7010"),
            ("Kanin Leishmaniasis Şüphesi Olan Olguların Değerlendirilmesi: Beş Yıllık Retrospektif Çalışma (Türkiye Parazitoloji Dergisi)", "https://turkiyeparazitolderg.org/tr/makaleler/kanin-leishmaniasis-suphesi-olan-olgularin-degerlendirilmesi-bes-yillik-retrospektif-calisma-2016-2021/tpd.galenos.2021.70299"),
            ("İstanbul İlinde Sahipli Köpeklerde Leishmania Hastalığının Seroprevalansı (CÜSBED)", "http://cusbed.cumhuriyet.edu.tr/en/pub/article/1288702"),
        ],
        products=["milteforan"],
    ),
    dict(
        slug="kopeklerde-kalp-kurdu",
        title="Köpeklerde Kalp Kurdu (Dirofilaria immitis): Belirtiler, Tedavi ve Korunma",
        seo_title="Köpeklerde Kalp Kurdu: Belirtiler ve Tedavi",
        desc="Sivrisineklerle bulaşan kalp kurdu köpekler için hayati risk taşır. Belirtiler, test, melarsomin tedavisi, egzersiz kısıtlaması ve aylık koruyucularla korunma.",
        date="2026-12-10", cat="Antiparaziter",
        summary="Kalp kurdu, sivrisineklerle bulaşan ve erişkin formu kalpte ve akciğer atardamarlarında yaşayan bir parazittir. Uzun süre belirti vermeyebilir; ilerledikçe öksürük, çabuk yorulma ve kalp yetmezliği gelişir. Tedavi, hekim gözetiminde uygulanan çok aşamalı bir protokol ve sıkı egzersiz kısıtlaması gerektirir. Korunma, tedaviden çok daha kolay ve güvenlidir.",
        sections=[
            ("Kalp kurdu nasıl bulaşır?",
             "<p>Enfekte bir köpeği ısıran sivrisinek, kandaki larvaları (mikrofilarya) alır ve başka bir köpeği ısırdığında larvalar yeni köpeğe geçer. Larvalar aylar içinde gelişerek kalbe ve akciğer atardamarlarına yerleşir ve uzunluğu 30 cm'ye ulaşabilen erişkin kurtlara dönüşür. Sivrisineklerin bol olduğu sıcak iklimler, Kıbrıs gibi, risk taşır.</p>"),
            ("Belirtiler",
             "<p>Enfeksiyonun başlangıcında çoğu köpekte belirti yoktur. Kurt sayısı ve süre arttıkça şunlar görülebilir:</p>"
             "<ul><li>Kuru, sürekli öksürük</li>"
             "<li>Egzersizde çabuk yorulma, isteksizlik</li>"
             "<li>İştah ve kilo kaybı</li>"
             "<li>Hızlı veya zor nefes alma</li>"
             "<li>İleri dönemde karında sıvı birikmesi ve kalp yetmezliği</li></ul>"
             "<p>Çok sayıda kurdun ani olarak kalbin sağ tarafını tıkadığı durum (kaval sendromu) acil müdahale gerektirir.</p>"),
            ("Tanı",
             "<p>Kalp kurdu, basit bir kan testiyle (antijen testi) saptanır; kanda mikrofilarya da araştırılır. Hastalığın şiddetini değerlendirmek için göğüs röntgeni ve gerekirse ekokardiyografi yapılır. Koruyucu ilaca başlamadan önce de test yapılması önerilir.</p>"),
            ("Tedavi",
             "<p>Erişkin kalp kurtlarının tedavisi, birkaç ay süren ve veteriner hekim tarafından planlanan aşamalı bir protokoldür. Bu protokolde erişkin kurtlara etkili tek ilaç grubu olan melarsomin, örneğin <a href=\"../urun/immiticide.html\">Immiticide</a>, belirli aralıklarla derin kas içi enjeksiyon şeklinde klinikte uygulanır. Protokol genellikle ön hazırlık amacıyla verilen başka ilaçlarla birlikte yürütülür.</p>"
             "<p><strong>Egzersiz kısıtlaması tedavinin en kritik parçasıdır.</strong> Ölen kurtlar parçalanarak akciğer damarlarına taşınır; bu dönemde koşmak, oynamak ve heyecan, ciddi komplikasyon riskini artırır. Köpek tedavi süresince ve sonrasında hekimin belirttiği süre boyunca sakin tutulmalıdır.</p>"),
            ("Korunma",
             "<ul><li>Veteriner hekiminizin önereceği koruyucu ilaçları (ağızdan, damla veya enjeksiyon) düzenli ve aksatmadan kullanın.</li>"
             "<li>Sıcak iklimlerde korumanın yıl boyu sürdürülmesi önerilir.</li>"
             "<li>Yılda bir kez kalp kurdu testi yaptırın.</li>"
             "<li>Sivrisinek kovucu ürünler ve sinekliklerle maruziyeti azaltın.</li></ul>"),
        ],
        faqs=[
            ("Kalp kurdu kedilerde de görülür mü?", "Evet, kediler de enfekte olabilir; ancak kedilerde hastalığın seyri ve tedavisi farklıdır. Kediler için koruyucu seçenekleri veteriner hekiminize danışın."),
            ("Tedavi sırasında köpeğim neden hareket etmemeli?", "Tedaviyle ölen kurtlar akciğer damarlarına taşınır. Hareket ve heyecan bu süreçte damar tıkanması gibi ciddi komplikasyon riskini artırır. Egzersiz kısıtlaması tedavinin başarısı için şarttır."),
            ("Koruyucu ilaç zaten enfekte köpeğe verilebilir mi?", "Koruyucuya başlamadan önce test yapılması önerilir. Enfekte bir köpekte tedavi planını veteriner hekim belirler."),
        ],
        products=["immiticide"],
    ),
    dict(
        slug="buzdolabinda-saklanan-veteriner-ilaclari",
        title="Buzdolabında Saklanan Veteriner İlaçları: Teslim Alırken ve Evde Nelere Dikkat Etmeli?",
        seo_title="Buzdolabında Saklanan Veteriner İlaçları",
        desc="Cytopoint, Librela, Solensia, Stelfonta ve Virbagen Omega gibi 2–8 °C'de saklanan veteriner ilaçlarını klinikten eve taşıma ve evde saklama rehberi.",
        date="2026-12-10", cat="Kullanım Rehberi",
        summary="Monoklonal antikorlar ve bazı biyolojik ürünler 2–8 °C'de saklanmalı ve dondurulmamalıdır. Klinikten teslim alırken yanınızda soğutucu çanta getirin, ürünü eve varınca hemen buzdolabının orta rafına koyun. Donmuş, uzun süre sıcakta kalmış veya görünümü değişmiş ürünleri kullanmadan önce veteriner hekiminize danışın.",
        sections=[
            ("Hangi ürünler buzdolabında saklanır?",
             "<p>Kataloğumuzdaki şu ürünler 2–8 °C'de saklanır:</p>"
             "<ul><li><a href=\"../urun/cytopoint.html\">Cytopoint</a> (lokivetmab)</li>"
             "<li><a href=\"../urun/librela.html\">Librela</a> (bedinvetmab)</li>"
             "<li><a href=\"../urun/solensia.html\">Solensia</a> (frunevetmab)</li>"
             "<li><a href=\"../urun/stelfonta.html\">Stelfonta</a> (tigilanol tiglat)</li>"
             "<li><a href=\"../urun/virbagen-omega.html\">Virbagen Omega</a> (interferon omega)</li></ul>"
             "<p>Saklama koşulu her zaman ürünün kutusunda ve prospektüsünde yazar; emin olmadığınızda bize sorabilirsiniz.</p>"),
            ("Klinikten teslim alırken",
             "<ul><li>Yanınızda bir <strong>soğutucu çanta</strong> ve bir-iki buz aküsü getirin.</li>"
             "<li>Ürünü buz aküsüne doğrudan değdirmeyin; araya bir havlu veya karton koyun. Doğrudan temas ürünü dondurabilir.</li>"
             "<li>Ürünü güneşte bekleyen bir arabada bırakmayın. Kıbrıs yazında araç içi sıcaklık dakikalar içinde çok yükselir.</li>"
             "<li>Teslim aldıktan sonra mümkün olduğunca doğrudan eve gidin.</li></ul>"),
            ("Evde saklama",
             "<ul><li>Ürünü buzdolabının <strong>orta rafına</strong> koyun. Kapı rafları sık açılıp kapandığı için ısısı dalgalanır; arka duvar ve dondurucuya yakın bölmeler ise ürünü dondurabilir.</li>"
             "<li>Ürünü orijinal kutusunda, ışıktan korunarak saklayın.</li>"
             "<li>Gıdalardan ayrı, kapalı bir kutu içinde ve çocukların ulaşamayacağı şekilde muhafaza edin.</li>"
             "<li><strong>Dondurmayın.</strong> Donmuş biyolojik ürünler eriyince de etkinliğini kaybetmiş olabilir.</li></ul>"),
            ("Bir sorun olursa",
             "<p>Ürün donmuşsa, uzun süre sıcakta kaldıysa, içeriği bulanıklaştıysa ya da içinde partikül görüyorsanız ürünü kullanmayın ve veteriner hekiminize danışın. Elektrik kesintisinde buzdolabının kapısını açmamak, içerideki ısının birkaç saat korunmasına yardımcı olur.</p>"),
            ("Oda sıcaklığında saklanan ama dikkat isteyen ürünler",
             "<p>Bazı ürünler buzdolabı gerektirmez ama özel dikkat ister. Örneğin <a href=\"../urun/palladia.html\">Palladia</a> gibi antikanser tabletler bölünmemeli, ezilmemeli ve eldivenle tutulmalıdır; gebe veya emziren kişilerin bu ilaçlara dokunmaması önerilir. Tüm ilaçları ambalajında yazan saklama koşullarına uygun ve çocukların ulaşamayacağı yerde tutun.</p>"),
        ],
        faqs=[
            ("Buzdolabındaki veteriner ilacını yanlışlıkla dondurdum, kullanabilir miyim?", "Monoklonal antikorlar ve aşı benzeri biyolojik ürünlerde donma etkinliği bozabilir. Ürünü kullanmadan önce veteriner hekiminize danışın."),
            ("Ürünü klinikten eve götürmek için ne kadar süre buzdolabı dışında kalabilir?", "Kısa taşıma süreleri için soğutucu çanta yeterlidir. Ürüne özgü izin verilen süreler prospektüste yazar; uzun bir yolculuk planlıyorsanız teslim almadan önce bize danışın."),
            ("Hangi ürünlerin buzdolabında saklanması gerektiğini nasıl anlarım?", "Ürün kutusunda ve prospektüste “2–8 °C'de saklayınız” ibaresi yer alır. Sitedeki ürün sayfalarında da saklama bilgisi belirtilmiştir; emin olmadığınızda WhatsApp'tan sorabilirsiniz."),
        ],
        products=["cytopoint", "librela", "solensia"],
    ),
]

# İlaç rehberleri (her ilaç için bir yazı)
from blog_ilac_rehberleri import ILAC_POSTS
POSTS += ILAC_POSTS
