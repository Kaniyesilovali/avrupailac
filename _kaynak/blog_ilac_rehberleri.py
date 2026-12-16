# -*- coding: utf-8 -*-
"""İlaç rehberleri: katalogdaki her ilaç için bir blog yazısı.

Hedef anahtar kelime: "<İlaç adı> nedir". Anahtar kelime başlıkta (title), "Kısaca" kutusunda
ve ilk bölümün ilk paragrafında geçer. Doz yazılmaz; tedavi kararı veteriner hekime bırakılır.
Linkler yalnızca sitedeki gerçek sayfalara verilir (../urun/..., aynı klasördeki blog yazıları).
"""

D = "2026-12-10"

ILAC_POSTS = [
    # ------------------------------------------------------------------ LIBRELA
    dict(
        slug="librela-nedir",
        title="Librela Nedir, Ne İşe Yarar? Köpeklerde Osteoartrit Ağrısı İçin Rehber",
        seo_title="Librela Nedir? Köpeklerde Osteoartrit Ağrısı",
        desc="Librela nedir, nasıl etki eder, hangi köpeklerde kullanılır? Bedinvetmab içeren aylık enjeksiyonun etkisi, olası yan etkileri ve tedavi süreci.",
        date=D, cat="Ağrı ve Osteoartrit",
        summary="Librela nedir sorusunun kısa cevabı: Köpeklerde osteoartrite (eklem kireçlenmesine) bağlı ağrıyı azaltmak için kullanılan, bedinvetmab içeren bir monoklonal antikor enjeksiyonudur. Ağrı sinyalinde rol oynayan sinir büyüme faktörüne (NGF) bağlanır. Klinikte deri altına uygulanır ve etkisi yaklaşık bir ay sürer. Uygun güç köpeğin kilosuna göre veteriner hekim tarafından seçilir.",
        sections=[
            ("Librela nedir?",
             "<p><strong>Librela nedir</strong> diye soran köpek sahiplerinin çoğunun aklında aynı soru vardır: “Köpeğim kalkarken zorlanıyor, yürüyüşleri kısaldı; buna ne yapılabilir?” <a href=\"../urun/librela.html\">Librela</a>, Zoetis tarafından üretilen ve köpeklerde osteoartrit ağrısını azaltmak için geliştirilmiş bir veteriner ilacıdır. Etken maddesi <strong>bedinvetmab</strong>, köpek tipi bir monoklonal antikordur; yani köpeğin kendi bağışıklık sisteminin ürettiği antikorlara çok benzeyen, laboratuvarda üretilmiş bir proteindir.</p>"
             "<p>Klasik ağrı kesicilerden farklı olarak ağızdan değil, klinikte deri altına enjeksiyonla verilir ve etkisi yaklaşık bir ay sürer. Bu yüzden her gün ilaç içirmekte zorlanılan köpeklerde pratik bir seçenektir.</p>"),
            ("Librela nasıl etki eder?",
             "<p>Osteoartritli bir eklemde <strong>sinir büyüme faktörü (NGF)</strong> adlı bir protein artar. NGF, ağrı ileten sinirleri hassaslaştırır ve iltihabı besler; sonuçta köpek, normalde rahatsız etmeyecek hareketlerde bile ağrı hisseder.</p>"
             "<p>Bedinvetmab, NGF'ye bağlanarak onun sinir hücrelerindeki reseptörlere ulaşmasını engeller. Böylece ağrı sinyali zayıflar. Bir protein olduğu için vücutta, diğer proteinler gibi doğal yollarla parçalanır; karaciğer ve böbrekler üzerinden atılan ilaçlardan farklı bir yolu vardır. Bu özellik, özellikle yaşlı köpeklerde veteriner hekimin tedavi seçimini etkileyen noktalardan biridir.</p>"),
            ("Hangi köpeklerde kullanılır?",
             "<p>Librela, veteriner hekim tarafından osteoartrit tanısı konmuş köpeklerde ağrının giderilmesi için kullanılır. Tipik olarak şu belirtileri gösteren köpekler muayeneye gelir:</p>"
             "<ul><li>Yattığı yerden kalkarken zorlanma, sabah tutukluğu</li>"
             "<li>Merdivenden, arabaya ya da koltuğa atlamaktan kaçınma</li>"
             "<li>Yürüyüşlerde geride kalma, oyuna isteksizlik</li>"
             "<li>Topallama, eklemleri yalama</li></ul>"
             "<p>Belirtiler ve tanı süreci hakkında ayrıntılı bilgi için <a href=\"kopeklerde-osteoartrit-belirtileri-ve-tedavisi.html\">Köpeklerde Osteoartrit: Belirtiler, Tanı ve Tedavi Seçenekleri</a> yazımıza bakabilirsiniz.</p>"
             "<h3>Kimlerde kullanılmaz?</h3>"
             "<p>Ürün bilgisine göre Librela; 12 aylıktan küçük köpeklerde, damızlıkta kullanılacak, gebe veya emziren köpeklerde ve etken maddeye aşırı duyarlılığı olanlarda kullanılmaz. Köpeğinizin başka bir hastalığı ya da kullandığı başka bir ilaç varsa muayenede mutlaka belirtin.</p>"),
            ("Librela 15 mg ile 30 mg arasındaki fark nedir?",
             "<p>Librela farklı güçlerde üretilir; sitemizde <a href=\"../urun/librela.html\">Librela 15 mg/ml</a> ve <a href=\"../urun/librela.html\">Librela 30 mg/ml</a> bulunur. Hangi gücün kullanılacağı köpeğin vücut ağırlığına göre belirlenir. Daha büyük güç, daha ağır köpekler içindir. Doğru seçimi tartı sonrasında veteriner hekiminiz yapar; evde tahminle seçim yapılmamalıdır.</p>"),
            ("Tedavi süreci nasıl ilerler?",
             "<h3>Uygulama</h3>"
             "<p>Enjeksiyon klinikte, deri altına yapılır. İşlem birkaç saniye sürer ve çoğu köpek fazla tepki vermez. Sonraki uygulamaların zamanı hekiminizle birlikte planlanır.</p>"
             "<h3>Yanıtın değerlendirilmesi</h3>"
             "<p>Bazı köpeklerde ilk uygulamadan sonraki günlerde fark görülür, bazılarında yanıt daha geç belirginleşir. Bu dönemde köpeğinizin günlük hareketini not etmeniz çok işe yarar: kaç dakika yürüdü, merdivene çıktı mı, kalkarken zorlandı mı? Kısa videolar da hekiminizin tedaviye devam kararını kolaylaştırır.</p>"
             "<h3>Tek başına yeterli mi?</h3>"
             "<p>Osteoartrit tek bir ilaçla değil, birkaç yöntemin birlikte uygulanmasıyla yönetilir. Kilo kontrolü, düzenli ve kısa yürüyüşler, kaygan zeminlere halı serilmesi ve rampa kullanımı ilacın etkisini destekler.</p>"),
            ("Olası yan etkiler",
             "<p>Librela genellikle iyi tolere edilir. Enjeksiyon yerinde hafif şişlik veya hassasiyet görülebilir. Nadiren idrar miktarında ve su tüketiminde artış, iştahsızlık, kusma veya ishal bildirilmiştir. Çok nadir olarak yürüyüş bozukluğu (ataksi), nöbet ve aşırı duyarlılık reaksiyonları da bildirilen yan etkiler arasındadır.</p>"
             "<p>Uygulamadan sonra köpeğinizde alışılmadık bir değişiklik, yeni bir topallık veya denge sorunu fark ederseniz veteriner hekiminize haber verin.</p>"),
            ("Saklama ve teslim alma",
             "<p>Librela buzdolabında (2–8 °C) saklanır ve dondurulmamalıdır. Ürünü klinikten teslim aldıktan sonra kısa sürede buzdolabına koyun. Soğuk zincir hakkında pratik bilgiler için <a href=\"buzdolabinda-saklanan-veteriner-ilaclari.html\">buzdolabında saklanan veteriner ilaçları</a> rehberimize göz atabilirsiniz.</p>"),
        ],
        faqs=[
            ("Librela ağrı kesici mi?", "Librela klasik bir ağrı kesici (NSAİİ) değildir. Osteoartrit ağrısında rol oynayan NGF'yi hedefleyen bir monoklonal antikordur; sonuç olarak ağrıyı azaltır."),
            ("Librela'nın etkisi ne kadar sürer?", "Tek bir uygulamanın etkisi yaklaşık bir ay sürer. Sonraki uygulamaların zamanını veteriner hekiminiz köpeğinizin yanıtına göre belirler."),
            ("Librela ile birlikte başka ilaç kullanılabilir mi?", "Bu karar köpeğin genel sağlık durumuna ve kullandığı diğer ilaçlara bağlıdır. Köpeğinizin kullandığı tüm ilaçları ve takviyeleri veteriner hekiminize bildirin."),
            ("Librela kedilerde kullanılır mı?", "Hayır. Librela köpek tipi bir antikordur. Kedilerde osteoartrit ağrısı için kediye özgü bir antikor olan Solensia kullanılır."),
        ],
        products=["librela", "librela"],
    ),
    # ------------------------------------------------------------------ SOLENSIA
    dict(
        slug="solensia-nedir",
        title="Solensia Nedir? Kedilerde Osteoartrit Ağrısına Aylık Enjeksiyon",
        seo_title="Solensia Nedir? Kedilerde Osteoartrit Ağrısı",
        desc="Solensia nedir, kedilerde nasıl etki eder, kimlere uygulanır? Frunevetmab içeren aylık enjeksiyonun etkisi, yan etkileri ve evde dikkat edilmesi gerekenler.",
        date=D, cat="Ağrı ve Osteoartrit",
        summary="Solensia nedir: Kedilerde osteoartrite bağlı ağrıyı azaltmak için kullanılan, frunevetmab içeren kedi tipi bir monoklonal antikor enjeksiyonudur. Ağrı sinyallerinde rol oynayan NGF'ye bağlanır, klinikte deri altına uygulanır ve etkisi yaklaşık bir ay sürer. Kediler ağrıyı sakladığı için tedaviye karar vermede sahibin gözlemleri belirleyicidir.",
        sections=[
            ("Solensia nedir?",
             "<p><strong>Solensia nedir</strong> sorusu, genellikle yaşlanan kedisinin artık eskisi gibi atlamadığını fark eden sahiplerden gelir. <a href=\"../urun/solensia.html\">Solensia</a>, kedilerde osteoartrit (eklem kireçlenmesi) ağrısını azaltmak için geliştirilmiş ilk kedi tipi monoklonal antikordur. Etken maddesi <strong>frunevetmab</strong>tır ve Zoetis tarafından üretilir.</p>"
             "<p>Kedilere her gün ağızdan ilaç vermek çoğu evde zorlu bir iştir. Solensia klinikte deri altına uygulanır ve etkisi yaklaşık bir ay sürer; bu da tedaviyi hem kedi hem sahibi için kolaylaştırır.</p>"),
            ("Kedilerde osteoartrit neden fark edilmez?",
             "<p>Kediler ağrılarını belli etmez ve köpekler gibi yürüyüşe çıkarılmadıkları için hareket kısıtlılığı gözden kaçar. Osteoartrit kedilerde topallıkla değil, davranış değişiklikleriyle kendini gösterir:</p>"
             "<ul><li>Koltuk, yatak veya pencere kenarına eskisi kadar atlamama, atlamadan önce tereddüt</li>"
             "<li>Kum kabının dışına tuvalet yapma</li>"
             "<li>Sırt ve arka bacaklarda tüy bakımının azalması, keçeleşme</li>"
             "<li>Daha çok uyuma, saklanma, kucağa alınmaktan hoşlanmama</li></ul>"
             "<p>Bu konuyu <a href=\"kedilerde-osteoartrit-sessiz-agri.html\">Kedilerde Osteoartrit: Sessiz Ağrıyı Nasıl Fark Edersiniz?</a> yazımızda ayrıntılı ele aldık.</p>"),
            ("Solensia nasıl etki eder?",
             "<p>Osteoartritli eklemde <strong>sinir büyüme faktörü (NGF)</strong> artar ve ağrı ileten sinirleri hassaslaştırır. Frunevetmab, NGF'ye bağlanarak bu sinyali engeller. Kedi tipi bir antikor olduğu için kedinin bağışıklık sistemi tarafından “yabancı” olarak algılanma ihtimali düşüktür.</p>"
             "<p>Bir protein olarak vücutta doğal yollarla parçalanır. Kediler birçok ilacı köpeklerden ve insanlardan farklı işlediği için bu özellik, özellikle böbrek sorunu eşlik eden yaşlı kedilerde hekimin değerlendirdiği noktalardan biridir.</p>"),
            ("Kimlere uygulanır, kimlere uygulanmaz?",
             "<p>Solensia, veteriner hekimin osteoartrit tanısı koyduğu kedilerde kullanılır. Ürün bilgisine göre 12 aylıktan küçük kedilerde, çok düşük kilolu kedilerde, damızlıkta kullanılacak, gebe veya emziren kedilerde ve etken maddeye aşırı duyarlılığı olanlarda kullanılmaz.</p>"
             "<h3>Muayenede neler konuşulur?</h3>"
             "<p>Hekiminiz eklemleri muayene eder, gerekirse röntgen ve kan testleri ister. Kedinizin evde atlarken, merdivenden inerken veya kum kabına girerken çekilmiş kısa videoları muayenenin en değerli parçası olabilir.</p>"),
            ("Tedavi sonrası nelere dikkat etmeli?",
             "<h3>Yanıtı takip edin</h3>"
             "<p>Uygulamadan sonraki haftalarda kedinizin günlük alışkanlıklarını not edin: Yeniden yükseğe çıkıyor mu? Tüy bakımı arttı mı? Oyuna katılıyor mu? Bu gözlemler, tedaviye devam kararında hekiminize yol gösterir.</p>"
             "<h3>Evi düzenleyin</h3>"
             "<ul><li>Alçak kenarlı, kolay girilen bir kum kabı kullanın.</li>"
             "<li>Sevdiği yüksek noktalara basamak veya rampa koyun.</li>"
             "<li>Mama ve su kaplarını ulaşılması kolay yerlere alın.</li></ul>"
             "<h3>Olası yan etkiler</h3>"
             "<p>Enjeksiyon yerinde hafif reaksiyonlar görülebilir. Deri ile ilgili yan etkiler (kaşıntı, tüy dökülmesi, kabuklanma) de bildirilmiştir. Alışılmadık bir belirti fark ederseniz veteriner hekiminize başvurun.</p>"),
            ("Saklama",
             "<p>Solensia buzdolabında (2–8 °C) saklanır, dondurulmaz ve ışıktan korunur. Teslim aldıktan sonra kısa sürede buzdolabına koyun. Ayrıntılar için <a href=\"buzdolabinda-saklanan-veteriner-ilaclari.html\">soğuk zincir rehberimize</a> bakabilirsiniz.</p>"),
        ],
        faqs=[
            ("Solensia köpeklerde kullanılır mı?", "Hayır. Solensia kedi tipi bir antikordur. Köpeklerde aynı mekanizmayla çalışan köpek tipi antikor Librela kullanılır."),
            ("Solensia'nın etkisi ne zaman görülür?", "Bazı kedilerde ilk uygulamadan sonraki günlerde, bazılarında birkaç hafta içinde fark görülür. Yanıtı veteriner hekiminiz sizin gözlemlerinizle birlikte değerlendirir."),
            ("Kedime evde Solensia uygulayabilir miyim?", "Solensia klinikte veteriner hekim tarafından uygulanan bir ilaçtır. Kendi kendine enjeksiyon yapan kişilerde aşırı duyarlılık reaksiyonu riski de bulunduğundan uygulama hekime bırakılmalıdır."),
            ("Kedim topallamıyor, yine de Solensia gerekebilir mi?", "Evet olabilir. Kedilerde osteoartrit çoğunlukla topallıkla değil, davranış değişiklikleriyle kendini gösterir. Karar muayene sonrasında verilir."),
        ],
        products=["solensia"],
    ),
    # ------------------------------------------------------------------ CYTOPOINT
    dict(
        slug="cytopoint-nedir",
        title="Cytopoint Nedir? Köpeklerde Alerjik Kaşıntıya Uzun Etkili Enjeksiyon",
        seo_title="Cytopoint Nedir? Köpeklerde Alerjik Kaşıntı",
        desc="Cytopoint nedir, köpeklerde kaşıntıyı nasıl keser, etkisi ne kadar sürer? Lokivetmab içeren enjeksiyonun kimlere uygulandığı ve dikkat edilecekler.",
        date=D, cat="Dermatoloji ve Kulak",
        summary="Cytopoint nedir: Köpeklerde atopik ve alerjik dermatite bağlı kaşıntıyı kontrol etmek için kullanılan, lokivetmab içeren bir monoklonal antikor enjeksiyonudur. Kaşıntı sinyalini taşıyan IL-31'i nötralize eder. Klinikte deri altına uygulanır, etkisi genellikle 4–8 hafta sürer. Kaşıntıyı keser ama altta yatan nedenin araştırılması yine gerekir.",
        sections=[
            ("Cytopoint nedir?",
             "<p><strong>Cytopoint nedir</strong> diye araştıran sahiplerin köpeği genellikle geceleri kaşınmaktan uyuyamıyor, patilerini yalıyor ya da yüzünü halıya sürtüyordur. <a href=\"../urun/cytopoint.html\">Cytopoint</a>, Zoetis tarafından üretilen ve etken madde olarak <strong>lokivetmab</strong> içeren bir veteriner ilacıdır. Lokivetmab, köpek tipi bir monoklonal antikordur.</p>"
             "<p>Cytopoint bir steroid ya da klasik antihistaminik değildir. Kaşıntı hissini doğrudan taşıyan bir sinyal molekülünü hedef alır; bu yüzden çoğu köpekte kaşıntı hızla azalır.</p>"),
            ("Cytopoint nasıl etki eder?",
             "<p>Alerjik bir köpeğin derisinde bağışıklık hücreleri <strong>interlökin-31 (IL-31)</strong> adlı bir madde salgılar. IL-31 deri sinirlerine bağlanır ve beyne “kaşı” sinyali gönderir. Köpek kaşındıkça deri hasar görür, hasarlı deri daha fazla iltihaplanır ve kısır döngü başlar.</p>"
             "<p>Lokivetmab, IL-31'e bağlanarak onu etkisiz hale getirir. Kaşıntı sinyali kesildiğinde köpek kaşınmayı bırakır ve deri iyileşmeye fırsat bulur. Bir protein olduğu için vücutta doğal yollarla parçalanır.</p>"),
            ("Hangi köpeklerde kullanılır?",
             "<p>Cytopoint, veteriner hekim tarafından değerlendirilmiş köpeklerde şu durumlarda kullanılır:</p>"
             "<ul><li><strong>Atopik dermatite bağlı kaşıntı:</strong> Ev tozu akarı, polen gibi çevresel alerjenlere karşı gelişen kalıtsal deri hastalığı</li>"
             "<li><strong>Alerjik dermatite bağlı kaşıntı:</strong> Diğer alerjik deri hastalıklarına bağlı kaşıntı</li></ul>"
             "<p>Kaşıntının nedenleri ve tanı süreci için <a href=\"kopeklerde-kasinti-ve-atopik-dermatit.html\">Köpeklerde Kaşıntı ve Atopik Dermatit</a> yazımızı okuyabilirsiniz.</p>"
             "<h3>Cytopoint neyi çözmez?</h3>"
             "<p>Cytopoint kaşıntıyı kontrol eder, ancak pire, uyuz, bakteri veya maya enfeksiyonu gibi altta yatan sorunları tedavi etmez. Bu yüzden hekiminiz enjeksiyonla birlikte pire koruması, enfeksiyon tedavisi veya diyet denemesi gibi adımlar da önerebilir.</p>"),
            ("Etkisi ne zaman başlar, ne kadar sürer?",
             "<p>Birçok köpekte kaşıntıdaki azalma ilk gün içinde fark edilir. Tek bir uygulamanın etkisi genellikle 4–8 hafta sürer. Süre köpekten köpeğe değişir; bu yüzden kaşıntı yeniden başladığında bunu not edin. Hekiminiz sonraki uygulamanın zamanını bu gözlemlere göre planlar.</p>"
             "<h3>Kaşıntıyı nasıl takip edebilirsiniz?</h3>"
             "<p>Basit bir yöntem: Her gün kaşıntıyı 0 (hiç yok) ile 10 (durmadan kaşınıyor) arasında puanlayın. Birkaç haftalık bu not, tedavinin ne kadar etkili olduğunu tahmin yürütmekten çok daha iyi gösterir.</p>"),
            ("Kimlerde dikkatli olunmalı?",
             "<p>Cytopoint etken maddeye aşırı duyarlılığı olan köpeklerde kullanılmaz. Ürün bilgisine göre çok düşük kilolu köpeklerde kullanılmaz; damızlık, gebe ve emziren köpeklerde ise kullanım hekimin risk-yarar değerlendirmesine bağlıdır. Nadiren kusma, ishal, halsizlik ve aşırı duyarlılık reaksiyonları bildirilmiştir. Uygulamadan sonra yüzde şişme, kurdeşen veya nefes almada zorluk görürseniz hemen veteriner hekiminize başvurun.</p>"),
            ("Destekleyici bakım",
             "<p>Alerjik köpeklerde deri bariyeri zayıftır. Omega-3 ve omega-6 yağ asitleri içeren <a href=\"../urun/megaderm.html\">Megaderm</a> gibi tamamlayıcılar ve hekimin önerdiği şampuanlar deri bariyerini destekler. Tekrarlayan kulak iltihabı da atopik köpeklerde sıktır; bu durumda <a href=\"../urun/easotic.html\">Easotic</a> gibi kulak preparatları gündeme gelebilir.</p>"
             "<p>Cytopoint buzdolabında (2–8 °C) saklanır; <a href=\"buzdolabinda-saklanan-veteriner-ilaclari.html\">soğuk zincir rehberimizde</a> evde saklama ipuçlarını bulabilirsiniz.</p>"),
        ],
        faqs=[
            ("Cytopoint steroid mi?", "Hayır. Cytopoint, kaşıntı sinyalini taşıyan IL-31'i hedefleyen bir monoklonal antikordur; kortikosteroid içermez."),
            ("Cytopoint kedilerde kullanılır mı?", "Hayır. Cytopoint köpek tipi bir antikordur ve köpekler için ruhsatlıdır. Kedilerde kronik alerjik dermatit için Atopica veya Cyclavance gibi farklı seçenekler değerlendirilir."),
            ("Cytopoint ile başka ilaç kullanılabilir mi?", "Pek çok köpekte antibiyotik, antiparaziter veya kulak ilaçlarıyla birlikte kullanılabilir. Son karar köpeğinizin durumuna göre veteriner hekiminize aittir."),
            ("Cytopoint alerjiyi tamamen geçirir mi?", "Hayır. Atopik dermatit genellikle ömür boyu yönetim gerektirir. Cytopoint kaşıntıyı kontrol eder; tetikleyicilerin azaltılması ve deri bakımı da tedavinin parçasıdır."),
        ],
        products=["cytopoint", "megaderm", "easotic"],
    ),
    # ------------------------------------------------------------------ EASOTIC
    dict(
        slug="easotic-kulak-damlasi-nedir",
        title="Easotic Kulak Damlası Nedir? Köpeklerde Dış Kulak İltihabı Rehberi",
        seo_title="Easotic Kulak Damlası Nedir, Nasıl Kullanılır?",
        desc="Easotic kulak damlası nedir, hangi kulak iltihaplarında kullanılır, nasıl uygulanır? İçeriği, uygulama ipuçları ve kulak zarı kontrolünün neden önemli olduğu.",
        date=D, cat="Dermatoloji ve Kulak",
        summary="Easotic kulak damlası nedir: Köpeklerde dış kulak iltihabının (otitis eksterna) tedavisinde kullanılan; bir kortikosteroid, bir mantar ilacı ve bir antibiyotiği bir arada içeren kulak süspansiyonudur. Dozaj pompasıyla kulak kanalına uygulanır. Kullanmadan önce veteriner hekimin kulak zarının sağlam olduğunu kontrol etmesi gerekir.",
        sections=[
            ("Easotic kulak damlası nedir?",
             "<p><strong>Easotic kulak damlası nedir</strong> sorusunu genellikle başını sallayan, kulağını kaşıyan ya da kulağından kötü koku gelen bir köpeğin sahibi sorar. <a href=\"../urun/easotic.html\">Easotic</a>, Virbac tarafından üretilen ve köpeklerde dış kulak iltihabının tedavisinde kullanılan kombine bir kulak süspansiyonudur.</p>"
             "<p>Üç etken maddeyi bir arada içerir:</p>"
             "<ul><li><strong>Hidrokortizon aseponat:</strong> İltihabı, kızarıklığı ve kaşıntıyı azaltan bir kortikosteroid</li>"
             "<li><strong>Mikonazol nitrat:</strong> Malassezia mayasına etkili bir mantar ilacı</li>"
             "<li><strong>Gentamisin sülfat:</strong> Duyarlı bakterilere etkili bir antibiyotik</li></ul>"),
            ("Dış kulak iltihabı (otitis eksterna) nedir?",
             "<p>Dış kulak iltihabı, kulak kepçesinden kulak zarına kadar uzanan kanalın iltihaplanmasıdır. Köpeklerde en sık görülen sağlık sorunlarından biridir. Kulak kanalının L şeklinde olması nem ve kir birikimini kolaylaştırır.</p>"
             "<h3>Belirtiler</h3>"
             "<ul><li>Başı sallama, kulağı kaşıma veya yere sürtme</li>"
             "<li>Kulakta kızarıklık, şişlik ve kötü koku</li>"
             "<li>Kahverengi, sarı veya siyah akıntı</li>"
             "<li>Kulağa dokunulduğunda ağrı, başı bir tarafa eğme</li></ul>"
             "<h3>Altta yatan nedenler</h3>"
             "<p>Kulak iltihabı çoğu zaman tek başına bir hastalık değil, bir başka sorunun sonucudur. Atopik dermatit ve besin alerjisi en sık nedenlerdir; kulak akarları, kulağa kaçan ot tohumları, sık yüzme ve sarkık kulak yapısı da risk oluşturur. Tekrarlayan kulak sorunu olan köpeklerde alerji araştırılmalıdır; bu konuda <a href=\"kopeklerde-kasinti-ve-atopik-dermatit.html\">kaşıntı ve atopik dermatit</a> yazımız yol gösterebilir.</p>"),
            ("Easotic kimlerde kullanılır?",
             "<p>Easotic, gentamisine duyarlı bakteriler ve Malassezia pachydermatis mayası ile ilişkili akut dış kulak iltihabında ve tekrarlayan iltihabın alevlenmelerinde kullanılır.</p>"
             "<h3>Kulak zarı kontrolü neden şart?</h3>"
             "<p>Kulak zarı yırtıksa, ilaç orta kulağa geçebilir ve gentamisin gibi bazı maddeler işitmeye ve dengeye zarar verebilir. Bu yüzden Easotic, kulak zarı delik olan köpeklerde kullanılmaz. Veteriner hekim önce otoskopla kulak kanalını ve zarı inceler, gerekirse akıntıdan örnek alıp mikroskopta bakteri ve maya araştırır.</p>"
             "<p>Ürün bilgisine göre jeneralize demodikozu olan köpeklerde ve etken maddelere aşırı duyarlılığı olanlarda da kullanılmaz.</p>"),
            ("Evde uygulama ipuçları",
             "<p>Uygulama sayısı ve süresi hekiminiz tarafından belirlenir. Uygulamayı kolaylaştırmak için:</p>"
             "<ul><li>Şişeyi kullanmadan önce iyice çalkalayın.</li>"
             "<li>Hekiminiz önerdiyse kulağı önce uygun bir kulak temizleyicisiyle temizleyin.</li>"
             "<li>Köpeğinizi sakin bir anda, gerekirse bir yardımcıyla tutun.</li>"
             "<li>Uygulamadan sonra kulak dibine nazikçe masaj yapın; ilaç kanal boyunca yayılır.</li>"
             "<li>Köpeğin başını sallaması normaldir; ödül vererek işlemi olumlu hale getirin.</li></ul>"
             "<h3>Kontrol muayenesini atlamayın</h3>"
             "<p>Belirtiler birkaç gün içinde azalsa bile enfeksiyon tamamen geçmemiş olabilir. Kontrol muayenesi, tedavinin bitip bitmediğini ve tekrarlama riskini değerlendirmek için önemlidir.</p>"),
            ("Ne zaman hemen hekime gidilmeli?",
             "<p>Başını sürekli bir tarafa eğme, dengesizlik, yürürken bir yöne dönme, gözlerde hızlı istemsiz hareket veya ani işitme kaybı orta ya da iç kulak tutulumunu düşündürür. Bu durumda kulak damlası uygulamayı bırakıp vakit kaybetmeden veteriner hekiminize başvurun.</p>"),
        ],
        faqs=[
            ("Easotic kedilerde kullanılır mı?", "Easotic köpekler için ruhsatlıdır. Kedilerde kulak sorunlarında kullanılacak ürünü veteriner hekiminiz belirlemelidir."),
            ("Kulak damlasını hekime göstermeden kullanabilir miyim?", "Önerilmez. Kulak zarı yırtıksa ilaç orta kulağa geçip işitme ve denge sorunlarına yol açabilir. Önce kulak zarının kontrol edilmesi gerekir."),
            ("Köpeğimin kulak iltihabı neden sürekli tekrarlıyor?", "Tekrarlayan kulak iltihabının arkasında çoğunlukla alerji vardır. Altta yatan neden kontrol altına alınmadan iltihap tekrar tekrar ortaya çıkabilir."),
            ("Easotic'i kaç gün kullanmalıyım?", "Uygulama süresi ve sayısı iltihabın durumuna göre veteriner hekiminiz tarafından belirlenir. Belirtiler azalsa bile kontrol muayenesine gidin."),
        ],
        products=["easotic"],
    ),
    # ------------------------------------------------------------------ MEGADERM
    dict(
        slug="megaderm-nedir",
        title="Megaderm Nedir? Kedi ve Köpeklerde Deri ve Tüy Sağlığı İçin Omega Desteği",
        seo_title="Megaderm Nedir? Deri ve Tüy İçin Omega Desteği",
        desc="Megaderm nedir, 4 ml mi 8 ml mi seçilmeli? Omega-3 ve omega-6 içeren tamamlayıcı yemin deri bariyeri, tüy dökülmesi ve alerjik deri sorunlarındaki yeri.",
        date=D, cat="Dermatoloji ve Kulak",
        summary="Megaderm nedir: Kedi ve köpeklerde deri bariyerini ve tüy sağlığını desteklemek için kullanılan, omega-6 ve omega-3 yağ asitleri, E vitamini, B vitaminleri ve çinko içeren tamamlayıcı bir yemdir. Tek dozluk poşetler mamanın üzerine dökülerek verilir. İlaç değil, destektir; sonuçlar genellikle birkaç hafta düzenli kullanımda görülür.",
        sections=[
            ("Megaderm nedir?",
             "<p><strong>Megaderm nedir</strong> sorusunun cevabı, birçok sahibin sandığı gibi bir ilaç değil, <strong>tamamlayıcı bir yemdir</strong>. Virbac tarafından üretilen Megaderm; dermatozlarda ve aşırı tüy dökülmesinde deri fonksiyonlarını desteklemek için formüle edilmiştir. Esansiyel yağ asitlerini, vitaminleri ve çinkoyu tek dozluk poşetlerde bir arada sunar.</p>"
             "<p>Sitemizde iki boyutu bulunur: kediler ve 10 kg altı köpekler için <a href=\"../urun/megaderm.html\">Megaderm 4 ml</a>, 10 kg üzeri köpekler için <a href=\"../urun/megaderm.html\">Megaderm 8 ml</a>.</p>"),
            ("İçeriğinde neler var?",
             "<h3>Omega-6 ve omega-3 yağ asitleri</h3>"
             "<p>Omega-6 yağ asitleri (özellikle linoleik asit) deri bariyerinin yapı taşlarındandır. Deri hücreleri arasındaki “harcı” oluşturarak nem kaybını ve alerjenlerin deriye girişini azaltır. Omega-3 yağ asitleri ise iltihabı düzenleyen maddelerin dengesine katkıda bulunur.</p>"
             "<h3>E vitamini</h3>"
             "<p>Antioksidan özelliğiyle hücre zarlarını korur ve yağ asitlerinin bozulmasını önler.</p>"
             "<h3>B grubu vitaminleri ve çinko</h3>"
             "<p>Deri hücrelerinin yenilenmesinde ve sağlıklı tüy oluşumunda rol oynarlar. Çinko eksikliği kepeklenme ve tüy kalitesinde bozulmayla ilişkilidir.</p>"),
            ("Megaderm hangi durumlarda kullanılır?",
             "<ul><li><strong>Aşırı tüy dökülmesi ve mat tüy:</strong> Mevsimsel dökülmenin uzadığı, tüylerin kırık ve donuk göründüğü durumlar</li>"
             "<li><strong>Kuru, kepekli deri</strong></li>"
             "<li><strong>Alerjik deri hastalıklarında destek:</strong> Atopik dermatitli köpek ve kedilerde zayıflamış deri bariyerinin desteklenmesi</li>"
             "<li><strong>Deri hastalıklarından iyileşme döneminde destek</strong></li></ul>"
             "<p>Atopik dermatitte Megaderm tek başına bir tedavi değildir; kaşıntı kontrolü için kullanılan <a href=\"../urun/cytopoint.html\">Cytopoint</a> gibi ilaçların yanında destek olarak düşünülmelidir. Konunun tamamı için <a href=\"kopeklerde-kasinti-ve-atopik-dermatit.html\">Köpeklerde Kaşıntı ve Atopik Dermatit</a> yazımıza bakabilirsiniz.</p>"),
            ("4 ml mi, 8 ml mi?",
             "<p>Poşet boyutu hayvanın türüne ve kilosuna göre seçilir: Kediler ve küçük köpekler için 4 ml, 10 kg üzeri köpekler için 8 ml. Günlük kullanım miktarını ve süresini, hayvanınızın kilosuna ve deri durumuna göre veteriner hekiminizle belirleyin.</p>"),
            ("Nasıl verilir, ne zaman sonuç alınır?",
             "<p>Poşet açılır ve içeriği mamanın üzerine dökülür. Çoğu kedi ve köpek tadını sorun etmeden yer. Mamayı iştahla yemeyen hayvanlarda içeriği az miktarda ıslak mamaya karıştırmak işe yarayabilir.</p>"
             "<h3>Sabırlı olun</h3>"
             "<p>Deri ve tüy belli bir döngüyle yenilenir. Bu nedenle yağ asidi desteğinin etkisi bir iki günde değil, genellikle birkaç haftalık düzenli kullanım sonunda görülür. İlk haftalarda fark görmemeniz desteğin işe yaramadığı anlamına gelmez.</p>"
             "<h3>Dikkat edilecekler</h3>"
             "<ul><li>Hayvanınızın başka bir yağ asidi takviyesi alıp almadığını hekiminize söyleyin; gereksiz tekrar olmasın.</li>"
             "<li>Bazı hayvanlarda başlangıçta dışkı kıvamında hafif yumuşama görülebilir; devam ederse hekiminize danışın.</li>"
             "<li>Ani ve yoğun tüy dökülmesi, kellik alanları veya yaralar takviye ile geçiştirilmemeli; muayene gerektirir.</li></ul>"),
            ("Tüy dökülmesi ne zaman hastalık işaretidir?",
             "<p>Mevsimsel dökülme normaldir. Ancak kel bölgeler, kızarıklık, kaşıntı, kabuklanma, kötü koku ya da simetrik tüy kaybı; parazit, mantar, alerji veya hormon hastalıklarının belirtisi olabilir. Örneğin köpeklerde gövdede simetrik tüy kaybı <a href=\"vetoryl-nedir.html\">Cushing sendromunu</a>, göz çevresinde tüy dökülmesi ise <a href=\"kopeklerde-leishmaniasis.html\">leishmaniasisi</a> düşündürebilir.</p>"),
        ],
        faqs=[
            ("Megaderm ilaç mı?", "Hayır. Megaderm tamamlayıcı bir yemdir. Deri bariyerini ve tüy sağlığını destekler; hastalıkların tedavisi için veteriner hekimin önerdiği ilaçların yerine geçmez."),
            ("Megaderm kedilerde kullanılır mı?", "Evet. 4 ml'lik poşetler kediler ve 10 kg altı köpekler için uygundur."),
            ("Megaderm'in etkisi ne zaman görülür?", "Deri ve tüy belirli bir döngüyle yenilendiği için etkisi genellikle birkaç haftalık düzenli kullanım sonunda fark edilir."),
            ("Megaderm'i balık yağı yerine kullanabilir miyim?", "Megaderm, yağ asitlerini vitamin ve çinkoyla birlikte sunar. Hangi takviyenin uygun olduğuna hayvanınızın ihtiyacına göre veteriner hekiminizle karar verin; iki takviyeyi birlikte gereksiz yere kullanmayın."),
        ],
        products=["megaderm", "megaderm"],
    ),
    # ------------------------------------------------------------------ ATOPICA
    dict(
        slug="atopica-kedi-nedir",
        title="Atopica Kedi Nedir? Kedilerde Kronik Alerjik Dermatit ve Siklosporin",
        seo_title="Atopica Kedi Nedir? Kedilerde Alerjik Dermatit",
        desc="Atopica kedi oral solüsyon nedir, hangi deri sorunlarında kullanılır, nasıl verilir? Siklosporin tedavisinde yan etkiler, toksoplazma ve aşı uyarıları.",
        date=D, cat="Dermatoloji ve Kulak",
        summary="Atopica kedi nedir: Kedilerde kronik alerjik dermatitin belirtilerini kontrol etmek için kullanılan, siklosporin içeren bir oral solüsyondur. Bağışıklık sisteminin aşırı tepkisini baskılayarak kaşıntı ve deri lezyonlarını azaltır. Yemeğe karıştırılabilir. Etkisi birkaç haftada belirginleşir ve tedavi süresince veteriner hekim takibi gerekir.",
        sections=[
            ("Atopica kedi nedir?",
             "<p><strong>Atopica kedi nedir</strong> diye soran sahiplerin kedisi çoğunlukla yüzünü ve boynunu kaşıyıp yara ediyor ya da karnını yalayarak tüysüz bırakıyordur. <a href=\"../urun/atopica-kedi.html\">Atopica Kedi Oral Solüsyon</a>, Elanco tarafından üretilen ve etken madde olarak <strong>siklosporin</strong> içeren bir veteriner ilacıdır.</p>"
             "<p>Kedilerde kronik alerjik dermatitin belirtilerini kontrol etmek için kullanılır. Solüsyon formu, kedilere tablet yutturmanın zorluğunu ortadan kaldırır.</p>"
             "<p>Aynı etken maddeyi içeren <a href=\"../urun/cyclavance.html\">Cyclavance</a> da kedilerde bu amaçla kullanılır; köpeklerde atopik dermatit için de ruhsatlıdır. Ayrıntılar için <a href=\"cyclavance-nedir.html\">Cyclavance nedir?</a> yazımıza bakabilirsiniz. İki ürün arasında kendi kararınızla geçiş yapmayın.</p>"),
            ("Kedilerde kronik alerjik dermatit nasıl görünür?",
             "<p>Kedilerdeki alerjik deri hastalığı köpeklerden farklı görünebilir. Sık görülen tablolar şunlardır:</p>"
             "<ul><li><strong>Baş ve boyunda kaşıntı:</strong> Kendi tırnaklarıyla açtığı yaralar ve kabuklar</li>"
             "<li><strong>Kendi kendine tüy yolma:</strong> Karın, iç bacak ve yanlarda aşırı yalamaya bağlı simetrik tüysüzlük</li>"
             "<li><strong>Miliyer dermatit:</strong> Sırtta elle hissedilen, darı tanesi gibi küçük kabuklar</li>"
             "<li><strong>Eozinofilik granülom kompleksi:</strong> Dudakta, karında veya bacakların arkasında kabarık lezyonlar</li></ul>"
             "<h3>Önce diğer nedenler elenir</h3>"
             "<p>Pire alerjisi kedilerde kaşıntının en sık nedenidir. Veteriner hekim önce pireleri ve diğer parazitleri, mantar enfeksiyonlarını ve besin alerjisini dışlar. Siklosporin tedavisi genellikle bu adımlardan sonra gündeme gelir.</p>"),
            ("Siklosporin nasıl etki eder?",
             "<p>Siklosporin bir <strong>kalsinörin inhibitörüdür</strong>. Alerjik reaksiyonda rol oynayan T lenfositlerin aktivasyonunu ve iltihap yapıcı maddelerin salınımını azaltır. Böylece kaşıntı, kızarıklık ve deri lezyonları geriler.</p>"
             "<p>Etkisi hemen değil, kademeli olarak ortaya çıkar. Belirgin iyileşme genellikle birkaç haftalık tedaviden sonra görülür; bu dönemde hekiminiz kaşıntıyı kısa süreli başka yöntemlerle de kontrol edebilir.</p>"),
            ("Tedaviye başlamadan önce",
             "<h3>FeLV ve FIV testi</h3>"
             "<p>Siklosporin bağışıklık sistemini baskıladığı için ürün bilgisine göre FeLV veya FIV ile enfekte kedilerde kullanılmaz. Hekiminiz tedavi öncesinde bu testleri isteyebilir.</p>"
             "<h3>Kimlerde kullanılmaz?</h3>"
             "<p>Kötü huylu tümör öyküsü olan kedilerde, etken maddeye aşırı duyarlılığı olanlarda ve ürün bilgisinde belirtilen yaşın ve kilonun altındaki kedilerde kullanılmaz. Diyabet veya böbrek hastalığı olan kedilerde hekim ayrıca değerlendirme yapar.</p>"),
            ("Tedavi sürecinde dikkat edilecekler",
             "<h3>Toksoplazma riski</h3>"
             "<p>Bağışıklığı baskılanmış kedilerde toksoplazma enfeksiyonu daha ağır seyredebilir. Tedavi süresince kedinizin <strong>avlanmasını önleyin ve çiğ et vermeyin</strong>. Dışarı çıkan kediler için bu konuyu hekiminizle konuşun.</p>"
             "<h3>Aşılar</h3>"
             "<p>Tedavi sırasında aşı yapılması gerekiyorsa zamanlamayı ve aşı türünü veteriner hekiminiz belirler. Kedinizin Atopica kullandığını aşı yapan hekime mutlaka söyleyin.</p>"
             "<h3>Olası yan etkiler</h3>"
             "<p>En sık kusma ve ishal görülür; çoğunlukla hafiftir ve tedavi sürerken azalır. Kilo kaybı, iştahsızlık, halsizlik ve diş eti büyümesi de bildirilmiştir. Kedinizi düzenli tartın; belirgin kilo kaybı veya devam eden kusma olursa hekiminize başvurun.</p>"
             "<h3>Nasıl verilir?</h3>"
             "<p>Solüsyon, ambalajdaki şırınga ile ölçülerek az miktarda yemeğe karıştırılır ya da doğrudan ağza verilir. Ölçü ve uygulama sıklığı hekiminiz tarafından belirlenir; iyi giden bir tedavide hekim sıklığı zamanla azaltabilir.</p>"),
            ("Köpek ilaçları kedilerde kullanılmamalı",
             "<p>Köpeklerde kaşıntı için kullanılan <a href=\"cytopoint-nedir.html\">Cytopoint</a> gibi ilaçlar kediler için ruhsatlı değildir. Kediler birçok ilacı farklı işler; evdeki köpek veya insan ilaçlarını kedinize vermeyin. Destek olarak omega yağ asitleri içeren <a href=\"../urun/megaderm.html\">Megaderm 4 ml</a> hekiminizin önerisiyle kullanılabilir.</p>"),
        ],
        faqs=[
            ("Atopica köpeklerde kullanılabilir mi?", "Bu ürün kediler için üretilmiş oral solüsyondur. Köpeklerde atopik dermatit için siklosporin içeren Cyclavance gibi seçenekler bulunur; kullanılacak ürün ve form veteriner hekim tarafından ayrıca belirlenir."),
            ("Atopica'nın etkisi ne zaman görülür?", "Siklosporinin etkisi kademeli olarak ortaya çıkar; belirgin iyileşme genellikle birkaç haftalık tedaviden sonra görülür."),
            ("Kedim Atopica kullanırken dışarı çıkabilir mi?", "Toksoplazma riski nedeniyle tedavi süresince avlanması ve çiğ et yemesi önlenmelidir. Dışarı çıkan kediler için hekiminizle birlikte karar verin."),
            ("Atopica'yı yemeğe karıştırabilir miyim?", "Evet, ölçülen miktar az miktarda yemeğe karıştırılabilir ya da doğrudan ağza verilebilir. Yemeğin tamamını yediğinden emin olun."),
        ],
        products=["atopica-kedi", "cyclavance", "megaderm"],
    ),
    # ------------------------------------------------------------------ CYCLAVANCE
    dict(
        slug="cyclavance-nedir",
        title="Cyclavance Nedir? Köpek ve Kedilerde Alerjik Deri Hastalığında Siklosporin",
        seo_title="Cyclavance Nedir? Köpek ve Kedide Alerjik Dermatit",
        desc="Cyclavance nedir, köpek ve kedilerde hangi deri hastalıklarında kullanılır, etkisi ne zaman başlar? Uygulama, yan etkiler, aşı ve saklama bilgileri.",
        date="2026-12-16", cat="Dermatoloji ve Kulak",
        summary="Cyclavance nedir: Köpeklerde atopik dermatitin kronik belirtilerinin, kedilerde kronik alerjik dermatitin tedavisinde kullanılan, siklosporin içeren bir oral çözeltidir. Alerjide aşırı çalışan T lenfositlerini baskılar. Klinik yanıt genellikle 4–8 hafta içinde alınır. Tedavi öncesinde muayene, tedavi süresince veteriner hekim takibi gerekir.",
        sections=[
            ("Cyclavance nedir?",
             "<p><strong>Cyclavance nedir</strong> sorusu çoğunlukla, kaşıntısı aylardır süren bir köpek veya kedi için uzun süreli tedavi konuşulurken gündeme gelir. <a href=\"../urun/cyclavance.html\">Cyclavance</a>, Virbac tarafından üretilen ve etken madde olarak <strong>siklosporin</strong> (100 mg/ml) içeren bir veteriner ilacıdır.</p>"
             "<p>Ağızdan verilen bir çözeltidir; kortizon veya antibiyotik değildir. Şu iki durumda kullanılır:</p>"
             "<ul><li><strong>Köpekler:</strong> Atopik dermatitin kronik belirtilerinin tedavisi</li>"
             "<li><strong>Kediler:</strong> Kronik alerjik dermatitin belirtilerinin tedavisi</li></ul>"),
            ("Cyclavance nasıl etki eder?",
             "<p>Alerjik deri hastalığında bağışıklık sistemi, zararsız maddelere gereğinden güçlü tepki verir. Bu tepkide <strong>T lenfositleri</strong> adı verilen hücreler önemli rol oynar.</p>"
             "<p>Siklosporin bu hücrelerdeki kalsinörin enzimini engeller. Böylece başta IL-2 olmak üzere iltihabı başlatan sinyal maddelerinin üretimi azalır. Eozinofil ve mast hücrelerinin etkinliği ile histamin salınımı da baskılanır. Sonuçta kaşıntı ve iltihap geriler.</p>"
             "<p>Etkisi seçicidir: Kan hücrelerinin yapımını baskılamaz ve mikropları yutan hücrelerin çalışmasını etkilemez. Yine de bağışıklık yanıtını azalttığı için tedavi hekim takibi ister.</p>"),
            ("Etkisi ne zaman başlar?",
             "<p>Cyclavance hızlı etkili bir kaşıntı kesici değildir. Klinik yanıt genellikle <strong>4–8 hafta</strong> içinde alınır. Tedavinin başında kaşıntı şiddetliyse hekiminiz bu dönem için ek bir tedavi planlayabilir.</p>"
             "<p>Belirtiler kontrol altına alındığında hekim uygulama sıklığını kademeli olarak azaltabilir. İlacı kendi kararınızla kesmeyin, azaltmayın veya artırmayın.</p>"),
            ("Tedaviye başlamadan önce",
             "<p>Kaşıntı yalnızca alerjiye özgü değildir. Hekiminiz önce pire ve diğer parazitleri, besin alerjisini, bakteri ve mantar enfeksiyonlarını araştırır. Tanı süreci için <a href=\"kopeklerde-kasinti-ve-atopik-dermatit.html\">köpeklerde kaşıntı ve atopik dermatit</a> rehberimize bakabilirsiniz.</p>"
             "<h3>Kimlerde kullanılmaz?</h3>"
             "<ul><li>6 aydan küçük veya 2 kg'ın altındaki köpeklerde</li>"
             "<li>FeLV veya FIV ile enfekte kedilerde; tedavi öncesinde bu enfeksiyonlar açısından değerlendirme gerekir</li>"
             "<li>Kötü huylu tümörü veya tümör öyküsü olan hayvanlarda</li>"
             "<li>Siklosporine veya ilacın diğer bileşenlerine aşırı duyarlılığı olanlarda</li></ul>"
             "<p>6 aydan küçük veya 2,3 kg'ın altındaki kedilerde etkinliği ve güvenliliği araştırılmamıştır. Diyabetli hayvanlarda kullanımı önerilmez. Ağır böbrek yetmezliği olan köpeklerde yakın takip gerekir. Gebe, emziren veya damızlık hayvanlar için hekiminize mutlaka bilgi verin.</p>"),
            ("Cyclavance nasıl verilir?",
             "<p>Çözelti, kutudan çıkan ağız şırıngasıyla ölçülür. Miktarı ve sıklığı hayvanınızın türüne ve kilosuna göre hekiminiz belirler.</p>"
             "<ul><li><strong>Köpeklerde:</strong> Doğrudan ağza, yemekten en az 2 saat önce veya 2 saat sonra verilir. İlaç aç karnına daha iyi emilir.</li>"
             "<li><strong>Kedilerde:</strong> Doğrudan ağza verilebilir ya da az miktarda mamaya karıştırılabilir. Kediniz ilaçlı mamayı bitirmezse kalanını hemen atın ve kabı iyice yıkayın.</li></ul>"
             "<p>Uygulamadan sonra ellerinizi yıkayın, ilacı gözünüze temas ettirmeyin. Dolu şırıngayı çocukların yanında bırakmayın. Siklosporine alerjisi olan kişiler ilaca dokunmamalıdır.</p>"),
            ("Yan etkileri ve tedavi sırasında dikkat edilecekler",
             "<h3>Olası yan etkiler</h3>"
             "<p>Köpeklerde kusma, yumuşak dışkı ve ishal görülebilir; genellikle hafif ve geçicidir. Halsizlik, iştahsızlık, diş eti büyümesi ve deri değişiklikleri de bildirilmiştir. Kedilerde en sık kusma, ishal ve kilo kaybı görülür.</p>"
             "<p>Çok su içme ve çok idrar yapma diyabet belirtisi olabilir. Bu belirtilerde, lenf bezlerinde şişlikte, belirgin kilo kaybında veya devam eden kusmada hekiminize başvurun.</p>"
             "<h3>Aşılar</h3>"
             "<p>Siklosporin aşının etkisini azaltabilir. Tedavi sırasında ve tedaviden önceki ve sonraki iki haftada canlı aşı yapılmaz; inaktif aşılar da bu dönemde önerilmez. Aşı takvimini tedaviye başlamadan hekiminizle planlayın.</p>"
             "<h3>Kedilerde toksoplazma</h3>"
             "<p>Daha önce toksoplazmayla karşılaşmamış kediler tedavi sırasında enfekte olursa hastalık ağır seyredebilir. Kedinizi evde tutun, avlanmasını önleyin ve çiğ et vermeyin. Kilosunu düzenli takip edin.</p>"),
            ("Cyclavance, Atopica ve Cytopoint arasındaki fark nedir?",
             "<table><thead><tr><th></th><th>Cyclavance</th><th>Atopica Kedi</th><th>Cytopoint</th></tr></thead><tbody>"
             "<tr><td>Etken madde</td><td>Siklosporin</td><td>Siklosporin</td><td>Lokivetmab</td></tr>"
             "<tr><td>Hedef tür</td><td>Köpek ve kedi</td><td>Kedi</td><td>Köpek</td></tr>"
             "<tr><td>Uygulama</td><td>Ağızdan çözelti</td><td>Ağızdan çözelti</td><td>Deri altı enjeksiyon</td></tr>"
             "<tr><td>Etki</td><td>Kademeli, haftalar içinde</td><td>Kademeli, haftalar içinde</td><td>Kaşıntıda hızlı azalma</td></tr></tbody></table>"
             "<p>Cytopoint yalnızca kaşıntı sinyalini hedefler; siklosporin ise alerjik iltihabı daha geniş biçimde baskılar. Ayrıntılar için <a href=\"atopica-kedi-nedir.html\">Atopica Kedi nedir?</a> ve <a href=\"cytopoint-nedir.html\">Cytopoint nedir?</a> yazılarını okuyabilirsiniz. Hangisinin uygun olduğuna hekiminiz karar verir.</p>"),
            ("Cyclavance nasıl saklanır?",
             "<p>Cyclavance <strong>buzdolabına konulmaz</strong>. Şişeyi kutusunda tutun; açıldıktan sonra 25 °C'nin üzerinde saklamayın ve 6 ay içinde kullanın. 15 °C'nin altında jelimsi bir görünüm oluşabilir; bu değişiklik 25 °C'ye kadar olan sıcaklıklarda geri döner ve ilacın kalitesini etkilemez.</p>"
             "<p>Kıbrıs yazında ürünü sıcak arabada bırakmayın.</p>"),
        ],
        faqs=[
            ("Cyclavance kortizon mu?", "Hayır. Cyclavance siklosporin içerir; kortikosteroid değildir. Bağışıklık yanıtını T lenfositleri üzerinden baskılar."),
            ("Cyclavance kedilerde kullanılır mı?", "Evet, kedilerde kronik alerjik dermatitin belirtilerinin tedavisinde kullanılır. FeLV veya FIV ile enfekte kedilerde kullanılmaz. Kediler için 5 ml ambalaj bulunur."),
            ("Cyclavance'ın etkisi ne zaman görülür?", "Klinik yanıt genellikle 4–8 hafta içinde alınır. Bu süre dolmadan ilacın işe yaramadığını düşünüp tedaviyi kendi kararınızla bırakmayın."),
            ("Cyclavance buzdolabında mı saklanır?", "Hayır, buzdolabına konulmaz. Kutusunda tutulur; açıldıktan sonra 25 °C'nin üzerinde saklanmaz ve 6 ay içinde kullanılır."),
            ("Cyclavance kullanırken aşı yapılabilir mi?", "Tedavi sırasında ve tedaviden önceki ve sonraki iki haftada canlı aşı yapılmaz, inaktif aşı da önerilmez. Aşı takvimini veteriner hekiminiz planlar."),
        ],
        products=["cyclavance", "atopica-kedi", "cytopoint"],
    ),
]

