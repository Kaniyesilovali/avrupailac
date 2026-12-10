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
        seo_title="Köpeklerde Osteoartrit (Eklem Kireçlenmesi): Belirtiler ve Tedavi",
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
             "<p>NGF hedefli tedavilere örnek olarak <a href=\"../urun/librela-15-mg.html\">Librela (bedinvetmab)</a> verilebilir. Ayda bir kez deri altına uygulanır; uygun güç köpeğin vücut ağırlığına göre veteriner hekim tarafından seçilir.</p>"),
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
        products=["librela-15-mg", "librela-30-mg"],
    ),
    dict(
        slug="kedilerde-osteoartrit-sessiz-agri",
        title="Kedilerde Osteoartrit: Sessiz Ağrıyı Nasıl Fark Edersiniz?",
        seo_title="Kedilerde Osteoartrit: Gözden Kaçan Belirtiler ve Tedavi",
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
             "<p>Kediler birçok ilaca köpeklerden farklı tepki verir; bu nedenle ağrı tedavisi kediye özel olarak planlanmalıdır. Seçeneklerden biri, sinir büyüme faktörünü (NGF) hedefleyen kedi tipi monoklonal antikor <a href=\"../urun/solensia-7-mg-ml.html\">Solensia (frunevetmab)</a>dır. Ayda bir kez deri altına uygulanır ve klinikte yapılan enjeksiyonla verilir.</p>"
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
        products=["solensia-7-mg-ml"],
    ),
    dict(
        slug="kopeklerde-kasinti-ve-atopik-dermatit",
        title="Köpeklerde Kaşıntı ve Atopik Dermatit: Nedenleri ve Tedavi Yolları",
        seo_title="Köpeklerde Kaşıntı ve Atopik Dermatit: Nedenler ve Tedavi",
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
             "<ul><li><strong>Kaşıntının kontrolü:</strong> Kaşıntı sinyalinde rol oynayan interlökin-31'i (IL-31) hedefleyen <a href=\"../urun/cytopoint-40-mg.html\">Cytopoint (lokivetmab)</a>, deri altına tek enjeksiyonla uygulanır ve etkisi genellikle 4–8 hafta sürer.</li>"
             "<li><strong>Kulak iltihabı:</strong> Dış kulak iltihabında hekimin önerisiyle <a href=\"../urun/easotic-10-ml.html\">Easotic</a> gibi kombine kulak preparatları kullanılabilir.</li>"
             "<li><strong>Deri bariyerinin desteklenmesi:</strong> Omega-3 ve omega-6 yağ asitleri içeren <a href=\"../urun/megaderm-28x8-ml.html\">Megaderm</a> gibi tamamlayıcılar ve uygun şampuanlar deri bariyerini destekler.</li>"
             "<li><strong>Düzenli pire koruması:</strong> Alerjik köpeklerde pire koruması yıl boyu aksatılmamalıdır.</li></ul>"),
            ("Kediler için kısa not",
             "<p>Kedilerde de kronik alerjik dermatit görülür; yüz ve boyunda kaşıntı, kabuklanma ve aşırı yalamaya bağlı tüy kaybı tipik bulgulardır. Kedilerde kullanılan seçeneklerden biri siklosporin içeren <a href=\"../urun/atopica-kedi-100-mg-ml-5-ml.html\">Atopica oral solüsyondur</a>. Kedilere köpek ürünleri kullanılmamalıdır.</p>"),
        ],
        faqs=[
            ("Köpeğimin kaşıntısı mevsimsel, bu atopik dermatit mi?", "Mevsimsel kaşıntı polen gibi çevresel alerjenlere bağlı atopik dermatiti düşündürür; ancak pire ve enfeksiyonlar da mevsimsel artabilir. Kesin değerlendirme için veteriner hekim muayenesi gerekir."),
            ("Cytopoint'in etkisi ne kadar sürer?", "Tek bir deri altı enjeksiyonun etkisi genellikle 4–8 hafta sürer. Tekrar uygulama zamanını veteriner hekiminiz köpeğinizin yanıtına göre belirler."),
            ("Mama değiştirmek kaşıntıyı geçirir mi?", "Yalnızca besin alerjisi olan köpeklerde. Bunu anlamak için veteriner hekim gözetiminde, birkaç hafta boyunca başka hiçbir yiyecek verilmeden uygulanan bir eliminasyon diyeti gerekir."),
        ],
        products=["cytopoint-40-mg", "megaderm-28x8-ml", "easotic-10-ml"],
    ),
    dict(
        slug="kibrista-kopeklerde-leishmaniasis",
        title="Kıbrıs'ta Köpeklerde Leishmaniasis (Kala-azar): Belirtiler, Tedavi ve Korunma",
        seo_title="Köpeklerde Leishmaniasis (Kala-azar): Kıbrıs İçin Rehber",
        desc="Leishmaniasis Kıbrıs dahil Akdeniz bölgesinde köpekler için ciddi bir hastalıktır. Kum sineğiyle bulaşma, belirtiler, tanı, tedavi ve korunma yolları.",
        date="2026-12-10", cat="Antiparaziter",
        summary="Leishmaniasis, kum sinekleriyle bulaşan Leishmania parazitinin neden olduğu, Kıbrıs dahil Akdeniz havzasında yaygın bir köpek hastalığıdır. Tüy dökülmesi, kepeklenme, tırnak uzaması, kilo kaybı ve böbrek sorunları başlıca belirtilerdir. Tedavi uzun soluklu ve ömür boyu takip gerektirir; en etkili yaklaşım kum sineği ısırıklarını önlemektir.",
        sections=[
            ("Leishmaniasis nasıl bulaşır?",
             "<p>Hastalığa Leishmania infantum adlı tek hücreli bir parazit neden olur ve köpeğe enfekte <strong>kum sineklerinin</strong> (Phlebotomus) ısırığıyla bulaşır. Kum sinekleri sivrisinekten küçüktür, sessiz uçar ve en çok alacakaranlıkta ve gece aktiftir. Sıcak iklimi nedeniyle Kıbrıs'ta kum sinekleri yılın büyük bölümünde, özellikle ilkbahardan sonbahara kadar aktiftir.</p>"
             "<p>Leishmaniasis zoonotik bir hastalıktır, yani insanlarda da görülebilir; ancak insana bulaş da kum sineği aracılığıyla olur, köpekle normal temas yoluyla değil.</p>"),
            ("Belirtiler",
             "<p>Enfekte köpeklerin bir kısmında uzun süre hiçbir belirti görülmeyebilir. Hastalık geliştiğinde sık görülen bulgular şunlardır:</p>"
             "<ul><li>Göz çevresinde “gözlük” şeklinde tüy dökülmesi, kulak uçlarında ve burunda yaralar</li>"
             "<li>Kuru, kepekli deri</li>"
             "<li>Tırnakların anormal uzaması</li>"
             "<li>İştah olduğu hâlde kilo kaybı, kas erimesi, halsizlik</li>"
             "<li>Lenf düğümlerinde büyüme</li>"
             "<li>Burun kanaması, göz iltihabı</li>"
             "<li>İleri dönemde böbrek yetmezliği (çok su içme, çok idrara çıkma)</li></ul>"),
            ("Tanı",
             "<p>Veteriner hekim, kan testleriyle (serolojik testler) Leishmania antikorlarını ve gerekirse PCR ile parazitin kendisini araştırır. Hastalığın evresini belirlemek ve tedaviyi planlamak için kan sayımı, biyokimya ve idrar testleri (özellikle böbrek değerleri ve idrarda protein) yapılır.</p>"),
            ("Tedavi",
             "<p>Tedavi, hastalığın evresine göre veteriner hekim tarafından planlanır. Kullanılan ilaçlardan biri, ağızdan yemekle birlikte verilen miltefosin içeren <a href=\"../urun/milteforan-20-mg-ml-60-ml.html\">Milteforan</a>dır. Genellikle uzun süreli kullanılan ve parazitin çoğalmasını baskılayan başka bir ilaçla birlikte uygulanır.</p>"
             "<p>Tedavi köpeklerin çoğunda belirtileri belirgin şekilde düzeltir; ancak parazit vücuttan her zaman tamamen temizlenmez ve hastalık tekrarlayabilir. Bu yüzden tedavi sonrası düzenli kontroller ömür boyu sürdürülmelidir.</p>"),
            ("Korunma",
             "<ul><li><strong>Kum sineği kovucular:</strong> Veteriner hekiminizin önereceği kovucu tasma veya damla (spot-on) ürünleri, özellikle kum sineği sezonunda aksatmadan kullanın.</li>"
             "<li><strong>Akşam saatleri:</strong> Gün batımından gün doğumuna kadar köpeğinizi mümkünse içeride tutun.</li>"
             "<li><strong>Ortam:</strong> Köpeğin yattığı alanda ince gözlü sineklik kullanın.</li>"
             "<li><strong>Düzenli test:</strong> Risk bölgesinde yaşayan köpeklerde yıllık tarama testi erken tanı sağlar.</li>"
             "<li><strong>Aşı:</strong> Uygun köpeklerde leishmaniasis aşısı korunmaya ek destek sağlayabilir; kovucuların yerine geçmez.</li></ul>"),
        ],
        faqs=[
            ("Leishmaniasis köpekten insana geçer mi?", "Doğrudan temasla değil. Hem köpeğe hem insana bulaşma enfekte kum sineğinin ısırığıyla olur. Köpeğinizi kum sineklerinden korumak aileniz için de koruyucudur."),
            ("Leishmaniasis tamamen iyileşir mi?", "Tedaviyle köpeklerin çoğunda belirtiler düzelir ve iyi bir yaşam kalitesi sağlanır; ancak parazit her zaman tamamen yok edilemez. Bu nedenle ömür boyu düzenli kontrol gerekir."),
            ("Kıbrıs'ta köpeğimi ne zaman test ettirmeliyim?", "Risk bölgesinde yaşayan köpeklerde yılda bir kez, tercihen kum sineği sezonu bittikten sonra tarama testi önerilir. Test planını veteriner hekiminizle belirleyin."),
        ],
        products=["milteforan-20-mg-ml-60-ml", "milteforan-20-mg-ml-90-ml"],
    ),
    dict(
        slug="kopeklerde-kalp-kurdu",
        title="Köpeklerde Kalp Kurdu (Dirofilaria immitis): Belirtiler, Tedavi ve Korunma",
        seo_title="Köpeklerde Kalp Kurdu: Belirtiler, Tedavi ve Korunma",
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
             "<p>Erişkin kalp kurtlarının tedavisi, birkaç ay süren ve veteriner hekim tarafından planlanan aşamalı bir protokoldür. Bu protokolde erişkin kurtlara etkili tek ilaç grubu olan melarsomin, örneğin <a href=\"../urun/immiticide-25-mg-ml.html\">Immiticide</a>, belirli aralıklarla derin kas içi enjeksiyon şeklinde klinikte uygulanır. Protokol genellikle ön hazırlık amacıyla verilen başka ilaçlarla birlikte yürütülür.</p>"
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
        products=["immiticide-25-mg-ml"],
    ),
    dict(
        slug="buzdolabinda-saklanan-veteriner-ilaclari",
        title="Buzdolabında Saklanan Veteriner İlaçları: Teslim Alırken ve Evde Nelere Dikkat Etmeli?",
        seo_title="Soğuk Zincir: Buzdolabında Saklanan Veteriner İlaçları Rehberi",
        desc="Cytopoint, Librela, Solensia, Stelfonta ve Virbagen Omega gibi 2–8 °C'de saklanan veteriner ilaçlarını klinikten eve taşıma ve evde saklama rehberi.",
        date="2026-12-10", cat="Kullanım Rehberi",
        summary="Monoklonal antikorlar ve bazı biyolojik ürünler 2–8 °C'de saklanmalı ve dondurulmamalıdır. Klinikten teslim alırken yanınızda soğutucu çanta getirin, ürünü eve varınca hemen buzdolabının orta rafına koyun. Donmuş, uzun süre sıcakta kalmış veya görünümü değişmiş ürünleri kullanmadan önce veteriner hekiminize danışın.",
        sections=[
            ("Hangi ürünler buzdolabında saklanır?",
             "<p>Kataloğumuzdaki şu ürünler 2–8 °C'de saklanır:</p>"
             "<ul><li><a href=\"../urun/cytopoint-40-mg.html\">Cytopoint</a> (lokivetmab)</li>"
             "<li><a href=\"../urun/librela-15-mg.html\">Librela</a> (bedinvetmab)</li>"
             "<li><a href=\"../urun/solensia-7-mg-ml.html\">Solensia</a> (frunevetmab)</li>"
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
             "<p>Bazı ürünler buzdolabı gerektirmez ama özel dikkat ister. Örneğin <a href=\"../urun/palladia-10-mg.html\">Palladia</a> gibi antikanser tabletler bölünmemeli, ezilmemeli ve eldivenle tutulmalıdır; gebe veya emziren kişilerin bu ilaçlara dokunmaması önerilir. Tüm ilaçları ambalajında yazan saklama koşullarına uygun ve çocukların ulaşamayacağı yerde tutun.</p>"),
        ],
        faqs=[
            ("Buzdolabındaki veteriner ilacını yanlışlıkla dondurdum, kullanabilir miyim?", "Monoklonal antikorlar ve aşı benzeri biyolojik ürünlerde donma etkinliği bozabilir. Ürünü kullanmadan önce veteriner hekiminize danışın."),
            ("Ürünü klinikten eve götürmek için ne kadar süre buzdolabı dışında kalabilir?", "Kısa taşıma süreleri için soğutucu çanta yeterlidir. Ürüne özgü izin verilen süreler prospektüste yazar; uzun bir yolculuk planlıyorsanız teslim almadan önce bize danışın."),
            ("Hangi ürünlerin buzdolabında saklanması gerektiğini nasıl anlarım?", "Ürün kutusunda ve prospektüste “2–8 °C'de saklayınız” ibaresi yer alır. Sitedeki ürün sayfalarında da saklama bilgisi belirtilmiştir; emin olmadığınızda WhatsApp'tan sorabilirsiniz."),
        ],
        products=["cytopoint-40-mg", "librela-15-mg", "solensia-7-mg-ml"],
    ),
]

# İlaç rehberleri (her ilaç için bir yazı)
from blog_ilac_rehberleri import ILAC_POSTS
POSTS += ILAC_POSTS