ILAC_POSTS += [
    # ------------------------------------------------------------------ CERENIA
    dict(
        slug="cerenia-nedir",
        title="Cerenia Nedir? Kedi ve Köpeklerde Kusmayı Önleyen Maropitant",
        seo_title="Cerenia Nedir? Kedi ve Köpekte Kusma Önleyici",
        desc="Cerenia nedir, kedi ve köpeklerde kusmayı nasıl önler? Maropitant enjeksiyonunun kullanım alanları, sınırları ve kusmada ne zaman hekime gidilmeli.",
        date=D, cat="Gastroenteroloji ve Karaciğer",
        summary="Cerenia nedir: Kedi ve köpeklerde kusmanın önlenmesi ve tedavisi için kullanılan, maropitant içeren bir ilaçtır. Kusma merkezinde rol oynayan NK1 reseptörlerini bloke eder. Enjeksiyonluk formu klinikte uygulanır. Kusmayı durdurur ama nedenini ortadan kaldırmaz; bu yüzden kusmanın sebebi mutlaka araştırılmalıdır.",
        sections=[
            ("Cerenia nedir?",
             "<p><strong>Cerenia nedir</strong> sorusu genellikle kusan bir kedi veya köpekle veteriner kliniğine gelen sahiplerin aklına takılır. <a href=\"../urun/cerenia.html\">Cerenia</a>, Zoetis tarafından üretilen ve etken madde olarak <strong>maropitant</strong> içeren bir kusma önleyici (antiemetik) ilaçtır. Sitemizdeki ürün, klinikte uygulanan enjeksiyonluk çözeltidir.</p>"
             "<p>Cerenia, veteriner hekimliğinde kusmanın kontrolü için en yaygın kullanılan ilaçlardan biridir; çünkü kusmanın beyinden mi yoksa sindirim sisteminden mi kaynaklandığına bakmaksızın etki eder.</p>"),
            ("Maropitant nasıl etki eder?",
             "<p>Kusma refleksi beyindeki kusma merkezi tarafından yönetilir. Bu merkeze sinyal ileten en önemli maddelerden biri <strong>P maddesidir</strong>. P maddesi, <strong>NK1 reseptörlerine</strong> bağlandığında kusma tetiklenir.</p>"
             "<p>Maropitant, NK1 reseptörlerini bloke ederek P maddesinin etkisini engeller. Böylece mide-bağırsak iltihabından, ilaçlardan veya kemoterapiden kaynaklanan kusma sinyalleri kusma merkezine ulaşamaz.</p>"),
            ("Hangi durumlarda kullanılır?",
             "<ul><li><strong>Kusmanın tedavisi:</strong> Örneğin gastroenterit gibi mide-bağırsak hastalıklarında</li>"
             "<li><strong>Kemoterapiye bağlı kusmanın önlenmesi:</strong> Kanser tedavisi gören hastalarda; örneğin <a href=\"palladia-nedir.html\">Palladia</a> tedavisindeki mide-bağırsak yan etkilerinin yönetiminde hekim tarafından değerlendirilebilir</li>"
             "<li><strong>Ameliyat öncesi ve sonrası bulantı-kusmanın önlenmesi:</strong> Anestezi sürecinin daha konforlu geçmesi için</li>"
             "<li><strong>Parvovirüs gibi ağır enfeksiyonlarda destek tedavi:</strong> Sıvı tedavisi ve diğer ilaçlarla birlikte</li></ul>"
             "<p>Enjeksiyon deri altına veya damar içine yapılır. Uygulama yolu ve sıklığı hastanın durumuna göre veteriner hekim tarafından belirlenir.</p>"),
            ("Cerenia kusmanın nedenini tedavi etmez",
             "<p>Bu, Cerenia hakkında bilinmesi gereken en önemli noktadır. Kusma bir hastalık değil, bir belirtidir. Kusmayı durdurmak hastayı rahatlatır, sıvı kaybını azaltır; ancak altta yatan neden devam edebilir.</p>"
             "<h3>Yabancı cisim uyarısı</h3>"
             "<p>Bağırsakta takılmış bir oyuncak, kemik veya ip gibi yabancı cisimler kusmaya yol açar ve çoğu zaman ameliyat gerektirir. Kusma önleyici bir ilaç bu tabloyu geçici olarak maskeleyebilir. Bu yüzden veteriner hekim, kusan bir hastada gerekirse röntgen veya ultrason ile tıkanıklığı dışlar.</p>"
             "<h3>Ne zaman acil hekime gidilmeli?</h3>"
             "<ul><li>Kusma bir günden uzun sürüyor veya gün içinde defalarca tekrarlıyorsa</li>"
             "<li>Kusmukta kan, kahve telvesi görünümü veya dışkı kokusu varsa</li>"
             "<li>Karın şiş ve ağrılıysa, hayvan kusmaya çalışıp kusamıyorsa</li>"
             "<li>Yavru, yaşlı ya da kronik hastalığı olan bir hayvan kusuyorsa</li>"
             "<li>Halsizlik, su içememe veya kanlı ishal eşlik ediyorsa</li></ul>"),
            ("Kimlerde dikkatli olunmalı?",
             "<p>Ürün bilgisine göre Cerenia enjeksiyon, belirli bir yaşın altındaki yavru köpek ve kedilerde kullanılmaz. Karaciğer hastalığı olan hayvanlarda, kalp hastalığı olanlarda, gebe veya emziren hayvanlarda hekim risk-yarar değerlendirmesi yapar.</p>"
             "<h3>Olası yan etkiler</h3>"
             "<p>Deri altı enjeksiyon sırasında hayvan kısa süreli acı hissedip tepki verebilir. Enjeksiyon yerinde hafif reaksiyonlar görülebilir. Nadiren halsizlik, iştahsızlık veya aşırı duyarlılık reaksiyonları bildirilmiştir.</p>"),
            ("Evde kusan hayvana nasıl destek olunur?",
             "<p>Kusan bir kedi veya köpeğe evde rastgele ilaç vermeyin; insan mide ilaçları hayvanlarda zararlı olabilir. Hekiminiz önerene kadar mamayı kesip az miktarda su sunmak, kusma sayısını ve zamanını not etmek ve mümkünse kusmuğun fotoğrafını çekmek muayenede işinize yarar. Karaciğer kaynaklı sindirim sorunlarında hekiminiz ayrıca <a href=\"ornipural-nedir.html\">Ornipural</a> gibi destekleyici ürünleri değerlendirebilir.</p>"),
        ],
        faqs=[
            ("Cerenia kedilerde kullanılır mı?", "Evet. Cerenia enjeksiyon hem köpeklerde hem kedilerde kusmanın önlenmesi ve tedavisi için ruhsatlıdır."),
            ("Cerenia ishali de keser mi?", "Hayır. Cerenia kusma önleyici bir ilaçtır; ishal tedavisi için kullanılmaz. İshalin nedeni ve tedavisi veteriner hekim tarafından ayrıca değerlendirilir."),
            ("Köpeğim kustu, evde Cerenia yapabilir miyim?", "Cerenia enjeksiyon veteriner hekim tarafından uygulanır. Ayrıca kusmanın nedeni (örneğin yabancı cisim) muayene edilmeden kusmayı bastırmak tanıyı geciktirebilir."),
            ("Cerenia ameliyattan önce neden yapılır?", "Anestezi ve bazı ağrı ilaçları bulantı ve kusmaya yol açabilir. Cerenia bu riski azaltarak ameliyat öncesi ve sonrası dönemin daha konforlu geçmesine yardımcı olur."),
        ],
        products=["cerenia"],
    ),
    # ------------------------------------------------------------------ VIRBAGEN OMEGA
    dict(
        slug="virbagen-omega-nedir",
        title="Virbagen Omega Nedir? Köpeklerde Parvo, Kedilerde FeLV ve FIV",
        seo_title="Virbagen Omega Nedir? Parvo, FeLV ve FIV",
        desc="Virbagen Omega nedir, köpeklerde parvovirüs ve kedilerde FeLV/FIV enfeksiyonunda nasıl kullanılır? Rekombinant interferon tedavisi ve korunma.",
        date=D, cat="Antiviral ve Bağışıklık",
        summary="Virbagen Omega nedir: Rekombinant kedi interferonu omega içeren bir immünomodülatördür. Köpeklerde parvovirüs enfeksiyonunda klinik bulguları ve ölüm oranını azaltmak, kedilerde FeLV ve/veya FIV ile enfekte hayvanlarda klinik tabloyu iyileştirmek için kullanılır. Klinikte sulandırılarak uygulanır ve sıvı tedavisi gibi destek tedavilerle birlikte verilir.",
        sections=[
            ("Virbagen Omega nedir?",
             "<p><strong>Virbagen Omega nedir</strong> sorusunu çoğu zaman parvo tanısı almış bir yavru köpeğin ya da FeLV/FIV pozitif bir kedinin sahibi sorar. <a href=\"../urun/virbagen-omega.html\">Virbagen Omega</a>, Virbac tarafından üretilen ve <strong>rekombinant kedi interferonu omega</strong> içeren bir veteriner ilacıdır.</p>"
             "<p>İnterferonlar, vücudun virüs enfeksiyonlarına karşı ürettiği doğal sinyal proteinleridir. Virbagen Omega bu proteinin laboratuvarda üretilmiş bir biçimidir ve bağışıklık yanıtını düzenleyen (immünomodülatör) bir etki gösterir. Liyofilize toz ve çözücü olarak sunulur; uygulamadan hemen önce sulandırılır.</p>"),
            ("Köpeklerde parvovirüs",
             "<p>Parvovirüs, özellikle aşısız veya aşı programını tamamlamamış yavru köpeklerde görülen, çok bulaşıcı ve hayatı tehdit eden bir viral enfeksiyondur. Virüs, bağırsak hücrelerini ve kemik iliğini hedef alır.</p>"
             "<h3>Belirtiler</h3>"
             "<ul><li>Ani başlayan halsizlik ve iştahsızlık</li>"
             "<li>Şiddetli kusma</li>"
             "<li>Kötü kokulu, çoğu zaman kanlı ishal</li>"
             "<li>Hızlı sıvı kaybı, ateş veya vücut ısısında düşme</li></ul>"
             "<h3>Tedavide Virbagen Omega'nın yeri</h3>"
             "<p>Parvovirüsü doğrudan öldüren bir ilaç yoktur. Tedavinin temeli; damar içi sıvı tedavisi, kusma kontrolü (örneğin <a href=\"cerenia-nedir.html\">Cerenia</a>), beslenme desteği ve ikincil enfeksiyonların önlenmesidir. Virbagen Omega bu destek tedaviye eklenerek klinik bulguların ve ölüm oranının azaltılmasına katkı sağlar. Ürün bilgisine göre belirli bir yaşın üzerindeki köpeklerde kullanılır ve damar içine uygulanır.</p>"),
            ("Kedilerde FeLV ve FIV",
             "<p><strong>FeLV</strong> (kedi lösemi virüsü) ve <strong>FIV</strong> (kedi bağışıklık yetmezliği virüsü), kedilerde bağışıklık sistemini zayıflatan, ömür boyu süren viral enfeksiyonlardır. FeLV çoğunlukla tükürük ve yakın temasla, FIV ise genellikle ısırık yaralarıyla bulaşır.</p>"
             "<p>Enfekte kedilerde diş eti iltihabı, kilo kaybı, tekrarlayan enfeksiyonlar ve kansızlık görülebilir. Virbagen Omega, klinik belirti gösteren ve belirli evredeki FeLV ve/veya FIV pozitif kedilerde klinik tablonun iyileştirilmesi amacıyla kullanılır. Kedilerde deri altına uygulanır. Tedavi bu virüsleri vücuttan temizlemez; amaç, yaşam kalitesini ve klinik durumu iyileştirmektir.</p>"),
            ("Tedavi sürecinde bilinmesi gerekenler",
             "<h3>Uygulama klinikte yapılır</h3>"
             "<p>Ürün sulandırıldıktan sonra hemen kullanılmalıdır. Uygulama yolu, sayısı ve aralığı türe göre farklıdır ve veteriner hekim tarafından planlanır.</p>"
             "<h3>Olası yan etkiler</h3>"
             "<p>Uygulamadan sonraki saatlerde hafif ateş, halsizlik, kusma veya yumuşak dışkı görülebilir. Kedilerde beyaz kan hücrelerinde, trombositlerde ve kırmızı kan hücrelerinde hafif azalma ile karaciğer enzimlerinde artış bildirilmiştir; hekiminiz bu nedenle kan testleriyle takip yapabilir.</p>"
             "<h3>Aşılama</h3>"
             "<p>Tedavi sırasında ve hemen sonrasında aşı yapılıp yapılmayacağına veteriner hekiminiz karar verir. Tedavi gören kedilerde, iyileşme sağlanana kadar aşı yapılmaması önerilir.</p>"),
            ("Saklama",
             "<p>Virbagen Omega buzdolabında (2–8 °C) saklanır ve dondurulmaz. Teslim aldıktan sonra kısa sürede buzdolabına koyun. Pratik bilgiler için <a href=\"buzdolabinda-saklanan-veteriner-ilaclari.html\">soğuk zincir rehberimize</a> göz atabilirsiniz.</p>"),
            ("En iyi tedavi korunmadır",
             "<ul><li><strong>Parvovirüs:</strong> Yavru köpeklerin aşı programı tamamlanmadan aşısız köpeklerle ve kamusal alanlarla temasını sınırlayın.</li>"
             "<li><strong>FeLV:</strong> Risk taşıyan kediler için aşı seçeneğini hekiminizle konuşun.</li>"
             "<li><strong>FeLV/FIV:</strong> Yeni bir kediyi eve almadan önce test ettirin; kavgaları azaltmak için erkek kedileri kısırlaştırın.</li></ul>"),
        ],
        faqs=[
            ("Virbagen Omega parvoyu tamamen iyileştirir mi?", "Hayır, tek başına iyileştirmez. Sıvı tedavisi, kusma kontrolü ve beslenme desteğinden oluşan yoğun destek tedaviye eklenerek klinik bulguların ve ölüm oranının azaltılmasına katkı sağlar."),
            ("FeLV veya FIV pozitif kedim Virbagen Omega ile negatif olur mu?", "Hayır. Tedavi virüsü vücuttan temizlemez; amaç klinik tabloyu ve yaşam kalitesini iyileştirmektir."),
            ("Virbagen Omega kedi interferonu ise köpeklerde neden kullanılıyor?", "Kedi interferonu omega, köpeklerde de etkili olduğu gösterilen ve köpeklerde parvovirüs için ruhsatlandırılmış bir üründür."),
            ("Virbagen Omega'yı evde saklayabilir miyim?", "Evet, buzdolabında 2–8 °C'de saklanmalıdır. Sulandırma ve uygulama ise klinikte yapılır."),
        ],
        products=["virbagen-omega", "cerenia"],
    ),
    # ------------------------------------------------------------------ ORNIPURAL
    dict(
        slug="ornipural-nedir",
        title="Ornipural Nedir? Hayvanlarda Karaciğer ve Sindirim Desteği",
        seo_title="Ornipural Nedir? Hayvanlarda Karaciğer Desteği",
        desc="Ornipural nedir, ne işe yarar? Betain, arjinin, ornitin ve sitrülin içeren hepatoprotektif enjeksiyonun karaciğer ve sindirim sorunlarındaki yeri.",
        date=D, cat="Gastroenteroloji ve Karaciğer",
        summary="Ornipural nedir: Betain, arjinin, ornitin, sitrülin ve sorbitol içeren, karaciğer ve sindirim fonksiyonlarını destekleyen bir enjeksiyonluk çözeltidir. Köpek, kedi, at ve çiftlik hayvanlarında kullanılır. Karaciğerin toksik maddeleri işlemesine ve yağ metabolizmasına destek olur. Bir destek ürünüdür; karaciğer sorununun nedeni ayrıca araştırılmalıdır.",
        sections=[
            ("Ornipural nedir?",
             "<p><strong>Ornipural nedir</strong> sorusunu genellikle iştahsız, halsiz ya da kan testinde karaciğer değerleri yüksek çıkan bir hayvanın sahibi sorar. <a href=\"../urun/ornipural.html\">Ornipural</a>, Vetoquinol tarafından üretilen, karaciğer ve sindirim fonksiyonlarını desteklemek için kullanılan <strong>hepatoprotektif ve lipotropik</strong> bir enjeksiyonluk çözeltidir.</p>"
             "<p>Köpek ve kedilerin yanı sıra at, sığır, koyun, keçi ve domuzlarda da kullanılabilmesi, onu hem küçük hem büyük hayvan kliniklerinde sık başvurulan bir destek ürünü yapar.</p>"),
            ("İçeriğinde neler var, ne işe yarar?",
             "<h3>Betain</h3>"
             "<p>Lipotropik bir maddedir; karaciğerde yağ birikimini azaltmaya ve yağların işlenmesine yardımcı olur.</p>"
             "<h3>Arjinin, ornitin ve sitrülin</h3>"
             "<p>Bu üç amino asit, karaciğerdeki <strong>üre döngüsünün</strong> parçalarıdır. Üre döngüsü, protein yıkımı sırasında oluşan ve yüksek düzeyde beyin için zararlı olan amonyağın zararsız üreye dönüştürülmesini sağlar. Karaciğer zorlandığında bu döngüyü desteklemek amonyak yükünü hafifletmeye yardımcı olabilir.</p>"
             "<h3>Sorbitol</h3>"
             "<p>Safra akışını ve sindirimi destekler, aynı zamanda enerji kaynağıdır.</p>"),
            ("Hangi durumlarda kullanılır?",
             "<ul><li>Karaciğer fonksiyon bozukluklarında destek</li>"
             "<li>Sindirim bozuklukları ve iştahsızlıkta destek</li>"
             "<li>Zehirlenme veya ağır ilaç tedavisi sonrası karaciğerin desteklenmesi</li>"
             "<li>Hastalık sonrası iyileşme döneminde genel destek</li></ul>"
             "<p>Ornipural, altta yatan hastalığın tedavisinin yerine geçmez. Örneğin enfeksiyon, safra yolu tıkanıklığı, tümör ya da zehirlenme gibi nedenler ayrıca tanı ve tedavi gerektirir. Kusan hayvanlarda kusma kontrolü için hekiminiz <a href=\"cerenia-nedir.html\">Cerenia</a> gibi ilaçları da tedaviye ekleyebilir.</p>"),
            ("Karaciğer sorununu gösteren belirtiler",
             "<p>Karaciğerin büyük bir yedek kapasitesi vardır; bu yüzden belirtiler çoğu zaman hastalık ilerledikten sonra ortaya çıkar. Şu işaretlere dikkat edin:</p>"
             "<ul><li>İştahsızlık, kilo kaybı, halsizlik</li>"
             "<li>Kusma veya ishal</li>"
             "<li>Göz akında, diş etlerinde veya kulak içinde sarılık</li>"
             "<li>Çok su içme ve çok idrara çıkma</li>"
             "<li>Karında şişlik (sıvı birikimi)</li>"
             "<li>Şaşkınlık, dengesizlik, duvara baş dayama gibi davranış değişiklikleri</li></ul>"
             "<h3>Kedilerde yağlı karaciğer uyarısı</h3>"
             "<p>Özellikle kilolu kediler birkaç gün yemek yemediğinde karaciğerde hızla yağ birikebilir (hepatik lipidoz). Bu tablo hayatı tehdit eder. Kediniz iki-üç günden uzun süre yemek yemiyorsa beklemeden veteriner hekiminize başvurun.</p>"),
            ("Uygulama ve dikkat edilecekler",
             "<p>Ornipural; türe ve duruma göre damar içi, kas içi veya deri altı yoldan uygulanabilir. Uygulama yolu, sayısı ve tedavi süresi veteriner hekim tarafından belirlenir. Damar içi uygulama yavaş yapılmalıdır; bu nedenle uygulamanın klinikte yapılması uygundur.</p>"
             "<h3>Tanı neden önemli?</h3>"
             "<p>Karaciğer değerlerindeki yükselme; birçok farklı hastalıkta, hatta hormon bozukluklarında da görülebilir. Örneğin köpeklerde <a href=\"vetoryl-nedir.html\">Cushing sendromu</a> karaciğer enzimlerini yükseltebilir. Hekiminiz kan testleri, ultrason ve gerekirse ileri testlerle nedeni belirledikten sonra tedaviyi bütün olarak planlar.</p>"),
        ],
        faqs=[
            ("Ornipural kedilerde kullanılır mı?", "Evet. Ornipural köpek ve kedilerin yanı sıra at, sığır, koyun, keçi ve domuzlarda kullanılabilir. Uygulama şekli türe göre değişir."),
            ("Ornipural karaciğer hastalığını tedavi eder mi?", "Ornipural bir destek ürünüdür. Karaciğer fonksiyonlarını ve sindirimi destekler; ancak hastalığın nedeni ayrıca teşhis edilip tedavi edilmelidir."),
            ("Ornipural'ı evde uygulayabilir miyim?", "Uygulama yolu ve sıklığı veteriner hekim tarafından belirlenir. Damar içi uygulama yavaş yapılması gerektiğinden klinikte uygulanmalıdır."),
            ("Kedim birkaç gündür yemiyor, beklemeli miyim?", "Hayır. Kedilerde birkaç günlük açlık karaciğerde ciddi yağlanmaya yol açabilir. Kediniz iki-üç günden uzun süre yemiyorsa hemen veteriner hekiminize başvurun."),
        ],
        products=["ornipural", "cerenia"],
    ),
    # ------------------------------------------------------------------ PROPALIN
    dict(
        slug="propalin-surup-nedir",
        title="Propalin Şurup Nedir? Kısırlaştırılmış Dişi Köpeklerde İdrar Kaçırma",
        seo_title="Propalin Şurup Nedir? Köpeklerde İdrar Kaçırma",
        desc="Propalin şurup nedir, dişi köpeklerde idrar kaçırmayı nasıl kontrol eder? Üretral sfinkter yetersizliği, tanı, olası yan etkiler ve güvenli saklama.",
        date=D, cat="Üroloji",
        summary="Propalin şurup nedir: Dişi köpeklerde üretral sfinkter yetersizliğine bağlı idrar kaçırmanın tedavisinde kullanılan, fenilpropanolamin içeren oral bir şuruptur. İdrar kanalını kapatan kasın tonusunu artırır. Özellikle kısırlaştırma sonrası uykuda ya da dinlenirken idrar kaçıran köpeklerde kullanılır. Kalp ve tansiyon sorunlarında hekim değerlendirmesi önemlidir.",
        sections=[
            ("Propalin şurup nedir?",
             "<p><strong>Propalin şurup nedir</strong> diye araştıran sahiplerin çoğu aynı manzarayla karşılaşmıştır: Köpeklerinin kalktığı yatakta ıslak bir leke. <a href=\"../urun/propalin.html\">Propalin</a>, Vetoquinol tarafından üretilen ve etken madde olarak <strong>fenilpropanolamin</strong> içeren bir oral şuruptur. Dişi köpeklerde üretral sfinkter yetersizliğine bağlı idrar kaçırmanın tedavisinde kullanılır.</p>"
             "<p>Şurup formu, yemeğe eklenerek kolayca verilebilmesi açısından pratiktir; ambalajla gelen ölçü şırıngası doğru miktarı ayarlamayı kolaylaştırır.</p>"),
            ("Üretral sfinkter yetersizliği nedir?",
             "<p>İdrar kesesinin çıkışında, idrarı tutan halka şeklinde bir kas (sfinkter) bulunur. Bu kasın gücü azaldığında köpek idrarını farkında olmadan kaçırır. Buna <strong>üretral sfinkter mekanizması yetersizliği</strong> denir.</p>"
             "<h3>Kimlerde daha sık görülür?</h3>"
             "<ul><li>Kısırlaştırılmış dişi köpeklerde; kısırlaştırmadan aylar hatta yıllar sonra başlayabilir</li>"
             "<li>Orta ve büyük ırklarda</li>"
             "<li>Fazla kilolu köpeklerde</li>"
             "<li>Kuyruğu kesilmiş bazı ırklarda</li></ul>"
             "<h3>Tipik belirtiler</h3>"
             "<p>Köpek normal şekilde çişini yapar, ama uyurken veya uzun süre yattığında istemsiz idrar kaçırır. Yattığı yer ıslaktır, arka bacakların iç kısmı ve genital bölge idrardan dolayı kızarabilir.</p>"),
            ("Tanı: Önce başka nedenler dışlanır",
             "<p>İdrar kaçırmanın tek nedeni sfinkter zayıflığı değildir. Propalin'e başlanmadan önce veteriner hekim şunları araştırır:</p>"
             "<ul><li><strong>İdrar yolu enfeksiyonu:</strong> Sık idrara çıkma, idrarda kan veya kötü koku eşlik edebilir.</li>"
             "<li><strong>İdrar kesesi taşları</strong></li>"
             "<li><strong>Çok su içmeye yol açan hastalıklar:</strong> Diyabet, böbrek hastalığı veya <a href=\"vetoryl-nedir.html\">Cushing sendromu</a> idrar miktarını artırarak kaçırmaya neden olabilir.</li>"
             "<li><strong>Ektopik üreter:</strong> Genç köpeklerde doğuştan gelen bir yapı bozukluğu</li>"
             "<li><strong>Omurga ve sinir sorunları</strong></li></ul>"
             "<p>Bu nedenle tanı için idrar tahlili, kan testleri ve gerekirse ultrason istenebilir.</p>"),
            ("Propalin nasıl etki eder?",
             "<p>Fenilpropanolamin, sempatik sinir sistemini uyaran (sempatomimetik) bir maddedir. İdrar kanalını çevreleyen düz kaslardaki alfa-adrenerjik reseptörleri uyararak sfinkterin kasılma gücünü artırır. Böylece idrar kesesi çıkışı daha sıkı kapanır ve kaçırma azalır.</p>"
             "<p>Çoğu köpekte iyileşme tedavinin ilk günlerinde fark edilir. Uygulama sıklığı ve miktarı veteriner hekim tarafından belirlenir; köpeğin yanıtına göre zamanla ayarlanabilir. İlaç bırakıldığında kaçırma genellikle geri döner; bu yüzden tedavi çoğu köpekte uzun süreli devam eder.</p>"),
            ("Kimlerde dikkatli olunmalı?",
             "<p>Fenilpropanolamin kalp atım hızını ve kan basıncını etkileyebilir. Kalp hastalığı, yüksek tansiyon, böbrek veya karaciğer yetmezliği, diyabet, Cushing sendromu ve glokomu olan köpeklerde hekim risk-yarar değerlendirmesi yapar. Gebe ve emziren köpeklerde kullanılmaz.</p>"
             "<h3>Olası yan etkiler</h3>"
             "<p>Huzursuzluk, yumuşak dışkı, iştahta değişiklik, nadiren saldırganlık, kalp ritminde değişiklik ve tansiyon yükselmesi görülebilir. Bu belirtilerden birini fark ederseniz veteriner hekiminize başvurun. Hekiminiz tedavi süresince tansiyon ölçümü isteyebilir.</p>"),
            ("Evde güvenli kullanım",
             "<ul><li>Şurubu çocukların ve köpeğin ulaşamayacağı bir yerde saklayın; köpekler tadını sevip şişeyi kemirebilir ve yüksek miktarda alım tehlikelidir.</li>"
             "<li>Kazara bir çocuk tarafından yutulursa hemen hekime başvurun.</li>"
             "<li>Ölçü şırıngasını kullandıktan sonra temizleyin.</li>"
             "<li>Kilolu köpeklerde kilo vermek de idrar kaçırmayı azaltmaya yardımcı olur.</li></ul>"),
        ],
        faqs=[
            ("Propalin erkek köpeklerde kullanılır mı?", "Propalin dişi köpeklerde üretral sfinkter yetersizliğine bağlı idrar kaçırma için ruhsatlıdır. Erkek köpeklerde idrar kaçırmanın nedenini ve tedavisini veteriner hekiminiz ayrıca değerlendirmelidir."),
            ("Propalin'i bırakırsam idrar kaçırma geri gelir mi?", "Çoğu köpekte evet. Propalin sfinkter gücünü ilaç alındığı sürece artırır; bu nedenle tedavi genellikle uzun süreli devam eder."),
            ("Köpeğim idrar kaçırıyor, hemen Propalin'e başlayabilir miyim?", "Hayır. Önce idrar yolu enfeksiyonu, taş, diyabet veya Cushing gibi nedenlerin dışlanması gerekir. Tedavi kararı muayene ve testlerden sonra verilir."),
            ("Kısırlaştırma her zaman idrar kaçırmaya yol açar mı?", "Hayır. Kısırlaştırılmış dişi köpeklerin yalnızca bir kısmında görülür; büyük ırklarda ve kilolu köpeklerde risk daha yüksektir."),
        ],
        products=["propalin"],
    ),
    # ------------------------------------------------------------------ VETORYL
    dict(
        slug="vetoryl-nedir",
        title="Vetoryl Nedir? Köpeklerde Cushing Sendromu Tedavisinde Trilostan",
        seo_title="Vetoryl Nedir? Köpeklerde Cushing Sendromu",
        desc="Vetoryl nedir, köpeklerde Cushing sendromunu nasıl kontrol eder? Belirtiler, tanı, trilostan tedavisinde takip testleri ve dikkat edilecek uyarı işaretleri.",
        date=D, cat="Endokrin ve Üreme",
        summary="Vetoryl nedir: Köpeklerde Cushing sendromunun (hiperadrenokortisizm) tedavisinde kullanılan, trilostan içeren sert kapsüllerdir. Böbreküstü bezinde kortizol üretimini azaltır. Yemekle birlikte verilir. Tedavi ömür boyu sürer ve düzenli kan testleriyle takip edilir; halsizlik, kusma ve iştahsızlık gibi belirtilerde hemen hekime başvurulmalıdır.",
        sections=[
            ("Vetoryl nedir?",
             "<p><strong>Vetoryl nedir</strong> sorusunu genellikle köpeğine yeni Cushing sendromu tanısı konmuş sahipler sorar. Vetoryl, Dechra tarafından üretilen ve etken madde olarak <strong>trilostan</strong> içeren bir veteriner ilacıdır. Köpeklerde hipofiz kaynaklı ve böbreküstü bezi (adrenal) kaynaklı hiperadrenokortisizmin tedavisinde kullanılır.</p>"
             "<p>Sitemizde <a href=\"../urun/vetoryl.html\">Vetoryl 10 mg</a> ve <a href=\"../urun/vetoryl.html\">Vetoryl 30 mg</a> kapsülleri bulunur. Kapsül gücü, köpeğin kilosu ve takip testlerinin sonucuna göre veteriner hekim tarafından seçilir.</p>"),
            ("Cushing sendromu nedir?",
             "<p>Cushing sendromu, böbreküstü bezlerinin <strong>kortizol</strong> hormonunu gereğinden fazla üretmesidir. Köpeklerde en sık nedeni, beyindeki hipofiz bezinde gelişen küçük ve genellikle iyi huylu bir tümördür. Daha az sıklıkla neden, böbreküstü bezinin kendisindeki bir tümördür. Uzun süre yüksek dozda kortizon içeren ilaç kullanımı da benzer bir tablo oluşturabilir.</p>"
             "<h3>Belirtiler</h3>"
             "<ul><li>Çok su içme ve çok idrara çıkma, evde idrar kaçırma</li>"
             "<li>Aşırı iştah, çöpü karıştırma</li>"
             "<li>Sarkık, şiş görünen karın</li>"
             "<li>İstirahatte bile hızlı soluma</li>"
             "<li>Gövdede simetrik tüy dökülmesi, ince deri, tüylerin geç uzaması</li>"
             "<li>Kas kaybı, egzersize dayanıksızlık</li>"
             "<li>Tekrarlayan deri ve idrar yolu enfeksiyonları</li></ul>"
             "<p>Belirtiler yavaş geliştiği için çoğu zaman “yaşlanma” sanılır. Genellikle orta yaşlı ve yaşlı köpeklerde görülür.</p>"),
            ("Tanı nasıl konur?",
             "<p>Cushing sendromunun tanısı tek bir testle konmaz. Veteriner hekim önce kan sayımı, biyokimya ve idrar tahlili yapar; karaciğer enzimlerinde (özellikle ALP) yükselme ve seyreltik idrar sık görülen bulgulardır. Ardından <strong>ACTH stimülasyon testi</strong> veya <strong>düşük doz deksametazon baskılama testi</strong> gibi özel hormon testleri yapılır. Karın ultrasonu, hastalığın hipofiz mi yoksa böbreküstü bezi kaynaklı mı olduğunu ayırt etmeye yardımcı olur.</p>"),
            ("Vetoryl nasıl etki eder?",
             "<p>Trilostan, böbreküstü bezinde kortizol yapımında görev alan bir enzimi (3-beta hidroksisteroid dehidrogenaz) baskılar. Böylece kortizol üretimi azalır ve belirtiler geriler. Su tüketimi ve iştah genellikle ilk haftalarda düzelmeye başlar; tüylerin uzaması ve karın görünümünün düzelmesi ise aylar sürebilir.</p>"
             "<p>Vetoryl hastalığı ortadan kaldırmaz, kontrol altında tutar. Bu yüzden tedavi genellikle ömür boyu sürer.</p>"),
            ("Tedavi süresince takip",
             "<h3>Düzenli kontrol testleri</h3>"
             "<p>Trilostan tedavisinde amaç, kortizolü ne fazla ne az, doğru aralıkta tutmaktır. Bu nedenle hekiminiz tedavinin ilk haftalarında daha sık, sonrasında düzenli aralıklarla kan testleri (ACTH stimülasyon testi veya kortizol ölçümü) ve biyokimya kontrolleri ister. Kapsül gücü bu sonuçlara göre ayarlanır.</p>"
             "<h3>Kapsülü yemekle verin</h3>"
             "<p>Vetoryl yemekle birlikte verildiğinde daha iyi emilir. Kapsülü açmayın veya bölmeyin; elleriniz kapsüle temas ettikten sonra yıkayın. Gebe olan veya gebelik planlayan kişilerin kapsüllere dokunmaması önerilir.</p>"
             "<h3>Uyarı işaretleri</h3>"
             "<p>Kortizol fazla düşerse (hipoadrenokortisizm) şu belirtiler görülebilir: belirgin halsizlik, iştahsızlık, kusma, ishal, titreme, bayılma. Bu durumda ilacı vermeyi durdurun ve hemen veteriner hekiminize başvurun.</p>"),
            ("Kimlerde kullanılmaz?",
             "<p>Ürün bilgisine göre birincil karaciğer hastalığı veya böbrek yetmezliği olan köpeklerde, çok düşük kilolu köpeklerde, gebe, emziren ya da damızlıkta kullanılacak hayvanlarda kullanılmaz. Kalp hastalığı, diyabet veya kansızlığı olan köpeklerde hekim özel değerlendirme yapar.</p>"),
        ],
        faqs=[
            ("Vetoryl Cushing sendromunu tamamen iyileştirir mi?", "Hayır. Vetoryl kortizol üretimini azaltarak hastalığı kontrol altında tutar. Tedavi genellikle ömür boyu sürer."),
            ("Vetoryl kedilerde kullanılır mı?", "Vetoryl köpekler için ruhsatlıdır. Kedilerde Cushing sendromu nadirdir ve tedavisi veteriner hekim tarafından ayrıca planlanır."),
            ("Vetoryl'in etkisi ne zaman görülür?", "Su tüketimi ve iştahtaki düzelme genellikle ilk haftalarda başlar. Tüy ve deri değişikliklerinin düzelmesi ise birkaç ay sürebilir."),
            ("Köpeğim Vetoryl kullanırken halsizleşti, ne yapmalıyım?", "Belirgin halsizlik, kusma, ishal veya iştahsızlık kortizolün fazla düştüğünü gösterebilir. İlacı vermeyi durdurun ve hemen veteriner hekiminize başvurun."),
        ],
        products=["vetoryl", "vetoryl"],
    ),
    # ------------------------------------------------------------------ ISOFLUTEK
    dict(
        slug="izofluran-nedir",
        title="İzofluran (Isoflutek) Nedir? Kedi ve Köpeklerde Gaz Anestezisi",
        seo_title="İzofluran (Isoflutek) Nedir? Gaz Anestezisi",
        desc="İzofluran nedir, kedi ve köpeklerde gaz anestezisi nasıl uygulanır, ne kadar güvenlidir? Isoflutek, anestezi öncesi hazırlık, izlem ve uyanma süreci.",
        date=D, cat="Anestezi",
        summary="İzofluran nedir: Kedi, köpek ve diğer hayvanlarda genel anestezinin başlatılması ve sürdürülmesi için kullanılan bir inhalasyon (gaz) anesteziğidir. Isoflutek, izofluran içeren bir üründür. Özel bir vaporizatör ile oksijenle birlikte solutulur; derinliği anlık ayarlanabilir ve hayvan genellikle hızla uyanır. Yalnızca veteriner hekim tarafından klinikte uygulanır.",
        sections=[
            ("İzofluran nedir?",
             "<p><strong>İzofluran nedir</strong> sorusu, kedisi ya da köpeği ameliyata alınacak sahiplerin en sık sorduğu sorulardan biridir. İzofluran, halojenli eter grubundan bir <strong>inhalasyon anesteziğidir</strong>; yani hayvana iğneyle değil, solunum yoluyla verilir. <a href=\"../urun/isoflutek-izofluran.html\">Isoflutek</a>, Karizoo tarafından üretilen ve izofluran içeren bir veteriner anestezi ürünüdür.</p>"
             "<p>Hızlı uyutma ve hızlı uyanma özelliği nedeniyle küçük ve büyük hayvan kliniklerinde en yaygın kullanılan gaz anesteziklerinden biridir. Bu ürün bir veteriner kliniği ürünüdür: Evde kullanılmaz, yalnızca kalibre edilmiş bir vaporizatörle ve hekim gözetiminde uygulanır.</p>"),
            ("Gaz anestezisi nasıl uygulanır?",
             "<p>Sıvı haldeki izofluran, <strong>vaporizatör</strong> adı verilen özel bir cihazda buharlaştırılır ve oksijenle (bazen oksijen ve azot protoksit karışımıyla) belirli bir oranda karıştırılır. Bu karışım hayvana maske veya nefes borusuna yerleştirilen bir tüp (entübasyon) aracılığıyla verilir.</p>"
             "<h3>Tipik bir anestezi süreci</h3>"
             "<ul><li><strong>Ön ilaçlama (premedikasyon):</strong> Hayvanı sakinleştiren ve ağrıyı önleyen ilaçlar verilir.</li>"
             "<li><strong>İndüksiyon:</strong> Hayvan çoğunlukla damar yoluyla verilen bir ilaçla uyutulur; bazı durumlarda doğrudan gazla uyutma yapılır.</li>"
             "<li><strong>İdame:</strong> Ameliyat boyunca anestezi izofluranla sürdürülür. Derinlik, vaporizatör ayarıyla anında değiştirilebilir.</li>"
             "<li><strong>Uyanma:</strong> Gaz kesildiğinde izofluran büyük ölçüde solunumla atılır ve hayvan genellikle kısa sürede uyanır.</li></ul>"),
            ("Neden tercih edilir?",
             "<ul><li><strong>Kontrol edilebilirlik:</strong> Anestezi derinliği dakikalar içinde artırılıp azaltılabilir.</li>"
             "<li><strong>Hızlı uyanma:</strong> Hayvan ameliyat sonrası kısa sürede kendine gelir.</li>"
             "<li><strong>Vücutta çok az işlenir:</strong> İzofluranın çok küçük bir kısmı karaciğerde metabolize edilir; büyük kısmı akciğerlerden değişmeden atılır.</li>"
             "<li><strong>Birçok türde kullanım:</strong> Kedi ve köpeklerin yanı sıra kuşlar, tavşanlar, kemirgenler ve egzotik hayvanlarda da kullanılır.</li></ul>"),
            ("Anestezi ne kadar güvenli?",
             "<p>Hiçbir anestezi tamamen risksiz değildir; ancak modern anestezi ilaçları, doğru hazırlık ve iyi izlemle sağlıklı hayvanlarda ciddi komplikasyon riski düşüktür. İzofluran, uygulanan miktarla orantılı olarak solunumu ve kan basıncını baskılayabilir. Bu yüzden ameliyat sırasında hayvan sürekli izlenir.</p>"
             "<h3>Ameliyat sırasında neler izlenir?</h3>"
             "<ul><li>Kalp atım hızı ve ritmi (EKG)</li>"
             "<li>Kandaki oksijen düzeyi (pulse oksimetre)</li>"
             "<li>Solunum ve soluk havadaki karbondioksit</li>"
             "<li>Kan basıncı ve vücut ısısı</li></ul>"
             "<p>Ürün bilgisine göre malign hipertermiye yatkın hayvanlarda kullanılmaz.</p>"),
            ("Sahip olarak anesteziye nasıl hazırlanırsınız?",
             "<h3>Ameliyattan önce</h3>"
             "<ul><li>Aç bırakma süresini hekiminizin talimatına göre uygulayın; yavrular ve küçük hayvanlar için süre farklı olabilir.</li>"
             "<li>Hayvanınızın kullandığı tüm ilaçları, takviyeleri ve önceki anestezi deneyimlerini hekiminize bildirin.</li>"
             "<li>Özellikle yaşlı hayvanlarda anestezi öncesi kan testleri ve gerekirse kalp değerlendirmesi isteyin.</li></ul>"
             "<h3>Ameliyattan sonra</h3>"
             "<ul><li>İlk saatlerde sersemlik ve dengesizlik normaldir; hayvanı sessiz, sıcak bir odada dinlendirin.</li>"
             "<li>Merdiven ve yüksek yerlerden uzak tutun.</li>"
             "<li>Su ve mamayı hekiminizin önerdiği zamanda, az miktarda verin.</li>"
             "<li>Kusma, nefes almada zorluk, soluk diş eti veya aşırı halsizlik görürseniz hemen kliniği arayın.</li></ul>"
             "<p>Ameliyat sonrası bulantıyı azaltmak için hekiminiz <a href=\"cerenia-nedir.html\">Cerenia</a> gibi ilaçlar da kullanabilir.</p>"),
        ],
        faqs=[
            ("İzofluran evde kullanılabilir mi?", "Hayır. İzofluran yalnızca kalibre edilmiş bir vaporizatörle, oksijen desteği ve hasta izlem cihazlarının bulunduğu bir klinikte veteriner hekim tarafından uygulanır."),
            ("Gaz anestezisi iğne anestezisinden daha mı güvenli?", "Gaz anestezisinin en önemli avantajı, derinliğin anlık ayarlanabilmesi ve hızlı uyanmadır. Hangi yöntemin uygun olduğuna hayvanın durumu ve yapılacak işleme göre veteriner hekim karar verir."),
            ("Yaşlı köpeğime anestezi verilebilir mi?", "Yaş tek başına bir engel değildir. Anestezi öncesi kan testleri ve muayeneyle risk değerlendirilir, anestezi protokolü hayvana göre planlanır."),
            ("Kedim anesteziden sonra ne zaman toparlanır?", "İzofluranla yapılan anestezilerde uyanma genellikle hızlıdır. Ön ilaçlar ve ağrı kesiciler nedeniyle aynı gün içinde sersemlik görülebilir; ertesi gün belirgin halsizlik devam ediyorsa kliniği arayın."),
        ],
        products=["isoflutek-izofluran"],
    ),
]

ILAC_POSTS += [
    # ------------------------------------------------------------------ PALLADIA
    dict(
        slug="palladia-nedir",
        title="Palladia Nedir? Köpeklerde Mast Hücreli Tümör Tedavisinde Toseranib",
        seo_title="Palladia Nedir? Köpeklerde Mast Hücreli Tümör",
        desc="Palladia nedir, köpeklerde mast hücreli tümörde nasıl etki eder? Toseranib tedavisinde yan etkiler, takip testleri ve tabletlerin güvenli kullanımı.",
        date=D, cat="Onkoloji",
        summary="Palladia nedir: Köpeklerde tekrarlayan ve cerrahiyle çıkarılamayan mast hücreli tümörlerin tedavisinde kullanılan, toseranib fosfat içeren ağızdan verilen bir kanser ilacıdır. Tümör büyümesini ve tümörü besleyen damar oluşumunu sağlayan reseptörleri bloke eder. Tedavi düzenli kan testleriyle izlenir; tabletler eldivenle tutulmalı ve bölünmemelidir.",
        sections=[
            ("Palladia nedir?",
             "<p><strong>Palladia nedir</strong> sorusunu genellikle köpeğine mast hücreli tümör tanısı konmuş ve ameliyatın tek başına yeterli olmayacağını öğrenmiş sahipler sorar. Palladia, Zoetis tarafından üretilen ve etken madde olarak <strong>toseranib fosfat</strong> içeren, köpekler için geliştirilmiş ağızdan verilen bir kanser ilacıdır.</p>"
             "<p>Sitemizde <a href=\"../urun/palladia.html\">Palladia 10 mg</a>, <a href=\"../urun/palladia.html\">Palladia 15 mg</a> ve <a href=\"../urun/palladia.html\">Palladia 50 mg</a> film kaplı tabletleri bulunur. Farklı güçler, köpeğin kilosuna göre doğru miktarın ayarlanabilmesi içindir; seçim veteriner hekim tarafından yapılır.</p>"),
            ("Mast hücreli tümör nedir?",
             "<p>Mast hücreli tümör, köpeklerde en sık görülen deri tümörlerinden biridir. Mast hücreleri normalde alerjik reaksiyonlarda görev alan ve histamin gibi maddeler içeren bağışıklık hücreleridir. Bu hücrelerden gelişen tümörler; küçük, yumuşak bir şişlikten kızarık, kaşıntılı ve boyutu gün içinde değişen bir kitleye kadar çok farklı görünebilir.</p>"
             "<h3>Tanı ve derecelendirme</h3>"
             "<p>Tanı genellikle ince iğne aspirasyonu (sitoloji) ile konur. Tümörün ne kadar agresif olduğunu belirlemek için biyopsiyle derecelendirme yapılır (Patnaik veya Kiupel sistemleri). Lenf düğümleri, karın organları ve kan testleriyle hastalığın yayılımı değerlendirilir.</p>"),
            ("Palladia hangi köpeklerde kullanılır?",
             "<p>Palladia; tekrarlayan, cerrahiyle çıkarılamayan, Patnaik derece II veya III deri mast hücreli tümörlerinin tedavisinde kullanılır. Ameliyatın mümkün olduğu durumlarda ilk seçenek genellikle cerrahidir. Tümör konumu nedeniyle ameliyatın zor olduğu, metastaz yapmamış bazı tümörlerde ise tümör içine uygulanan <a href=\"stelfonta-nedir.html\">Stelfonta</a> bir alternatif olarak değerlendirilebilir.</p>"
             "<h3>Nasıl etki eder?</h3>"
             "<p>Toseranib bir <strong>tirozin kinaz inhibitörüdür</strong>. Mast hücreli tümörlerde sıklıkla aşırı çalışan KIT reseptörünü ve tümörün kendisini besleyen yeni damarları oluşturmasında rol oynayan VEGFR ile PDGFR reseptörlerini bloke eder. Böylece tümör hücrelerinin çoğalması ve tümörün beslenmesi baskılanır.</p>"),
            ("Tedavi sürecinde neler beklenir?",
             "<h3>Düzenli kontroller</h3>"
             "<p>Tedavinin ilk haftalarında daha sık, sonrasında düzenli aralıklarla muayene, kan sayımı, biyokimya, idrar ve tansiyon kontrolleri yapılır. Tümörün boyutları ölçülerek yanıt değerlendirilir. Hekiminiz yan etkilere göre tedaviye ara verebilir veya miktarı değiştirebilir.</p>"
             "<h3>Olası yan etkiler</h3>"
             "<p>En sık görülenler mide-bağırsak yan etkileridir: ishal, iştahsızlık, kusma ve kilo kaybı. Ayrıca topallık, beyaz kan hücrelerinde azalma, idrarda protein kaybı ve tansiyon yükselmesi görülebilir. Kusma yönetiminde hekiminiz <a href=\"cerenia-nedir.html\">Cerenia</a> gibi ilaçlardan yararlanabilir.</p>"
             "<p>Şu durumlarda tabletleri vermeye ara verin ve hekiminizi hemen arayın: kanlı veya siyah dışkı, kanlı kusma, iki günden uzun süren ishal ya da iştahsızlık, belirgin halsizlik.</p>"),
            ("Tabletlerin evde güvenli kullanımı",
             "<p>Palladia bir kanser ilacıdır ve insanlarda da etkileri olabilir. Ev halkını korumak için:</p>"
             "<ul><li>Tabletlere eldivenle dokunun; tabletleri <strong>bölmeyin, ezmeyin</strong>.</li>"
             "<li>Tableti mamanın içine saklayarak veriyorsanız köpeğin tamamını yediğinden emin olun.</li>"
             "<li>Gebe olan veya gebelik planlayan kişiler ve çocuklar tabletlere dokunmamalıdır.</li>"
             "<li>Tedavi süresince köpeğinizin dışkısını, idrarını ve kusmuğunu eldivenle temizleyip poşetleyerek atın.</li>"
             "<li>Tabletleri çocukların ve hayvanların ulaşamayacağı bir yerde saklayın.</li></ul>"),
            ("Kimlerde kullanılmaz?",
             "<p>Ürün bilgisine göre gebe, emziren veya damızlıkta kullanılacak köpeklerde, belirli bir yaşın ve kilonun altındaki köpeklerde ve mide-bağırsak kanaması şüphesi olan köpeklerde kullanılmaz. Köpeğinizin başka bir hastalığı veya kullandığı ilaçlar varsa onkoloji planı yapılırken mutlaka belirtin.</p>"),
        ],
        faqs=[
            ("Palladia kanseri tamamen iyileştirir mi?", "Palladia'nın amacı tümörü küçültmek veya büyümesini durdurmak ve yaşam kalitesini korumaktır. Yanıt köpekten köpeğe değişir; beklentileri veteriner hekiminizle konuşun."),
            ("Palladia tabletlerini bölebilir miyim?", "Hayır. Palladia tabletleri bölünmemeli ve ezilmemelidir. Doğru miktar, farklı güçteki tabletlerle hekim tarafından ayarlanır."),
            ("Palladia kedilerde kullanılır mı?", "Palladia köpekler için ruhsatlıdır. Kedilerde kanser tedavisi veteriner hekim tarafından ayrıca planlanmalıdır."),
            ("Palladia ile Stelfonta arasındaki fark nedir?", "Palladia ağızdan verilen ve tüm vücutta etki eden bir ilaçtır. Stelfonta ise doğrudan tümörün içine enjekte edilen, yerel etkili bir tedavidir. Hangisinin uygun olduğu tümörün tipine, yerine ve yayılımına göre belirlenir."),
        ],
        products=["palladia", "palladia", "palladia"],
    ),
    # ------------------------------------------------------------------ STELFONTA
    dict(
        slug="stelfonta-nedir",
        title="Stelfonta Nedir? Köpeklerde Mast Hücreli Tümöre Ameliyatsız Tedavi",
        seo_title="Stelfonta Nedir? Köpeklerde Mast Hücre Tümörü",
        desc="Stelfonta nedir, mast hücreli tümörü ameliyatsız nasıl yok eder? Tigilanol tiglat enjeksiyonu, uygulama sonrası yara süreci ve evde yara bakımı.",
        date=D, cat="Onkoloji",
        summary="Stelfonta nedir: Köpeklerde metastaz yapmamış mast hücreli tümörlerin tedavisinde, doğrudan tümörün içine enjekte edilen tigilanol tiglat içeren bir ilaçtır. Tümör dokusunu yerel olarak yıkar; birkaç gün içinde tümör yerinde bir yara oluşur ve bu yara genellikle birkaç hafta içinde iyileşir. Uygulama veteriner hekim tarafından, destek ilaçlarla birlikte yapılır.",
        sections=[
            ("Stelfonta nedir?",
             "<p><strong>Stelfonta nedir</strong> sorusu genellikle köpeğinin tümörünün ameliyatla çıkarılmasının zor olduğunu öğrenen sahiplerden gelir. <a href=\"../urun/stelfonta.html\">Stelfonta</a>, Virbac tarafından sunulan ve etken madde olarak <strong>tigilanol tiglat</strong> içeren bir kanser ilacıdır. Tümörün içine enjekte edilir ve tümörü ameliyatsız olarak yok etmeyi amaçlar.</p>"
             "<p>Tigilanol tiglat, Avustralya'ya özgü bir ağacın tohumlarında bulunan bir molekülden geliştirilmiştir.</p>"),
            ("Hangi tümörlerde kullanılır?",
             "<p>Stelfonta, köpeklerde metastaz yapmamış (lenf düğümlerine veya iç organlara yayılmamış) şu mast hücreli tümörlerin tedavisinde kullanılır:</p>"
             "<ul><li>Vücudun herhangi bir yerindeki, cerrahiyle çıkarılamayan <strong>deri (kutanöz) mast hücreli tümörleri</strong></li>"
             "<li>Bacakların alt kısmında, dirsek ve arka bacakta tarsal eklem (topuk) hizası ve altında yer alan <strong>deri altı mast hücreli tümörleri</strong></li></ul>"
             "<p>Bu bölgelerde ameliyat, yeterli sağlam doku bırakılarak tümör çıkarmayı zorlaştırabilir. Stelfonta bu durumlarda bir seçenek sunar. Tümör boyutunun ürün bilgisindeki sınırlar içinde olması gerekir. Mast hücreli tümörün tanısı ve derecelendirmesi hakkında daha fazla bilgi için <a href=\"palladia-nedir.html\">Palladia</a> yazımıza bakabilirsiniz.</p>"),
            ("Stelfonta nasıl etki eder?",
             "<p>Tigilanol tiglat tümörün içine verildiğinde üç şey olur: Tümör hücrelerinin zarı bozulur, tümörü besleyen kan damarları geçirgenleşip tıkanır ve bölgeye yoğun bir iltihabi yanıt gelir. Sonuçta tümör dokusu ölür (nekroz) ve vücuttan atılır. Geride kalan yara, sağlıklı dokuyla kapanarak iyileşir.</p>"),
            ("Uygulama günü",
             "<p>Uygulama veteriner hekim tarafından klinikte yapılır. Çoğu köpekte genel anestezi gerekmez; hafif sedasyon yeterli olabilir. Mast hücreleri uyarıldığında histamin gibi maddeler salgılar ve bu durum tehlikeli reaksiyonlara yol açabilir. Bu nedenle uygulamadan önce ve sonra hekiminizin vereceği <strong>destek ilaçlar</strong> (kortikosteroid ve antihistaminikler) tedavinin ayrılmaz parçasıdır; bunları hekiminizin söylediği şekilde eksiksiz verin.</p>"),
            ("Uygulamadan sonra neler beklenir?",
             "<h3>İlk günler</h3>"
             "<p>Enjeksiyondan sonraki saatlerde tümör bölgesinde şişlik, kızarıklık ve morarma görülür. Birkaç gün içinde tümör koyulaşır, sertleşir ve dökülür. Bu, tedavinin beklenen ve istenen bir sonucudur.</p>"
             "<h3>Yara dönemi</h3>"
             "<p>Tümörün döküldüğü yerde açık bir yara oluşur. Yara ilk bakışta korkutucu görünebilir; ancak genellikle temiz bir şekilde iyileşir ve çoğu köpekte birkaç hafta içinde kapanır. Yara iyileşirken hafif akıntı ve koku olabilir.</p>"
             "<h3>Ağrı ve konfor</h3>"
             "<p>İlk günlerde bölgede ağrı olabilir. Hekiminiz gerekirse ağrı kesici verir. Topallık veya iştahsızlık uzarsa hekiminizi bilgilendirin.</p>"),
            ("Evde yara bakımı",
             "<ul><li>Köpeğinizin yarayı yalamasını, ısırmasını önleyin; gerekirse koruyucu yaka kullanın.</li>"
             "<li>Hekiminiz önermedikçe yarayı bandajla kapatmayın, krem sürmeyin.</li>"
             "<li>Yarayı temiz ve kuru tutun; temizlik için hekiminizin önerdiği yöntemi kullanın.</li>"
             "<li>Yara bölgesine çıplak elle dokunmayın; temizlik sırasında eldiven kullanın.</li>"
             "<li>Kontrol muayenelerini aksatmayın.</li></ul>"
             "<h3>Hemen hekime başvurun</h3>"
             "<p>Yüzde şişme, kusma, nefes almada zorluk, belirgin halsizlik, soluk diş eti veya yaranın hızla büyümesi gibi durumlarda vakit kaybetmeden kliniği arayın.</p>"),
            ("Saklama",
             "<p>Stelfonta buzdolabında (2–8 °C) saklanır ve ışıktan korunur. Uygulamayı veteriner hekim yaptığından, ürünün teslim alındıktan sonra soğuk zincir bozulmadan kliniğe ulaştırılması önemlidir. Bkz. <a href=\"buzdolabinda-saklanan-veteriner-ilaclari.html\">soğuk zincir rehberi</a>.</p>"),
        ],
        faqs=[
            ("Stelfonta ameliyatın yerini tutar mı?", "Uygun seçilmiş, metastaz yapmamış mast hücreli tümörlerde Stelfonta ameliyata alternatif olabilir. Hangi yöntemin uygun olduğuna tümörün tipi, yeri ve boyutuna göre veteriner hekim karar verir."),
            ("Stelfonta sonrası oluşan yara normal mi?", "Evet. Tümör dokusunun ölüp dökülmesiyle yara oluşması tedavinin beklenen sonucudur. Yara genellikle birkaç hafta içinde iyileşir."),
            ("Stelfonta uygulamasından sonra yara kapatılmalı mı?", "Hekiminiz özellikle önermedikçe yara bandajla kapatılmaz. Köpeğin yarayı yalaması ise koruyucu yaka ile önlenmelidir."),
            ("Stelfonta kedilerde kullanılır mı?", "Stelfonta köpekler için ruhsatlıdır. Kedilerdeki tümörlerin tedavisi veteriner hekim tarafından ayrıca planlanır."),
        ],
        products=["stelfonta", "palladia"],
    ),
    # ------------------------------------------------------------------ SUPRELORIN
    dict(
        slug="suprelorin-nedir",
        title="Suprelorin Nedir? Erkek Köpeklerde Geri Dönüşümlü Kısırlaştırma İmplantı",
        seo_title="Suprelorin Nedir? Kimyasal Kısırlaştırma",
        desc="Suprelorin nedir, erkek köpeklerde kimyasal kısırlaştırma nasıl çalışır? 4,7 mg ve 9,4 mg implant farkı, etki süresi, yan etkiler ve cerrahiyle farkı.",
        date=D, cat="Endokrin ve Üreme",
        summary="Suprelorin nedir: Erkek köpeklerde geçici ve geri dönüşümlü kısırlık sağlayan, deslorelin içeren bir deri altı implantıdır. Testosteron üretimini baskılar. 4,7 mg implant en az 6 ay, 9,4 mg implant en az 12 ay etki gösterir. İmplantın etkisi hemen başlamaz; ilk haftalarda köpek hâlâ dölleyebilir.",
        sections=[
            ("Suprelorin nedir?",
             "<p><strong>Suprelorin nedir</strong> sorusu genellikle köpeğini kısırlaştırmak isteyen ama ameliyat konusunda kararsız olan ya da ilerde damızlık olarak kullanma ihtimalini korumak isteyen sahiplerden gelir. Suprelorin, Virbac tarafından üretilen ve etken madde olarak <strong>deslorelin</strong> içeren bir deri altı implantıdır. Erkek köpeklerde testosteron üretimini baskılayarak geçici kısırlık sağlar. Bu yönteme halk arasında <strong>kimyasal kısırlaştırma</strong> denir.</p>"
             "<p>Sitemizde iki seçenek bulunur: en az 6 ay etkili <a href=\"../urun/suprelorin.html\">Suprelorin 4,7 mg</a> ve en az 12 ay etkili <a href=\"../urun/suprelorin.html\">Suprelorin 9,4 mg</a>.</p>"),
            ("Suprelorin nasıl etki eder?",
             "<p>Deslorelin, beyindeki hipofiz bezini uyaran GnRH hormonunun güçlü bir benzeridir (GnRH agonisti). İmplant, deslorelini uzun süre boyunca yavaş ve sürekli salar.</p>"
             "<p>Başlangıçta hipofiz uyarılır ve testosteron kısa bir süre <strong>artabilir</strong>. Sürekli uyarı karşısında hipofiz bir süre sonra yanıt vermeyi bırakır; testosteron ve sperm üretimi düşer. Etki sürdüğü müddetçe köpek kısır kalır. İmplantın etkisi bittiğinde hormon düzeyleri ve üreme yeteneği genellikle geri döner.</p>"),
            ("4,7 mg ve 9,4 mg arasındaki fark",
             "<ul><li><strong>Suprelorin 4,7 mg:</strong> Sağlıklı, kısırlaştırılmamış erkek köpeklerde en az 6 ay süreyle geçici kısırlık sağlar.</li>"
             "<li><strong>Suprelorin 9,4 mg:</strong> En az 12 ay süreyle geçici kısırlık sağlar. Erkek gelinciklerde de kullanım endikasyonu vardır.</li></ul>"
             "<p>Hangi implantın uygun olduğu, köpeğinizin yaşı, sağlık durumu ve hedeflenen süreye göre veteriner hekiminizle birlikte belirlenir. Etkinin gerçek süresi köpekten köpeğe değişebilir.</p>"),
            ("Uygulama ve etkinin başlaması",
             "<h3>Uygulama</h3>"
             "<p>İmplant, önceden yüklü bir aplikatörle genellikle iki kürek kemiği arasındaki gevşek deri altına yerleştirilir. İşlem birkaç saniye sürer, çoğu köpekte anestezi gerekmez. Uygulama veteriner hekim tarafından yapılır.</p>"
             "<h3>Kısırlık hemen başlamaz</h3>"
             "<p>Bu, sahiplerin en çok gözden kaçırdığı noktadır. İmplant yerleştirildikten sonra köpek bir süre (genellikle ilk 6 hafta) <strong>hâlâ dölleyebilir</strong>. Bu dönemde köpeğinizi kızgınlıktaki dişilerden uzak tutun. Başlangıçtaki testosteron artışına bağlı olarak bazı köpeklerde ilk haftalarda cinsel davranışlarda geçici artış görülebilir.</p>"),
            ("Tedavi süresince neler olur?",
             "<ul><li><strong>Testis küçülmesi:</strong> Testislerin boyutunun küçülmesi beklenen bir etkidir; implantın etkisi bitince genellikle eski haline döner.</li>"
             "<li><strong>Uygulama yerinde şişlik:</strong> Birkaç gün süren hafif şişlik görülebilir.</li>"
             "<li><strong>Tüy ve kilo değişiklikleri:</strong> Bazı köpeklerde tüy yapısında değişiklik ve iştah artışı görülebilir; kilo takibi yapın.</li>"
             "<li><strong>Davranış:</strong> Testosterona bağlı bazı davranışlar azalabilir; ancak her davranış sorunu hormona bağlı değildir ve implant bir davranış tedavisi olarak değerlendirilmemelidir.</li></ul>"),
            ("Cerrahi kısırlaştırma ile karşılaştırma",
             "<p>Cerrahi kısırlaştırma kalıcıdır ve tek seferlik bir işlemdir. Suprelorin ise ameliyat ve anestezi gerektirmez, geri dönüşümlüdür; ancak etkinin sürmesi için düzenli olarak yenilenmesi gerekir. Geri dönüşümlü olması, ilerde damızlık olarak kullanılma ihtimali olan köpeklerde veya kısırlaştırmanın etkilerini önce görmek isteyen sahipler için bir avantajdır. Hangi yöntemin uygun olduğunu köpeğinizin ırkı, yaşı ve sağlık durumuna göre veteriner hekiminizle konuşun.</p>"),
        ],
        faqs=[
            ("Suprelorin takıldıktan hemen sonra köpeğim kısır olur mu?", "Hayır. Kısırlık hemen başlamaz; köpek ilk haftalarda (genellikle ilk 6 hafta) hâlâ dölleyebilir. Bu dönemde kızgınlıktaki dişilerden uzak tutulmalıdır."),
            ("Suprelorin'in etkisi bittiğinde ne olur?", "İmplantın etkisi bittiğinde testosteron üretimi ve üreme yeteneği genellikle geri döner. Etkinin devam etmesi isteniyorsa hekiminiz yeni implantın zamanını planlar."),
            ("Suprelorin dişi köpeklerde kullanılır mı?", "Hayır. Sitemizdeki Suprelorin implantları erkek köpekler (9,4 mg için ayrıca erkek gelincikler) için ruhsatlıdır."),
            ("Suprelorin saldırganlığı geçirir mi?", "Suprelorin kısırlaştırma amacıyla ruhsatlıdır. Saldırganlık gibi davranış sorunlarının birçok nedeni olabilir; değerlendirme için veteriner hekiminize danışın."),
        ],
        products=["suprelorin", "suprelorin"],
    ),
    # ------------------------------------------------------------------ MILTEFORAN
    dict(
        slug="milteforan-nedir",
        title="Milteforan Nedir? Köpeklerde Leishmaniasis Tedavisinde Miltefosin",
        seo_title="Milteforan Nedir? Köpeklerde Leishmaniasis",
        desc="Milteforan nedir, köpeklerde leishmaniasis tedavisinde nasıl kullanılır? Miltefosinin etkisi, yemekle verilmesinin önemi, yan etkileri ve güvenli kullanım.",
        date=D, cat="Antiparaziter",
        summary="Milteforan nedir: Köpeklerde leishmaniasis tedavisinde kullanılan, miltefosin içeren ağızdan verilen bir solüsyondur. Leishmania parazitinin hücre zarını bozarak çoğalmasını engeller. Yemekle birlikte verilir; tedavi genellikle başka bir ilaçla birlikte planlanır ve ömür boyu takip gerektirir. Gebe kişiler ürüne temas etmemelidir.",
        sections=[
            ("Milteforan nedir?",
             "<p><strong>Milteforan nedir</strong> sorusunu genellikle köpeğine leishmaniasis tanısı konmuş sahipler sorar. Milteforan, Virbac tarafından üretilen ve etken madde olarak <strong>miltefosin</strong> içeren bir oral solüsyondur. Köpeklerde leishmaniasisin tedavisinde kullanılır.</p>"
             "<p>Sitemizde iki ambalaj bulunur: <a href=\"../urun/milteforan.html\">Milteforan 60 ml</a> ve <a href=\"../urun/milteforan.html\">Milteforan 90 ml</a>. Ambalaj, köpeğin kilosuna göre tedavi boyunca yeterli miktarı sağlayacak şekilde seçilir.</p>"),
            ("Leishmaniasis ve Kıbrıs",
             "<p>Leishmaniasis, kum sinekleriyle bulaşan Leishmania parazitinin neden olduğu ciddi bir hastalıktır ve Kıbrıs dahil Akdeniz havzasında yaygındır. Göz çevresinde tüy dökülmesi, kepekli deri, tırnak uzaması, kilo kaybı, lenf düğümü büyümesi ve böbrek sorunları başlıca belirtilerdir.</p>"
             "<p>Hastalığın bulaşması, belirtileri ve korunma yolları için <a href=\"kopeklerde-leishmaniasis.html\">Kıbrıs'ta Köpeklerde Leishmaniasis</a> rehberimizi okumanızı öneririz.</p>"),
            ("Milteforan nasıl etki eder?",
             "<p>Miltefosin, Leishmania parazitinin hücre zarının yapısını ve parazitin içindeki sinyal yollarını bozarak parazitin ölümüne yol açar. Ayrıca köpeğin bağışıklık yanıtını parazite karşı daha etkili hale getirmeye katkıda bulunduğu düşünülmektedir.</p>"
             "<p>Milteforan böbrekler üzerinden atılmaz; bu nedenle böbrek değerleri sınırda olan bazı köpeklerde hekimlerin tercih ettiği seçeneklerden biridir.</p>"
             "<h3>Kombine tedavi</h3>"
             "<p>Leishmaniasis tedavisinde Milteforan çoğu zaman, parazitin çoğalmasını uzun süre baskılayan başka bir ilaçla birlikte kullanılır. Tedavi planı, hastalığın evresine ve böbrek durumuna göre veteriner hekim tarafından belirlenir.</p>"),
            ("Evde nasıl verilir?",
             "<h3>Mutlaka yemekle</h3>"
             "<p>Milteforan, ambalajdaki ölçü şırıngasıyla ölçülerek yemeğin üzerine verilir ya da az miktarda yemeğe karıştırılır. Yemekle verilmesi kusma ve ishal riskini azaltır. Köpeğin yemeğin tamamını yediğinden emin olun.</p>"
             "<h3>Kür süresi boyunca aksatmayın</h3>"
             "<p>Milteforan belirli süreli bir kür olarak uygulanır. Kür süresini ve miktarı hekiminiz belirler. Doz atlanırsa ne yapılacağını kendiniz kararlaştırmayın, kliniği arayın.</p>"),
            ("Olası yan etkiler",
             "<p>En sık görülen yan etkiler kusma, ishal ve iştahsızlıktır; genellikle hafiftir ve tedavi sürerken geçer. Kusma veya ishal birkaç günden uzun sürerse, köpek yemek yemiyorsa veya halsizleşirse veteriner hekiminize başvurun. Hekim gerekirse kusma önleyici destek ekleyebilir.</p>"),
            ("Güvenlik uyarıları",
             "<ul><li><strong>Gebe kadınlar ürüne dokunmamalıdır.</strong> Miltefosin gelişen bebek için zararlı olabilir.</li>"
             "<li>Ürünü uygularken tek kullanımlık eldiven giyin; ciltle temas ederse hemen bol suyla yıkayın.</li>"
             "<li>Ürün gözle temas ederse gözü bol suyla yıkayın.</li>"
             "<li>Gebe, emziren veya damızlıkta kullanılacak köpeklerde kullanılmaz.</li>"
             "<li>Ürünü çocukların ulaşamayacağı yerde saklayın.</li></ul>"),
            ("Tedavi sonrası takip",
             "<p>Leishmaniasis genellikle tamamen yok edilemez; tedaviyle klinik belirtiler geriler ve köpek uzun süre iyi bir yaşam sürebilir. Bu yüzden tedavi sonrasında düzenli kan testleri, idrar testleri ve antikor ölçümleriyle takip yapılır. Tedavi gören köpeklerin de kum sineği ısırıklarından korunmaya devam etmesi gerekir; bu hem köpeği hem çevresini korur.</p>"),
        ],
        faqs=[
            ("Milteforan leishmaniasisi tamamen iyileştirir mi?", "Leishmaniasis çoğu köpekte vücuttan tamamen temizlenemez. Tedaviyle belirtiler geriler, köpek uzun süre iyi bir yaşam sürebilir; ancak ömür boyu takip gerekir."),
            ("Milteforan'ı aç karnına verebilir miyim?", "Hayır. Milteforan yemekle birlikte verilmelidir; bu, kusma ve ishal gibi yan etkileri azaltır."),
            ("60 ml mi 90 ml mi almalıyım?", "Ambalaj, köpeğin kilosuna göre tedavi boyunca gereken miktara göre seçilir. Doğru ambalajı veteriner hekiminiz belirler."),
            ("Leishmaniasisli köpek insanlara bulaştırır mı?", "Hastalık köpekle normal temas yoluyla değil, kum sineği ısırığıyla bulaşır. Köpeğinizi kum sineklerinden korumak hem onun hem çevresinin sağlığı için önemlidir."),
        ],
        products=["milteforan", "milteforan"],
    ),
    # ------------------------------------------------------------------ IMMITICIDE
    dict(
        slug="immiticide-nedir",
        title="Immiticide Nedir? Köpeklerde Kalp Kurdu Tedavisinde Melarsomin",
        seo_title="Immiticide Nedir? Köpeklerde Kalp Kurdu",
        desc="Immiticide nedir, kalp kurdu tedavisi nasıl uygulanır? Melarsomin enjeksiyonu, tedavi öncesi hazırlık, egzersiz kısıtlaması ve evde izlenecek uyarı işaretleri.",
        date=D, cat="Antiparaziter",
        summary="Immiticide nedir: Köpeklerde erişkin kalp kurdu (Dirofilaria immitis) enfeksiyonunun tedavisinde kullanılan, melarsomin içeren bir enjeksiyonluk ilaçtır. Bel bölgesindeki kaslara derin enjeksiyonla, klinikte uygulanır. Ölen kurtların akciğer damarlarını tıkama riski nedeniyle tedavi süresince sıkı egzersiz kısıtlaması hayati önem taşır.",
        sections=[
            ("Immiticide nedir?",
             "<p><strong>Immiticide nedir</strong> sorusunu genellikle köpeğinin kalp kurdu testi pozitif çıkmış sahipler sorar. <a href=\"../urun/immiticide.html\">Immiticide</a>, Boehringer Ingelheim tarafından üretilen ve etken madde olarak <strong>melarsomin dihidroklorür</strong> içeren bir veteriner ilacıdır. Köpeklerde kalbin sağ tarafına ve akciğer atardamarlarına yerleşmiş erişkin kalp kurtlarını öldürmek için kullanılır.</p>"
             "<p>Melarsomin, arsenik bazlı bir ilaçtır ve erişkin kalp kurtlarına etkili olduğu bilinen ilaçlardandır. Toz ve çözücü olarak sunulur, uygulamadan önce hazırlanır.</p>"),
            ("Kalp kurdu hastalığı kısaca",
             "<p>Kalp kurdu, sivrisineklerle bulaşan ve köpeğin kalbine ve akciğer damarlarına yerleşen bir parazittir. Erişkin kurtlar yıllarca yaşayabilir ve damarlarda kalıcı hasara yol açar. Öksürük, egzersize dayanıksızlık, çabuk yorulma, kilo kaybı ve ileri dönemde karında sıvı birikimi başlıca belirtilerdir.</p>"
             "<p>Hastalığın bulaşması, tanısı ve korunma yolları için <a href=\"kopeklerde-kalp-kurdu.html\">Köpeklerde Kalp Kurdu</a> rehberimize göz atabilirsiniz.</p>"),
            ("Tedavi nasıl planlanır?",
             "<p>Kalp kurdu tedavisi tek bir enjeksiyondan ibaret değildir; birkaç aya yayılan bir protokol olarak planlanır.</p>"
             "<h3>Tedavi öncesi değerlendirme</h3>"
             "<p>Veteriner hekim; hastalığın şiddetini belirlemek için muayene, kan testleri, göğüs röntgeni ve gerekirse kalp ultrasonu yapar. Köpeğin genel durumu tedavi protokolünü belirler.</p>"
             "<h3>Hazırlık dönemi</h3>"
             "<p>Uluslararası kabul gören protokollerde melarsomin öncesinde, kurtların içinde yaşayan Wolbachia bakterisine karşı bir antibiyotik ve kandaki yavru kurtlara (mikrofilarya) karşı koruyucu ilaçlar verilir. Bu hazırlık, kurtları zayıflatır ve tedavi sırasındaki reaksiyon riskini azaltır.</p>"
             "<h3>Melarsomin enjeksiyonları</h3>"
             "<p>Immiticide, bel bölgesindeki kaslara <strong>derin kas içi enjeksiyonla</strong> uygulanır. Enjeksiyonların sayısı ve aralığı hekim tarafından belirlenir; köpek uygulama günlerinde genellikle bir süre klinikte gözlem altında tutulur. Enjeksiyonların klinikte yapılması şarttır.</p>"),
            ("Egzersiz kısıtlaması neden hayati?",
             "<p>Melarsomin ile ölen kurtlar parçalanarak akciğer damarlarına sürüklenir. Bu parçalar damarları tıkayabilir (tromboemboli). Köpek koşar, zıplar veya heyecanlanırsa kalp atışı ve kan akışı hızlanır, bu da ciddi ve hatta ölümcül komplikasyon riskini artırır.</p>"
             "<p>Bu nedenle tedavi süresince ve son enjeksiyondan sonraki haftalarda <strong>sıkı egzersiz kısıtlaması</strong> uygulanır:</p>"
             "<ul><li>Köpeği evde, mümkünse küçük bir alanda veya kafeste dinlendirin.</li>"
             "<li>Dışarıya yalnızca tasmayla, kısa tuvalet çıkışları için çıkarın.</li>"
             "<li>Koşma, top oyunu, merdiven ve diğer köpeklerle oynamaya izin vermeyin.</li>"
             "<li>Heyecanı azaltmak için kapı zili, misafir ve diğer uyaranları sınırlayın; gerekirse hekiminizden sakinleştirici destek isteyin.</li></ul>"),
            ("Evde izlenecek uyarı işaretleri",
             "<p>Enjeksiyon bölgesinde ağrı, şişlik ve hareket etmekte isteksizlik görülebilir; bu genellikle birkaç gün içinde geçer. Ancak şu belirtilerden biri görülürse hemen veteriner hekiminize başvurun:</p>"
             "<ul><li>Artan öksürük veya kanlı öksürük</li>"
             "<li>Nefes almada zorluk, hızlı soluma</li>"
             "<li>Ateş, belirgin halsizlik, iştahsızlık</li>"
             "<li>Soluk veya morarmış diş eti, bayılma</li></ul>"),
            ("Kimlerde kullanılmaz?",
             "<p>Ürün bilgisine göre çok ağır (sınıf 4, kaval sendromu) kalp kurdu hastalığı olan köpeklerde kullanılmaz; bu köpeklerde öncelik kurtların cerrahi olarak alınmasıdır. Böbrek, karaciğer veya kalp yetmezliği gibi ek hastalıkları olan köpeklerde tedavi zamanlaması hekim tarafından dikkatle planlanır. Ürün yalnızca köpekler için ruhsatlıdır.</p>"),
            ("Tedavi bittiğinde",
             "<p>Tedavi tamamlandıktan birkaç ay sonra kurtların temizlenip temizlenmediğini anlamak için kontrol testi yapılır. Yeniden enfeksiyonu önlemek için köpeğinizin yıl boyu düzenli kalp kurdu koruması alması gerekir. Korunma, tedaviden çok daha kolay, güvenli ve ekonomiktir.</p>"),
        ],
        faqs=[
            ("Immiticide evde uygulanabilir mi?", "Hayır. Immiticide derin kas içi enjeksiyonla klinikte uygulanır ve köpek uygulama sonrasında gözlem altında tutulur."),
            ("Kalp kurdu tedavisi sırasında köpeğim yürüyüşe çıkabilir mi?", "Yalnızca tasmayla, kısa tuvalet çıkışları yapılmalıdır. Koşma, oyun ve heyecan, ölen kurtların damarları tıkama riskini artırır."),
            ("Immiticide kedilerde kullanılır mı?", "Hayır. Melarsomin kediler için uygun değildir. Kedilerde kalp kurdu yönetimi veteriner hekim tarafından farklı şekilde planlanır."),
            ("Tedaviden sonra kalp kurdu tekrar olur mu?", "Koruma uygulanmazsa köpek yeniden enfekte olabilir. Tedaviden sonra yıl boyu düzenli kalp kurdu koruması gerekir."),
        ],
        products=["immiticide"],
    ),
]

# ---------------------------------------------------------------------------
# Ek bölümler: her yazıya, son bölümden önce eklenir.
EK = {
    "librela-nedir": ("Librela ile klasik ağrı kesiciler arasındaki farklar",
        "<p>Osteoartrit ağrısında uzun yıllardır en sık kullanılan ilaç grubu non-steroid antiinflamatuvar ilaçlardır (NSAİİ). Bu ilaçlar genellikle ağızdan, düzenli aralıklarla verilir ve etkili oldukları kanıtlanmıştır. Ancak bazı köpeklerde mide-bağırsak hassasiyeti, böbrek veya karaciğer sorunları nedeniyle uzun süreli kullanımları sınırlı olabilir.</p>"
        "<p>Librela farklı bir yoldan çalışır:</p>"
        "<ul><li><strong>Hedef:</strong> NSAİİ'ler iltihap yapan enzimleri baskılar; Librela ise doğrudan ağrı sinyalindeki NGF'yi hedefler.</li>"
        "<li><strong>Uygulama:</strong> NSAİİ'ler çoğunlukla günlük verilir; Librela klinikte yaklaşık ayda bir uygulanır.</li>"
        "<li><strong>Vücuttan atılım:</strong> NSAİİ'ler karaciğer ve böbrekler üzerinden işlenir; bir antikor olan bedinvetmab ise vücutta proteinler gibi parçalanır.</li></ul>"
        "<p>Bu farklar Librela'yı her köpek için “daha iyi” yapmaz; yalnızca hekime farklı bir seçenek sunar. Hangi ilacın, hangi sırayla veya birlikte kullanılacağına köpeğin yaşı, kan testleri, kullandığı diğer ilaçlar ve sizin evde ne kadar düzenli ilaç verebileceğiniz dikkate alınarak karar verilir. Muayeneye giderken köpeğinizin daha önce kullandığı ağrı ilaçlarını ve bunlara nasıl yanıt verdiğini not alın.</p>"),
    "solensia-nedir": ("Kedilerde ağrı tedavisi neden farklıdır?",
        "<p>Kediler, karaciğerlerinde bazı ilaçları parçalayan enzimlerin bir kısmından yoksundur. Bu nedenle köpekler veya insanlar için güvenli olan birçok ağrı kesici, kedilerde düşük miktarlarda bile zehirlenmeye yol açabilir. Parasetamol, kediler için ölümcül olabilen ilaçların en bilinen örneğidir.</p>"
        "<p>Yaşlı kedilerde sık görülen kronik böbrek hastalığı da bazı ağrı kesicilerin uzun süreli kullanımını sınırlar. Osteoartrit ise tam da bu yaş grubunda en sık görülür. Yani ağrısı en fazla olan kediler, çoğu zaman ilaç seçenekleri en kısıtlı olan kedilerdir.</p>"
        "<p>Solensia bu noktada hekimlere ek bir seçenek sunar: Kedi tipi bir antikor olduğu için kedinin vücuduna özgü tasarlanmıştır ve aylık klinik uygulamasıyla evde ilaç içirme zorunluluğunu ortadan kaldırır. Yine de her kedi için uygun olup olmadığına, kan testleri ve muayene sonrasında karar verilir.</p>"
        "<h3>Muayeneye hazırlık listesi</h3>"
        "<ul><li>Kedinizin son aylardaki davranış değişikliklerini yazın.</li>"
        "<li>Kullandığı tüm ilaç ve takviyeleri listeleyin.</li>"
        "<li>Evde atlarken veya kum kabına girerken çekilmiş videoları hazırlayın.</li></ul>"),
    "cytopoint-nedir": ("Cytopoint ile diğer kaşıntı tedavileri",
        "<p>Köpeklerde kaşıntı tedavisinde birçok seçenek vardır ve Cytopoint bunlardan yalnızca biridir. Kortikosteroidler hızlı ve güçlü etki eder, ancak uzun süreli kullanımda su tüketiminde artış, iştah artışı, kas kaybı ve hormon dengesizlikleri gibi istenmeyen etkileri olabilir. Ağızdan verilen bazı yeni nesil kaşıntı ilaçları da günlük kullanım gerektirir.</p>"
        "<p>Cytopoint'in öne çıkan özellikleri şunlardır:</p>"
        "<ul><li><strong>Hedefe yönelik etki:</strong> Yalnızca IL-31 molekülünü hedefler; bağışıklık sistemini genel olarak baskılamaz.</li>"
        "<li><strong>Günlük ilaç gerekmez:</strong> Tek uygulamanın etkisi haftalarca sürer; ilaç içmeyi reddeden köpeklerde avantajlıdır.</li>"
        "<li><strong>Yaşa bağlı kısıtlama yok:</strong> Ürün bilgisine göre farklı yaşlardaki köpeklerde kullanılabilir.</li>"
        "<li><strong>Diğer ilaçlarla birlikte kullanım:</strong> Pek çok yaygın ilaçla birlikte kullanılabilir.</li></ul>"
        "<p>Bununla birlikte, Cytopoint her köpekte aynı başarıyı göstermez. Kaşıntının büyük kısmı iltihaptan veya enfeksiyondan kaynaklanıyorsa farklı ya da ek tedaviler gerekebilir. Hekiminiz köpeğinizin yanıtına göre planı değiştirebilir; bu yüzden kaşıntı günlüğü tutmak çok değerlidir.</p>"),
    "easotic-kulak-damlasi-nedir": ("Kulak temizliği: Ne zaman, nasıl?",
        "<p>Sağlıklı bir kulak çoğu köpekte kendini temizler; gereksiz ve sık temizlik kulak kanalını tahriş edebilir. Ancak iltihaplı veya akıntılı bir kulakta, ilacın kanal duvarına ulaşabilmesi için temizlik gerekebilir. Ne sıklıkla ve hangi ürünle temizlik yapılacağını hekiminiz belirler.</p>"
        "<h3>Doğru temizlik adımları</h3>"
        "<ul><li>Temizleme solüsyonunu kulak kanalına doldurun ve kulak dibine yaklaşık yarım dakika masaj yapın.</li>"
        "<li>Köpeğin başını sallamasına izin verin; çözülen kir dışarı çıkar.</li>"
        "<li>Kulak kepçesinin görünen kısmını pamukla nazikçe silin.</li>"
        "<li><strong>Kulak çubuğunu kanalın içine sokmayın;</strong> kiri derine iter ve kulak zarına zarar verebilir.</li></ul>"
        "<p>Hekiminiz temizlik ile damla arasında belirli bir süre beklemenizi isteyebilir. Böylece temizleyicinin kalıntısı ilacın etkisini azaltmaz.</p>"
        "<h3>Kulak sorunlarını önlemek için</h3>"
        "<p>Yüzme ve banyo sonrası kulakları kurulayın, sarkık kulaklı köpeklerde kulak içini haftalık kontrol edin, uzun tüylü ırklarda kulak kanalı girişindeki tüylerin bakımı için hekiminize danışın. Kulakta koku, kızarıklık veya akıntı fark ettiğinizde erken muayene, sorunun kronikleşmesini önler.</p>"),
    "megaderm-nedir": ("Diyetin deri sağlığındaki rolü",
        "<p>Deri vücudun en büyük organıdır ve günlük alınan proteinin önemli bir kısmı deri ile tüyün yenilenmesine harcanır. Bu yüzden beslenmedeki eksiklikler çoğu zaman ilk olarak deri ve tüyde kendini gösterir: mat tüy, kepeklenme, yavaş tüy uzaması ve artan dökülme.</p>"
        "<p>Kaliteli ve dengeli bir ticari mama, sağlıklı bir hayvanın temel ihtiyaçlarını karşılar. Ancak şu durumlarda ek yağ asidi desteği gündeme gelebilir:</p>"
        "<ul><li>Atopik dermatit gibi deri bariyerinin zayıf olduğu hastalıklar</li>"
        "<li>Ev yapımı veya dengesiz beslenme</li>"
        "<li>Deri hastalığından iyileşme dönemi</li>"
        "<li>Uzun süren mevsimsel dökülme</li></ul>"
        "<h3>Omega-6 ve omega-3 dengesi</h3>"
        "<p>Omega-6 yağ asitleri deri bariyerini kurarken omega-3 yağ asitleri iltihabın dengelenmesine katkıda bulunur. İkisinin birlikte ve doğru oranda alınması önemlidir. Megaderm bu iki grubu, yağ asitlerini koruyan E vitamini ve deri yenilenmesinde rol oynayan çinko ile bir arada sunar.</p>"
        "<p>Hayvanınızın mamasını değiştirmeyi veya birden fazla takviye kullanmayı düşünüyorsanız, toplam alımın gereğinden fazla olmaması için hekiminizle birlikte planlayın.</p>"),
    "atopica-kedi-nedir": ("Tedavide uzun vadeli plan",
        "<p>Kronik alerjik dermatit, adından da anlaşılacağı gibi genellikle uzun soluklu bir sorundur. Amaç, kaşıntıyı ve deri lezyonlarını kedinin rahat yaşayabileceği bir düzeyde tutmak ve bunu mümkün olan en az ilaçla sağlamaktır.</p>"
        "<h3>Tedavi aşamaları</h3>"
        "<ul><li><strong>Başlangıç dönemi:</strong> Belirtiler kontrol altına alınana kadar hekimin belirlediği düzenle ilaç verilir.</li>"
        "<li><strong>Değerlendirme:</strong> Birkaç hafta sonra kaşıntı, deri lezyonları ve kilo değerlendirilir.</li>"
        "<li><strong>İdame:</strong> İyi yanıt veren kedilerde hekim, uygulama sıklığını kademeli olarak azaltmayı deneyebilir.</li>"
        "<li><strong>Takip:</strong> Düzenli muayene ve gerektiğinde kan testleriyle tedavi sürdürülür.</li></ul>"
        "<h3>Tetikleyicileri azaltmak</h3>"
        "<p>İlaç tedavisiyle birlikte çevresel önlemler de sonuçları iyileştirir. Evdeki tüm kedi ve köpeklere düzenli pire koruması uygulayın, kedinizin yatağını sık yıkayın, toz akarlarını azaltmak için düzenli havalandırma ve süpürme yapın. Besin alerjisi şüphesi varsa hekiminizin önereceği diyet denemesini eksiksiz uygulayın; deneme süresince ödül maması ve sofradan yiyecek vermeyin.</p>"
        "<p>Bu adımlar, kedinizin ilaca daha az ihtiyaç duymasını sağlayabilir.</p>"),
    "cyclavance-nedir": ("Cyclavance hangi ilaçlarla etkileşir?",
        "<p>Siklosporin bazı ilaçların etkisini değiştirebilir, bazı ilaçlar da siklosporinin kandaki düzeyini artırabilir veya azaltabilir. Ürün bilgisinde öne çıkanlar şunlardır:</p>"
        "<ul><li><strong>Bazı parazit ilaçları:</strong> İvermektin ve milbemisin gibi ilaçlarla birlikte kullanımda sinir sistemi yan etkileri görülebilir.</li>"
        "<li><strong>Mantar ilaçları:</strong> Ketokonazol gibi azol grubu ilaçlar siklosporinin kandaki düzeyini belirgin biçimde yükseltir.</li>"
        "<li><strong>Bazı antibiyotikler:</strong> Eritromisin siklosporin düzeyini artırabilir. Aminoglikozid grubu antibiyotikler ve trimetoprim ile birlikte kullanımı, böbrek üzerindeki riski artırabileceği için önerilmez.</li>"
        "<li><strong>Sara ilaçları:</strong> Bazıları siklosporinin kandaki düzeyini düşürebilir.</li>"
        "<li><strong>Bağışıklığı baskılayan diğer ilaçlar:</strong> Birlikte kullanım önerilmez.</li></ul>"
        "<p>Muayeneye giderken hayvanınızın kullandığı tüm ilaçların, parazit ürünlerinin ve takviyelerin listesini götürün. Parazit koruması alerjik hayvanlarda önemlidir; ürünü bırakmak yerine hangisinin uygun olduğunu hekiminize sorun.</p>"),
    "cerenia-nedir": ("Kusmanın sık nedenleri",
        "<p>Kedi ve köpeklerde kusma çok farklı nedenlerden kaynaklanabilir. Hekimin kusma önleyici bir ilaçla birlikte nedeni de araştırmasının sebebi budur. Sık görülen nedenler şunlardır:</p>"
        "<ul><li><strong>Beslenme hataları:</strong> Çöp karıştırma, ani mama değişikliği, yağlı yiyecekler</li>"
        "<li><strong>Mide-bağırsak iltihabı (gastroenterit):</strong> Enfeksiyonlar, parazitler</li>"
        "<li><strong>Yabancı cisimler:</strong> Oyuncak parçaları, çorap, ip, kemik</li>"
        "<li><strong>Pankreatit:</strong> Özellikle yağlı yiyecek sonrası köpeklerde</li>"
        "<li><strong>Organ hastalıkları:</strong> Böbrek ve karaciğer yetmezliği, hormon bozuklukları</li>"
        "<li><strong>Zehirlenmeler:</strong> Bitkiler, insan ilaçları, kimyasallar</li>"
        "<li><strong>İlaç yan etkileri:</strong> Kemoterapi, bazı antibiyotikler ve ağrı kesiciler</li></ul>"
        "<h3>Kedilerde tüy yumağı</h3>"
        "<p>Kedilerin ara sıra tüy yumağı kusması yaygındır; ancak sık tekrarlıyorsa veya kilo kaybı eşlik ediyorsa bu durum da hekim değerlendirmesi gerektirir. Kronik kusma, kedilerde bağırsak hastalıklarının ilk işareti olabilir.</p>"
        "<p>Muayeneye giderken kusmanın ne zaman başladığını, günde kaç kez olduğunu, yemekten ne kadar sonra olduğunu ve hayvanın son zamanlarda neye erişimi olduğunu not etmek tanıyı hızlandırır.</p>"),
    "virbagen-omega-nedir": ("Parvo şüphesinde ilk saatler",
        "<p>Parvovirüs enfeksiyonunda zaman çok önemlidir. Kusma ve ishalle hızla kaybedilen sıvı, özellikle küçük yavrularda saatler içinde hayati tehlikeye yol açabilir. Aşısız veya aşı programını tamamlamamış bir yavru köpekte şu belirtiler varsa beklemeyin:</p>"
        "<ul><li>Birden fazla kusma ve yemek reddetme</li>"
        "<li>Kanlı veya çok kötü kokulu ishal</li>"
        "<li>Belirgin halsizlik, soğuk kulaklar ve patiler</li></ul>"
        "<p>Klinikte hızlı bir test ile parvovirüs araştırılabilir. Tanı konduğunda yoğun bakım başlar. Tedavi süresince yavru genellikle hastanede yatırılarak izlenir.</p>"
        "<h3>Evdeki diğer hayvanları korumak</h3>"
        "<p>Parvovirüs çevrede çok dayanıklıdır ve aylarca canlı kalabilir. Hasta yavrunun bulunduğu alanlar parvovirüse etkili bir dezenfektanla temizlenmeli, mama ve su kapları ile yataklar ayrı tutulmalıdır. Evdeki diğer köpeklerin aşı durumunu hekiminizle gözden geçirin; yeni bir yavru almayı ise hekiminizin önereceği süre boyunca erteleyin.</p>"
        "<p>FeLV veya FIV pozitif kediler için de benzer şekilde, evdeki diğer kedilerin test edilmesi, kap paylaşımının ve kavgaların sınırlanması önerilir.</p>"),
    "ornipural-nedir": ("Karaciğer sağlığını korumak için günlük önlemler",
        "<p>Karaciğer, vücuda giren birçok maddeyi işleyen ve zararsız hale getiren organdır. Bazı basit önlemler karaciğerin gereksiz yere zorlanmasını önler:</p>"
        "<ul><li><strong>İnsan ilaçlarını vermeyin:</strong> Parasetamol ve bazı ağrı kesiciler kedi ve köpeklerde ciddi karaciğer hasarına yol açabilir.</li>"
        "<li><strong>Zehirli yiyecekleri uzak tutun:</strong> Ksilitol içeren sakız ve tatlılar köpeklerde karaciğer yetmezliğine neden olabilir.</li>"
        "<li><strong>Bitkilere dikkat edin:</strong> Sago palmiyesi gibi bazı süs bitkileri çok tehlikelidir.</li>"
        "<li><strong>Küflü yiyecekleri atın:</strong> Küf toksinleri karaciğere zarar verir.</li>"
        "<li><strong>İdeal kiloyu koruyun:</strong> Obezite, özellikle kedilerde yağlı karaciğer riskini artırır.</li>"
        "<li><strong>Düzenli kan testi:</strong> Yaşlı hayvanlarda ve uzun süre ilaç kullananlarda yıllık kan testleri sorunları erken yakalar.</li></ul>"
        "<h3>Beslenme desteği</h3>"
        "<p>Karaciğer hastalığı olan hayvanlarda beslenme tedavinin önemli bir parçasıdır. Hekiminiz hastalığın türüne göre özel bir diyet önerebilir. İştahsız hayvanlarda beslenmenin sürdürülmesi, karaciğerin kendini onarması için gereklidir; bu nedenle iştahsızlığı hafife almayın.</p>"),
    "propalin-surup-nedir": ("İdrar kaçıran köpekte günlük bakım",
        "<p>İdrar kaçırma köpeğin bilerek yaptığı bir davranış değildir; köpek çoğu zaman kaçırdığının farkında bile değildir. Bu yüzden azarlamak işe yaramaz, aksine köpeği strese sokar.</p>"
        "<h3>Evde yapabilecekleriniz</h3>"
        "<ul><li><strong>Yatak düzeni:</strong> Yıkanabilir, sıvı geçirmez astarlı yataklar ve emici pedler kullanın.</li>"
        "<li><strong>Deri bakımı:</strong> İdrar, arka bacakların iç kısmında ve genital bölgede deriyi tahriş edebilir. Bu bölgeyi temiz ve kuru tutun; kızarıklık veya yara fark ederseniz hekiminize gösterin.</li>"
        "<li><strong>Sık tuvalet çıkışı:</strong> Özellikle yatmadan hemen önce dışarı çıkarmak, gece kaçırmayı azaltabilir.</li>"
        "<li><strong>Kilo kontrolü:</strong> Fazla kilo karın içi basıncını artırarak kaçırmayı kolaylaştırır.</li></ul>"
        "<h3>Tedaviye yanıtı izleyin</h3>"
        "<p>Tedavinin ilk haftalarında yatağın kaç gece ıslak olduğunu not edin. Bu basit kayıt, hekiminizin tedavinin işe yarayıp yaramadığını ve ayar gerekip gerekmediğini değerlendirmesine yardımcı olur. Tedaviye rağmen kaçırma sürüyorsa, idrar yolu enfeksiyonu gibi eşlik eden bir sorun yeniden araştırılabilir. Bazı köpeklerde ilaç tedavisinin yeterli olmadığı durumlarda hekiminiz farklı tedavi seçeneklerini de değerlendirebilir.</p>"),
    "vetoryl-nedir": ("Cushing'li köpekle yaşam",
        "<p>Cushing sendromu tanısı başta korkutucu gelebilir; ancak düzenli tedavi ve takiple birçok köpek uzun yıllar rahat bir yaşam sürer. Bunun için bazı pratik alışkanlıklar işe yarar:</p>"
        "<ul><li><strong>Su tüketimini ölçün:</strong> Köpeğinizin günde ne kadar su içtiğini birkaç günde bir ölçün. Su tüketimindeki değişim, tedaviye yanıtın en kolay izlenen göstergelerinden biridir.</li>"
        "<li><strong>Kapsül saatini sabitleyin:</strong> Kapsülü her gün aynı öğünle vermek hem unutmayı önler hem de takip testlerinin doğru zamanlanmasını kolaylaştırır.</li>"
        "<li><strong>Test günü talimatlarına uyun:</strong> Kontrol testlerinde kanın kapsülden belirli bir süre sonra alınması gerekir. Hekiminiz test günü kapsülü ne zaman vermeniz gerektiğini söyler.</li>"
        "<li><strong>Kapsül stokunu takip edin:</strong> Tedavinin aksamaması için kapsüller bitmeden yenisini temin edin.</li></ul>"
        "<h3>Eşlik eden hastalıklar</h3>"
        "<p>Cushing'li köpeklerde idrar yolu ve deri enfeksiyonları, yüksek tansiyon ve diyabet daha sık görülür. Hekiminiz kontrol muayenelerinde bu sorunları da araştırır. Yeni bir belirti fark ettiğinizde sonraki kontrolü beklemeden hekiminize danışın.</p>"),
    "izofluran-nedir": ("Anesteziyle ilgili sık yanlış inanışlar",
        "<p>Anestezi, sahiplerin en çok endişelendiği konulardan biridir. Bazı yaygın inanışlar ve gerçekler:</p>"
        "<h3>“Yaşlı hayvan anesteziden uyanmaz”</h3>"
        "<p>Yaş bir hastalık değildir. Asıl önemli olan hayvanın kalp, böbrek ve karaciğer sağlığıdır. Anestezi öncesi testlerle riskler belirlenir ve protokol buna göre hazırlanır.</p>"
        "<h3>“Aç bırakmak gereksiz”</h3>"
        "<p>Anestezi altında yutma refleksi kaybolur. Midesi dolu bir hayvan kusarsa mide içeriği akciğerlere kaçabilir. Bu yüzden hekimin belirlediği açlık süresine uymak önemlidir. Ancak suyun ne zaman kesileceği ve yavrularda süre farklı olabileceğinden talimatları mutlaka hekiminizden alın.</p>"
        "<h3>“Diş taşı temizliği için anesteziye gerek yok”</h3>"
        "<p>Diş eti altındaki temizlik ve diş muayenesi, hayvan uyanıkken güvenli ve etkili şekilde yapılamaz. Anestezi ayrıca nefes borusuna tüp yerleştirilerek su ve kirin akciğerlere kaçmasını önler.</p>"
        "<h3>“Gaz anestezisi hayvanı zehirler”</h3>"
        "<p>İzofluranın çok küçük bir kısmı vücutta işlenir; büyük kısmı solunumla değişmeden atılır. Bu, karaciğer ve böbrekler üzerindeki yükü azaltan bir özelliktir. Elbette her ilaç gibi doğru ve kontrollü kullanılmalıdır.</p>"),
    "palladia-nedir": ("Kanser tedavisinde yaşam kalitesi",
        "<p>Veteriner onkolojide temel hedef, köpeğin hem daha uzun hem de daha iyi yaşamasıdır. İnsan kemoterapisinden farklı olarak hayvanlarda tedavi planları, yan etkileri mümkün olduğunca düşük tutacak şekilde hazırlanır. Yan etkiler belirginleşirse hekim tedaviye ara verebilir veya planı değiştirebilir.</p>"
        "<h3>Evde yaşam kalitesini nasıl izlersiniz?</h3>"
        "<p>Her gün kısa bir kontrol listesi doldurmak, tedavinin köpeğinizi nasıl etkilediğini görmenin en iyi yoludur:</p>"
        "<ul><li>İştahı nasıl? Mamasının ne kadarını yedi?</li>"
        "<li>Dışkı kıvamı normal mi?</li>"
        "<li>Enerjisi, oyun isteği ve yürüyüş isteği nasıl?</li>"
        "<li>Rahat uyuyor mu, ağrı belirtisi var mı?</li>"
        "<li>Tümör bölgesinde değişiklik var mı?</li></ul>"
        "<p>Bu notları kontrol muayenelerine götürün. Köpeğinizi haftalık tartmak da kilo kaybını erkenden fark etmenizi sağlar.</p>"
        "<h3>Beslenme ve destek</h3>"
        "<p>İştahsızlık dönemlerinde mamayı ısıtmak veya daha lezzetli bir ıslak mamaya geçmek işe yarayabilir. Ancak diyet değişikliğini ve takviyeleri hekiminize danışmadan yapmayın; bazı takviyeler ilaçlarla etkileşebilir.</p>"),
    "stelfonta-nedir": ("Stelfonta mı, ameliyat mı?",
        "<p>Mast hücreli tümörlerde cerrahi uzun yıllardır temel tedavidir. Ameliyatta tümörün etrafındaki sağlam dokuyla birlikte çıkarılması hedeflenir. Ancak bazı bölgelerde bu mümkün olmayabilir. Örneğin bacakların alt kısmında, tümörün etrafında çıkarılabilecek fazla deri yoktur ve yaranın kapatılması zorlaşabilir.</p>"
        "<h3>Stelfonta'nın avantajları</h3>"
        "<ul><li>Çoğu köpekte genel anestezi gerektirmez; anestezi riski yüksek yaşlı köpeklerde önemli bir avantajdır.</li>"
        "<li>Ameliyatın zor olduğu bölgelerdeki tümörlerde seçenek sunar.</li>"
        "<li>Yara genellikle temiz şekilde iyileşir ve iyileşme sonrası görünüm çoğu köpekte iyidir.</li></ul>"
        "<h3>Sınırları</h3>"
        "<ul><li>Yalnızca metastaz yapmamış tümörlerde kullanılır.</li>"
        "<li>Tümör boyutu belirli sınırların üzerindeyse uygun değildir.</li>"
        "<li>Ameliyattan farklı olarak, tümörün tamamı patoloji incelemesine gönderilemez; derecelendirme için önceden biyopsi gerekebilir.</li>"
        "<li>Bazı tümörlerde ikinci bir uygulama gerekebilir.</li></ul>"
        "<p>Karar; tümörün yerine, boyutuna, derecesine ve köpeğin genel sağlık durumuna göre veteriner hekiminizle birlikte verilir.</p>"),
    "suprelorin-nedir": ("Suprelorin öncesi sık sorulan konular",
        "<h3>Hangi yaşta uygulanabilir?</h3>"
        "<p>Suprelorin, sağlıklı ve cinsel olgunluğa ulaşmış erkek köpekler için ruhsatlıdır. Ergenlik öncesi yavru köpeklerde kullanımı ve uzun vadeli etkileri konusunda hekiminizin değerlendirmesi gerekir.</p>"
        "<h3>Muayenede neler kontrol edilir?</h3>"
        "<p>Hekim köpeğinizin genel sağlığını değerlendirir ve iki testisin de torbada olup olmadığını kontrol eder. Testislerden biri karın içinde kalmışsa (inmemiş testis) bu durum tümör riski taşıdığından genellikle cerrahi önerilir.</p>"
        "<h3>Damızlık köpekler için</h3>"
        "<p>İmplantın etkisi bittikten sonra üreme yeteneği genellikle geri döner, ancak dönüş süresi köpekten köpeğe değişir. Damızlık programı olan sahipler, planlamayı bu belirsizliği hesaba katarak hekimleriyle birlikte yapmalıdır.</p>"
        "<h3>Yenileme</h3>"
        "<p>Kısırlığın kesintisiz sürmesi isteniyorsa, yeni implantın zamanını hekiminizle önceden planlayın. Uygulama tarihini not edin; testislerde büyüme veya cinsel davranışlarda artış gibi etkinin azaldığını gösteren işaretleri fark ederseniz hekiminize bildirin.</p>"
        "<h3>Gelinciklerde</h3>"
        "<p>Suprelorin 9,4 mg erkek gelinciklerde de kullanılır. Gelincik sahipleri uygulama ve takip için egzotik hayvanlarla çalışan bir veteriner hekime başvurmalıdır.</p>"),
    "milteforan-nedir": ("Tedavi öncesi değerlendirme",
        "<p>Leishmaniasis her köpekte farklı seyreder. Bazı köpeklerde yalnızca deri bulguları varken, bazılarında böbrekler ciddi şekilde etkilenmiştir. Bu nedenle tedaviye başlamadan önce hastalığın evresi belirlenir.</p>"
        "<h3>Hangi testler yapılır?</h3>"
        "<ul><li><strong>Serolojik test:</strong> Kandaki Leishmania antikorlarının miktarı ölçülür.</li>"
        "<li><strong>Kan sayımı ve biyokimya:</strong> Kansızlık, protein düzeyleri, karaciğer ve böbrek değerleri değerlendirilir.</li>"
        "<li><strong>İdrar tahlili:</strong> İdrarda protein kaybı, böbrek tutulumunun önemli bir göstergesidir.</li>"
        "<li><strong>Gerekirse PCR veya sitoloji:</strong> Parazitin kendisi lenf düğümü veya kemik iliği örneğinde araştırılabilir.</li></ul>"
        "<p>Bu sonuçlar hem tedavi seçimini hem de hastalığın seyri hakkındaki beklentiyi belirler. Böbrekleri ciddi etkilenmiş köpeklerde böbrek hastalığına yönelik ek tedaviler de gerekir.</p>"
        "<h3>Tedaviye yanıt</h3>"
        "<p>Deri bulguları, iştah ve enerji genellikle tedavinin ilk haftalarında düzelmeye başlar. Kan ve idrar değerlerinin düzelmesi daha uzun sürebilir. Tedavi bittiğinde köpeğiniz iyi görünse bile kontrol testlerini aksatmayın; hastalığın yeniden alevlenmesi ilk olarak kan ve idrar testlerinde fark edilebilir.</p>"),
    "immiticide-nedir": ("Tedavi sürecini kolaylaştırmak için ipuçları",
        "<p>Haftalarca süren egzersiz kısıtlaması, özellikle enerjik köpekler ve sahipleri için zorlayıcıdır. Ancak bu dönem, tedavinin güvenli geçmesi için en kritik bölümdür. Bazı pratik öneriler:</p>"
        "<ul><li><strong>Zihinsel uğraş sağlayın:</strong> Koklama oyunları, yavaş yeme kapları ve içine mama konan oyuncaklar köpeğin enerjisini fiziksel efor olmadan harcar.</li>"
        "<li><strong>Kısa ve sakin eğitim seansları:</strong> Oturma, bekleme gibi sakin komutlarla günde birkaç dakikalık eğitim zihinsel olarak yorar.</li>"
        "<li><strong>Ortamı düzenleyin:</strong> Kafes veya küçük bir oda, köpeğin koşmasını ve zıplamasını engeller. Kafes eğitimine tedaviden önce başlamak işi kolaylaştırır.</li>"
        "<li><strong>Ev halkını bilgilendirin:</strong> Çocuklar ve misafirlerin köpekle top oynamaması, onu heyecanlandırmaması gerektiğini anlatın.</li>"
        "<li><strong>Kilo takibi:</strong> Hareket azaldığı için mama miktarını hekiminizle konuşarak ayarlayın.</li></ul>"
        "<h3>Neden bu kadar uzun?</h3>"
        "<p>Ölen kurtların vücut tarafından tamamen ortadan kaldırılması haftalar sürer. Bu süre boyunca damar tıkanıklığı riski devam eder. Köpeğiniz kendini iyi hissetse bile, hekiminiz izin verene kadar kısıtlamayı sürdürün.</p>"),
}

for _x in ILAC_POSTS:
    _x["sections"].insert(len(_x["sections"]) - 1, EK[_x["slug"]])

# Ek paragraflar: ikinci bölümün sonuna eklenir.
EK2 = {
    "solensia-nedir": "<p>Bu değişiklikler genellikle aylar içinde yavaş yavaş ortaya çıktığı için sahipler çoğu zaman “kedim yaşlandı, sakinleşti” diye düşünür. Oysa birçok kedi, ağrısı kontrol altına alındığında yeniden pencere kenarına çıkmaya, oyun oynamaya ve tüy bakımına başlar. Yaşlı kedinizin davranışlarında bir değişiklik fark ettiğinizde bunu yaşa bağlamadan önce veteriner hekiminizle konuşun.</p>",
    "cytopoint-nedir": "<p>Kaşıntı yalnızca rahatsız edici değildir; köpeğin uykusunu, iştahını ve davranışını da etkiler. Sürekli kaşınan köpeklerde deride açılan yaralar bakteri ve maya enfeksiyonlarına kapı açar, bu da kaşıntıyı daha da artırır. Kısır döngüyü kırmak, deri iyileşmesinin ilk adımıdır.</p>",
    "easotic-kulak-damlasi-nedir": "<p>Tedavi edilmeyen veya yarım bırakılan dış kulak iltihabı zamanla kronikleşebilir. Kronik iltihapta kulak kanalının duvarı kalınlaşır, kanal daralır ve ilaçlar artık kanalın derinine ulaşamaz. İleri vakalarda kulak kanalının cerrahi olarak alınması gerekebilir. Bu yüzden ilk iltihapta doğru tanı ve eksiksiz tedavi büyük önem taşır.</p>",
    "megaderm-nedir": "<p>Bu bileşenlerin her biri tek başına da bulunabilir; ancak Megaderm'in avantajı, deri için önemli olan maddeleri dengeli bir oranda ve ölçülü, tek dozluk poşetlerde bir araya getirmesidir. Böylece her gün doğru miktarı vermek kolaylaşır.</p>",
    "cerenia-nedir": "<p>Maropitantın NK1 reseptörleri vücudun başka bölgelerinde de bulunduğundan, veteriner hekimler ilacı bazı durumlarda ağrı yönetimine destek amacıyla da değerlendirebilir. Hangi amaçla ve nasıl kullanılacağına hastanın durumuna göre hekim karar verir.</p>",
    "virbagen-omega-nedir": "<p>Parvovirüs bulaşmış köpeklerin dışkısıyla çevreye yayılır. Ayakkabılarla, kaplarla ve ellerle başka yerlere taşınabilir. Bu nedenle virüs, aşısız bir yavrunun hiç dışarı çıkmadığı evlere bile ulaşabilir. Belirtiler genellikle virüsle karşılaştıktan birkaç gün sonra başlar ve hızla ağırlaşabilir.</p>",
    "ornipural-nedir": "<p>Bu bileşenler birlikte, karaciğerin enerji ve detoks işlevlerine destek olacak şekilde formüle edilmiştir. Ornipural'ın çok türde kullanılabilmesi, bu bileşenlerin farklı hayvanların metabolizmasında benzer görevler üstlenmesinden kaynaklanır. Ancak uygulama yolu ve miktarı türe göre değişir; büyük hayvanlarla küçük hayvanlar arasında doğrudan karşılaştırma yapılmamalıdır.</p>",
    "propalin-surup-nedir": "<p>Kısırlaştırma sonrası idrar kaçırmanın nedeni tam olarak bilinmemekle birlikte, östrojen hormonunun azalmasının sfinkter kasının gücünü etkilediği düşünülmektedir. Bu durum kısırlaştırmanın faydalarını ortadan kaldırmaz; yalnızca sahiplerin bu olasılığı bilmesi ve belirtiler başladığında hekime başvurması önemlidir.</p>",
    "izofluran-nedir": "<p>Gaz anestezisi, uzun süren ameliyatlarda özellikle avantajlıdır. Damar yoluyla verilen ilaçların aksine, izofluran verildiği sürece etki eder ve kesildiğinde etkisi hızla azalır. Bu da anestezistin hayvanın durumuna göre anında ayar yapmasını sağlar.</p>",
    "stelfonta-nedir": "<p>Mast hücreli tümörler köpeklerde en sık görülen deri tümörlerindendir. Görünüşleri çok değişken olduğundan, köpeğinizin derisinde yeni çıkan veya boyutu değişen her şişliği hekiminize göstermeniz önerilir. Basit bir iğne aspirasyonu çoğu zaman tanı için yeterlidir.</p>",
    "suprelorin-nedir": "<p>Bu mekanizma, insanlarda da bazı hormona bağımlı hastalıkların tedavisinde kullanılan bir yaklaşımdır. Köpeklerde ise amaç, ameliyat yapmadan ve kalıcı bir değişiklik oluşturmadan üreme yeteneğini belirli bir süre için durdurmaktır.</p>",
    "milteforan-nedir": "<p>Kıbrıs gibi hastalığın yaygın olduğu bölgelerde yaşayan köpeklerin düzenli aralıklarla test edilmesi, hastalığın erken evrede yakalanmasını sağlar. Erken tanı konan köpeklerde tedaviye yanıt genellikle daha iyidir ve böbrek hasarı gelişmeden önlem alınabilir.</p>",
}
for _x in ILAC_POSTS:
    if _x["slug"] in EK2:
        _h, _b = _x["sections"][1]
        _x["sections"][1] = (_h, _b + EK2[_x["slug"]])

# Ek paragraflar (2): üçüncü bölümün sonuna eklenir.
EK3 = {
    "ornipural-nedir": "<p>Ornipural genellikle tek başına değil, sıvı tedavisi, beslenme desteği ve altta yatan nedene yönelik ilaçlarla birlikte bir tedavi planının parçası olarak kullanılır. Hekiminiz, hayvanınızın kan testlerindeki değişime ve genel durumuna göre desteğin ne kadar süreceğine karar verir. Tedavi sırasında iştahın geri gelmesi, kusmanın azalması ve enerjinin artması, takipte dikkat edilen olumlu işaretlerdir.</p>",
    "milteforan-nedir": "<p>Bazı köpeklerde tedaviden sonraki aylarda veya yıllarda hastalık yeniden alevlenebilir. Bu durumda hekiminiz yeni bir değerlendirme yaparak tedavinin tekrarlanıp tekrarlanmayacağına karar verir. Tedavinin tekrarı gerekip gerekmediğini belirlemek için düzenli kontroller bu yüzden önemlidir.</p>",
    "vetoryl-nedir": "<p>Ameliyat, ilaç tedavisine bir alternatif olabilir mi? Böbreküstü bezindeki tümörlerin bir kısmında cerrahi bir seçenektir; ancak bu ameliyat uzmanlık gerektirir ve riskleri vardır. Hipofiz kaynaklı vakalarda ise köpeklerde en yaygın yaklaşım ilaç tedavisidir.</p>",
    "atopica-kedi-nedir": "<p>Siklosporinin bağışıklık sistemi üzerindeki etkisi seçicidir; yani bağışıklık yanıtını tamamen kapatmaz, alerjik reaksiyonda aşırı çalışan kısmı hedefler. Yine de bu etki nedeniyle tedavi süresince enfeksiyonlara karşı dikkatli olunması gerekir.</p>",
}
for _x in ILAC_POSTS:
    if _x["slug"] in EK3:
        _h, _b = _x["sections"][2]
        _x["sections"][2] = (_h, _b + EK3[_x["slug"]])

# Kaynaklar: resmi ürün bilgisi (EMA EPAR, AB Veteriner İlaç Veri Tabanı, FDA, UK VMD, üretici).
_EMA = "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/"
_EUDB = "https://medicines.health.europa.eu/veterinary/en/"
KAYNAK = {
    "librela-nedir": [("EMA – Librela, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "librela")],
    "solensia-nedir": [("EMA – Solensia, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "solensia")],
    "cytopoint-nedir": [("EMA – Cytopoint, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "cytopoint")],
    "easotic-kulak-damlasi-nedir": [("EMA – Easotic, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "easotic")],
    "megaderm-nedir": [("Virbac – Megaderm omega 3 ve 6 takviyesi ürün sayfası", "https://au.virbac.com/products/cat-dog-skin/megaderm-omega-3-6-supplements")],
    "atopica-kedi-nedir": [
        ("Elanco – Atopica for Cats ürün bilgisi", "https://my.elanco.com/us/atopica-cat"),
        ("ABD Federal Düzenlemeler (21 CFR 520.522) – Siklosporin oral solüsyon", "https://www.law.cornell.edu/cfr/text/21/520.522"),
        ("VMD – Cyclavance 100 mg/ml ürün bilgisi (2024)", "https://www.vmd.defra.gov.uk/ProductInformationDatabase/files/SPC_Documents/SPC_2529786.PDF"),
    ],
    "cyclavance-nedir": [("VMD – Cyclavance 100 mg/ml ürün bilgisi (2024)", "https://www.vmd.defra.gov.uk/ProductInformationDatabase/files/SPC_Documents/SPC_2529786.PDF")],
    "cerenia-nedir": [("EMA – Cerenia, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "cerenia")],
    "virbagen-omega-nedir": [("EMA – Virbagen Omega, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "virbagen-omega")],
    "ornipural-nedir": [("AB Veteriner İlaç Veri Tabanı – Ornipural (Vetoquinol)", _EUDB + "600000035530")],
    "propalin-surup-nedir": [("UK Veteriner İlaçları Direktörlüğü (VMD) – Propalin şurup ürün bilgisi", "https://www.vmd.defra.gov.uk/ProductInformationDatabase/product/A012378")],
    "vetoryl-nedir": [
        ("FDA – Vetoryl (trilostan) onay özeti, NADA 141-291", "https://animaldrugsatfda.fda.gov/adafda/app/search/public/document/downloadFoi/855"),
        ("ABD Federal Düzenlemeler (21 CFR 520.2598) – Trilostan", "https://www.law.cornell.edu/cfr/text/21/520.2598"),
    ],
    "izofluran-nedir": [("AB Veteriner İlaç Veri Tabanı – Isoflutek 1000 mg/g inhalasyon buharı", _EUDB + "600000017238")],
    "palladia-nedir": [("EMA – Palladia, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "palladia")],
    "stelfonta-nedir": [("EMA – Stelfonta, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "stelfonta")],
    "suprelorin-nedir": [("EMA – Suprelorin, Avrupa Kamu Değerlendirme Raporu (EPAR)", _EMA + "suprelorin")],
    "milteforan-nedir": [("AB Veteriner İlaç Veri Tabanı – Milteforan 20 mg/ml oral solüsyon", _EUDB + "600000993036")],
    "immiticide-nedir": [
        ("Boehringer Ingelheim – Immiticide prospektüsü (2019)", "https://docs.boehringer-ingelheim.com/PI/Theras/2019_Immiticide_UPDATED_PI.pdf"),
        ("ABD Federal Düzenlemeler (21 CFR 522.1362) – Melarsomin", "https://www.law.cornell.edu/cfr/text/21/522.1362"),
    ],
}
for _x in ILAC_POSTS:
    _x["sources"] = KAYNAK[_x["slug"]]
    _x["updated"] = max("2026-12-11", _x["date"])
    if _x["slug"] in ("atopica-kedi-nedir", "cytopoint-nedir"):  # Cyclavance bilgisi eklendi
        _x["updated"] = "2026-12-16"
