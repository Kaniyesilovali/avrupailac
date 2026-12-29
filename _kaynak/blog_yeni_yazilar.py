# -*- coding: utf-8 -*-
"""Faz 4: 9 yeni yazı (3 hastalık rehberi, 4 karşılaştırma, 2 paylaşılabilir).
Biçim blog_yazilari.py ile aynı. Doz bilgisi yazılmaz; ruhsat iddiası yapılmaz
("Türkiye'de bulmakta zorlanılan" ifadesi kullanılır). Tüm sayılar kaynaklıdır.
"""

HUB = "../turkiyede-bulunmayan-veteriner-ilaclari.html"


def _nereden(name, slug, extra=""):
    return (f"<p>{name}, Türkiye'de bulmakta zorlanılan veteriner ilaçlarından biridir. Avrupa İlaç'ta {name} için stok ve fiyatı "
            f"WhatsApp'tan sorabilir, Kıbrıs'a gelmeden ayırtabilir ve Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alabilirsiniz.{extra}</p>"
            f"<p>Ayrıntılar için <a href=\"../urun/{slug}.html\">{name} ürün sayfasına</a> ve "
            f"<a href=\"{HUB}\">Türkiye'de bulunmayan veteriner ilaçları</a> sayfasına bakabilirsiniz.</p>")


YENI_POSTS = [
    # ------------------------------------------------------------------ Mast hücreli tümör (hub)
    dict(
        slug="kopeklerde-mast-hucreli-tumor",
        title="Köpeklerde Mast Hücreli Tümör: Belirtiler, Derece ve Tedavi Seçenekleri",
        seo_title="Köpeklerde Mast Hücreli Tümör",
        desc="Köpeklerde mast hücreli tümör nedir, nasıl fark edilir, derecesi neden önemlidir? Cerrahi, Palladia ve Stelfonta dahil tedavi seçenekleri ve kaynaklı veriler.",
        date="2026-12-11", updated="2026-12-11", cat="Onkoloji",
        summary="Mast hücreli tümör, köpeklerde en sık görülen deri kanserlerinden biridir ve deri tümörlerinin %7–21'ini oluşturur. Görünüşü zararsız bir şişliğe benzeyebilir; bu yüzden yeni çıkan her kitleye iğne biyopsisi yapılması önerilir. Tedaviyi en çok tümörün derecesi belirler: düşük dereceli tümörler çoğu zaman cerrahiyle iyileşir, yüksek dereceli olanlarda ek tedavi gerekir.",
        sections=[
            ("Köpeklerde mast hücreli tümör nedir?",
             "<p>Mast hücreli tümör (mastositom), bağışıklık sisteminin bir parçası olan mast hücrelerinden gelişen bir kanser türüdür. Mast hücreleri histamin ve benzeri maddeler taşır. Tümör hücreleri bu maddeleri salgıladığında kitlede kızarıklık ve şişlik, midede ise ülser görülebilir.</p>"
             "<p>Tümörler çoğunlukla deride veya deri altında tek bir kitle olarak ortaya çıkar. Vücudun her bölgesinde görülebilir. Davranışları çok değişkendir: bir kısmı cerrahiyle tamamen iyileşir, bir kısmı ise hızla yayılır.</p>"),
            ("Mast hücreli tümör ne kadar yaygın?",
             "<p>Mast hücreli tümörler köpeklerdeki tüm deri tümörlerinin %7 ile %21'ini oluşturur. Bu oran, onları köpeklerde en sık görülen deri kanserlerinden biri yapar. Boxer, Labrador, Golden Retriever ve Pug gibi bazı ırklarda daha sık görülür; ancak her ırktan köpekte ortaya çıkabilir.</p>"),
            ("Mast hücreli tümör belirtileri nelerdir?",
             "<ul><li>Deride veya deri altında yeni çıkan, yumuşak ya da sert bir şişlik</li>"
             "<li>Günler içinde büyüyüp küçülen, kızarıp şişen kitle</li>"
             "<li>Dokunulduğunda veya kaşındığında kızaran kitle</li>"
             "<li>İleri vakalarda kusma, iştahsızlık, siyah dışkı (mide ülseri belirtisi)</li></ul>"
             "<p>Mast hücreli tümör bir yağ bezesine (lipom) veya böcek ısırığına çok benzeyebilir. Gözle ayırt edilemez. Yeni çıkan her kitleyi veteriner hekiminize gösterin.</p>"),
            ("Mast hücreli tümör nasıl teşhis edilir?",
             "<p>İlk adım, ince iğne aspirasyonudur (iğneyle hücre örneği alınması). Bu işlem çoğu zaman muayene sırasında, anestezi gerekmeden yapılır ve tümörün mast hücreli olup olmadığını gösterir. Tümörün derecesi ise ancak cerrahiyle çıkarılan doku veya biyopsi örneği patolojide incelendiğinde belirlenir.</p>"
             "<p>Hekim gerekirse lenf düğümlerini, karın ultrasonunu ve kan testlerini de değerlendirerek tümörün yayılıp yayılmadığına (evre) bakar.</p>"),
            ("Tümörün derecesi neden önemli?",
             "<p>Derece, mast hücreli tümörde köpeğin uzun vadeli durumunu belirleyen en önemli bilgidir. Bugün yaygın kullanılan Kiupel sistemi tümörleri düşük ve yüksek dereceli olarak ikiye ayırır. Bu sistemi öneren çalışmada ortanca yaşam süresi yüksek dereceli tümörlerde 4 aydan kısa, düşük dereceli tümörlerde 2 yıldan uzundu.</p>"
             "<table><thead><tr><th>Sistem</th><th>Sınıflar</th><th>Bulgu</th></tr></thead><tbody>"
             "<tr><td>Kiupel (2 kademeli, 2011)</td><td>Düşük / yüksek derece</td><td>Ortanca yaşam: yüksek derecede &lt;4 ay, düşük derecede &gt;2 yıl</td></tr>"
             "<tr><td>Patnaik (3 kademeli, 1984)</td><td>Derece I / II / III</td><td>1.500 günden uzun yaşayan köpekler: derece I'de %93, II'de %47, III'te %6</td></tr>"
             "</tbody></table>"
             "<p>Patolog raporlarında çoğu zaman iki sistem birlikte yazılır. Raporunuzu hekiminizle birlikte okuyun.</p>"),
            ("Mast hücreli tümör nasıl tedavi edilir?",
             "<p>Yayılmamış ve çıkarılabilir tümörlerde ilk seçenek, sağlıklı doku sınırıyla yapılan cerrahidir. Cerrahi mümkün değilse veya tümör yüksek derecedeyse hekim aşağıdaki seçenekleri tek başına ya da birlikte değerlendirir:</p>"
             "<table><thead><tr><th>Seçenek</th><th>Nasıl uygulanır</th><th>Ne zaman düşünülür</th></tr></thead><tbody>"
             "<tr><td>Cerrahi</td><td>Tümörün sağlıklı doku sınırıyla çıkarılması</td><td>Çıkarılabilir tümörlerde ilk seçenek</td></tr>"
             "<tr><td>Radyoterapi</td><td>Tümör bölgesine ışın</td><td>Temiz sınır elde edilemediğinde</td></tr>"
             "<tr><td><a href=\"../urun/stelfonta.html\">Stelfonta</a> (tigilanol tiglat)</td><td>Klinikte tümör içine tek enjeksiyon</td><td>Çıkarılamayan, yayılmamış tümörler</td></tr>"
             "<tr><td><a href=\"../urun/palladia.html\">Palladia</a> (toseranib)</td><td>Evde ağızdan tablet</td><td>Tekrarlayan, derece II–III, çıkarılamayan tümörler</td></tr>"
             "<tr><td>Kemoterapi</td><td>Klinikte damar yolu ve ağızdan ilaçlar</td><td>Yüksek dereceli veya yayılmış tümörler</td></tr>"
             "</tbody></table>"
             "<p>İki ilacın farkları için <a href=\"palladia-mi-stelfonta-mi.html\">Palladia mı Stelfonta mı?</a> yazımıza bakabilirsiniz.</p>"),
            ("Palladia ve Stelfonta ne kadar etkili?",
             "<p>Her iki ilacın etkinliği, plasebo veya tedavisiz kontrol grubuyla karşılaştırılan çalışmalarla gösterilmiştir. Stelfonta çalışmasında tek enjeksiyondan sonra tümörlerin %75'i 28 gün içinde tamamen kayboldu. Palladia çalışmasında ise ilacı alan köpeklerin %37'sinde tümörler küçüldü veya kayboldu; bu oran plasebo grubunda %8'di.</p>"
             "<p>Bu iki çalışma farklı köpek gruplarında yapıldığı için oranlar birebir karşılaştırılamaz. Ayrıntılar <a href=\"palladia-mi-stelfonta-mi.html\">karşılaştırma yazımızda</a>.</p>"),
            ("Palladia ve Stelfonta nereden bulunur?",
             "<p>Palladia ve Stelfonta, Türkiye'de bulmakta zorlanılan veteriner ilaçları arasındadır. Avrupa İlaç'ta her ikisi için stok ve fiyatı WhatsApp'tan sorabilir, Kıbrıs'a gelmeden ayırtabilir ve Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alabilirsiniz. Palladia'da birden fazla kutu ihtiyacınızı tek seferde ayırabiliriz.</p>"
             f"<p>Ürün sayfaları: <a href=\"../urun/palladia.html\">Palladia</a> · <a href=\"../urun/stelfonta.html\">Stelfonta</a>. Diğer ilaçlar için <a href=\"{HUB}\">Türkiye'de bulunmayan veteriner ilaçları</a> sayfasına bakabilirsiniz.</p>"),
            ("Köpeğim uyutulmak zorunda mı?",
             "<p>Hayır, mast hücreli tümör tanısı tek başına uyutma gerekçesi değildir. Düşük dereceli tümörlerin büyük kısmı cerrahiyle iyileşir. Yüksek dereceli tümörlerde bile tedavi, köpeğin iyi bir yaşam kalitesiyle zaman kazanmasını sağlayabilir. Kararı tümörün derecesine ve evresine göre hekiminizle birlikte verin.</p>"),
        ],
        faqs=[
            ("Mast hücreli tümör iyi huylu mu, kötü huylu mu?", "Mast hücreli tümörler kanser olarak kabul edilir; ancak davranışları çok değişkendir. Düşük dereceli tümörler çoğu zaman cerrahiyle tamamen iyileşir, yüksek dereceli tümörler ise yayılma eğilimi gösterir."),
            ("Mast hücreli tümörü yağ bezesinden nasıl ayırt ederim?", "Gözle veya elle ayırt edilemez. Veteriner hekimin muayenede yapacağı ince iğne aspirasyonu, kitlenin ne olduğunu çoğu zaman aynı gün gösterir."),
            ("Mast hücreli tümör ameliyattan sonra tekrarlar mı?", "Tümör sağlıklı doku sınırıyla tamamen çıkarıldıysa ve düşük dereceliyse tekrarlama riski düşüktür. Patoloji raporundaki cerrahi sınır bilgisi, ek tedavi gerekip gerekmediğini gösterir."),
            ("Tümöre dokunmak zararlı mı?", "Tümörü sıkmak veya ovalamak, mast hücrelerinden histamin salınmasına ve kitlenin kızarıp şişmesine yol açabilir. Kitleyi kurcalamayın; hekiminize gösterin."),
        ],
        sources=[
            ("Kiupel M. ve ark. Proposal of a 2-Tier Histologic Grading System for Canine Cutaneous Mast Cell Tumors (Veterinary Pathology, 2011)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8369849/"),
            ("London CA ve ark. Multi-center, placebo-controlled, double-blind, randomized study of oral toceranib phosphate for recurrent mast cell tumor (Clinical Cancer Research, 2009)", "https://pubmed.ncbi.nlm.nih.gov/19470739/"),
            ("De Ridder TR ve ark. Randomized controlled clinical study of intratumoral tigilanol tiglate for canine mast cell tumors (Journal of Veterinary Internal Medicine, 2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7848366/"),
            ("EMA – Palladia, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/palladia"),
            ("EMA – Stelfonta, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/stelfonta"),
        ],
        products=["palladia", "stelfonta"],
    ),

    # ------------------------------------------------------------------ Palladia mı Stelfonta mı (4b)
    dict(
        slug="palladia-mi-stelfonta-mi",
        title="Palladia mı Stelfonta mı? Mast Hücreli Tümörde İki Seçeneğin Karşılaştırması",
        seo_title="Palladia mı Stelfonta mı?",
        desc="Palladia (toseranib) ile Stelfonta (tigilanol tiglat) arasındaki farklar: nasıl uygulanır, hangi tümörde kullanılır, ne kadar etkili, yan etkileri neler?",
        date="2026-12-11", updated="2026-12-11", cat="Onkoloji",
        summary="Palladia ve Stelfonta, köpeklerde mast hücreli tümörde kullanılan ama birbirinin yerine geçmeyen iki ilaçtır. Stelfonta, çıkarılamayan ve yayılmamış tek bir tümöre klinikte yapılan bir enjeksiyondur. Palladia ise tekrarlayan, derece II–III tümörlerde evde uzun süre verilen bir tablettir ve tüm vücuda etki eder. Hangisinin uygun olduğunu tümörün yeri, derecesi ve yayılımı belirler.",
        sections=[
            ("Palladia ile Stelfonta arasındaki fark nedir?",
             "<p>Temel fark etki alanıdır. Stelfonta tek bir tümörü yerinde yok eder; Palladia ise tüm vücutta tümör büyümesini baskılar. Bu yüzden Stelfonta yayılmamış tek tümörlerde, Palladia ise tekrarlayan veya yayılma riski yüksek tümörlerde düşünülür.</p>"
             "<table><thead><tr><th></th><th>Stelfonta</th><th>Palladia</th></tr></thead><tbody>"
             "<tr><td>Etken madde</td><td>Tigilanol tiglat</td><td>Toseranib fosfat</td></tr>"
             "<tr><td>Nasıl verilir</td><td>Klinikte tümör içine enjeksiyon</td><td>Evde ağızdan tablet</td></tr>"
             "<tr><td>Kaç kez</td><td>Tek uygulama; gerekirse 4 hafta sonra bir kez daha</td><td>Uzun süreli, düzenli</td></tr>"
             "<tr><td>Etki alanı</td><td>Yalnızca enjekte edilen tümör</td><td>Tüm vücut</td></tr>"
             "<tr><td>Avrupa onayındaki kullanım</td><td>Çıkarılamayan, yayılmamış tümörler</td><td>Çıkarılamayan, tekrarlayan, derece II–III deri tümörleri</td></tr>"
             "<tr><td>Saklama</td><td>Buzdolabında (2–8 °C)</td><td>Oda sıcaklığında</td></tr>"
             "</tbody></table>"),
            ("Stelfonta nasıl etki eder?",
             "<p>Stelfonta tümörün içine enjekte edilir. Tümördeki damarları tıkar ve tümör hücrelerini doğrudan yok eder. Tümör birkaç gün içinde kararır, ölür ve dökülür; yerinde açık bir yara kalır. Bu yara beklenen bir sonuçtur ve çoğu köpekte birkaç hafta içinde kendiliğinden kapanır.</p>"
             "<p>Uygulamadan önce hekim, mast hücrelerinden salınacak maddelerin etkisini azaltmak için destekleyici ilaçlar verir. Ayrıntılar için <a href=\"stelfonta-nedir.html\">Stelfonta nedir?</a></p>"),
            ("Palladia nasıl etki eder?",
             "<p>Palladia bir tirozin kinaz inhibitörüdür. Tümör hücrelerinin büyümesini ve tümörü besleyen damarların oluşmasını sağlayan sinyalleri (KIT, VEGFR, PDGFR) engeller. Ağızdan verildiği için tüm vücuda ulaşır ve kan yoluyla yayılan tümör hücrelerine de etki eder.</p>"
             "<p>Tedavi süresince kan değerleri ve sindirim sistemi düzenli olarak izlenir. Ayrıntılar için <a href=\"palladia-nedir.html\">Palladia nedir?</a></p>"),
            ("Hangisi daha etkili?",
             "<p>İki ilaç hiçbir çalışmada doğrudan karşılaştırılmadı. Her biri farklı köpek gruplarında, kendi kontrol grubuna göre test edildi; bu yüzden oranları yan yana koyup “hangisi daha iyi” demek doğru olmaz.</p>"
             "<table><thead><tr><th>Çalışma</th><th>Köpek grubu</th><th>Sonuç</th></tr></thead><tbody>"
             "<tr><td>Stelfonta (De Ridder ve ark., 2021)</td><td>Tek, yayılmamış tümörü olan köpekler</td><td>Tek uygulamadan sonra 28. günde tümörün tamamen kaybolması: %75 (kontrol: %5). Bu köpeklerin %93'ünde 84. günde tekrarlama yok.</td></tr>"
             "<tr><td>Palladia (London ve ark., 2009)</td><td>Ameliyattan sonra tümörü tekrarlayan köpekler</td><td>Tümörün küçülmesi veya kaybolması: %37,2 (plasebo: %7,9). Palladia alan tüm köpeklerde: %42,8.</td></tr>"
             "</tbody></table>"
             "<p>Stelfonta grubundaki köpekler daha erken evredeydi ve tümörleri tekti. Palladia ise daha zor, tekrarlamış tümörlerde test edildi. Bu fark, oranların neden farklı olduğunu kısmen açıklar.</p>"),
            ("Hangi durumda hangisi düşünülür?",
             "<ol><li><strong>Tek tümör, yayılmamış, cerrahiyle çıkarılabiliyor:</strong> İlk seçenek genellikle cerrahidir.</li>"
             "<li><strong>Tek tümör, yayılmamış, ama yeri veya köpeğin durumu nedeniyle ameliyat edilemiyor:</strong> Stelfonta güçlü bir seçenektir.</li>"
             "<li><strong>Ameliyattan sonra tekrarlayan, derece II–III tümör:</strong> Palladia düşünülür.</li>"
             "<li><strong>Yayılmış veya birden fazla tümör:</strong> Palladia, kemoterapi veya bunların birlikte kullanımı değerlendirilir.</li></ol>"
             "<p>Bu liste genel bir çerçevedir. Kesin kararı patoloji raporu ve evreleme sonuçlarıyla veteriner hekiminiz verir.</p>"),
            ("Yan etkileri nelerdir?",
             "<p><strong>Stelfonta:</strong> En sık görülen etki, tümörün döküldüğü yerde oluşan yaradır. Uygulama bölgesinde ağrı ve şişlik de görülebilir. Avrupa ürün bilgisinde bu etkilerin büyük kısmının geçici olduğu belirtilir.</p>"
             "<p><strong>Palladia:</strong> En sık görülen etkiler ishal, kusma, iştahsızlık ve halsizliktir. Kan değerlerinde değişiklik ve mide-bağırsak kanaması daha seyrek görülür. London ve ark. çalışmasında yan etkiler çoğunlukla doz ayarı veya destek tedaviyle yönetilebildi.</p>"
             "<p>Palladia tabletleri bölünmemeli ve ezilmemelidir. Gebe veya emziren kişilerin tabletlere ve köpeğin dışkısına dokunmaması önerilir.</p>"),
            ("Palladia ve Stelfonta nereden bulunur?",
             "<p>Her iki ilaç da Türkiye'de bulmakta zorlanılan veteriner ilaçları arasındadır. Avrupa İlaç'ta Palladia (10, 15 ve 50 mg) ve Stelfonta için stok ve fiyatı WhatsApp'tan sorabilir, Kıbrıs'a gelmeden ayırtabilir ve Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alabilirsiniz. Stelfonta buzdolabında saklandığı için teslim alırken soğutucu çanta getirmenizi öneririz.</p>"
             f"<p>Ürün sayfaları: <a href=\"../urun/palladia.html\">Palladia</a> · <a href=\"../urun/stelfonta.html\">Stelfonta</a> · <a href=\"{HUB}\">Türkiye'de bulunmayan veteriner ilaçları</a>.</p>"),
        ],
        faqs=[
            ("Palladia ve Stelfonta birlikte kullanılabilir mi?", "Bu karar tümörün durumuna göre veteriner hekiminizindir. İki ilaç farklı amaçlarla kullanıldığı için bazı vakalarda sırayla değerlendirilebilir."),
            ("Stelfonta'dan sonra kalan yara normal mi?", "Evet. Stelfonta tümörü yerinde yok eder; tümör dökülünce açık bir yara kalır. Bu beklenen bir sonuçtur ve çoğu köpekte birkaç hafta içinde iyileşir. Yarada akıntı, kötü koku veya köpekte halsizlik görürseniz hekiminize başvurun."),
            ("Palladia ne kadar süre kullanılır?", "Palladia genellikle uzun süreli kullanılır ve tümör yanıt verdiği ve yan etkiler kontrol altında olduğu sürece sürdürülür. Süreyi ve dozu veteriner hekiminiz belirler."),
            ("Stelfonta her tümöre uygulanabilir mi?", "Hayır. Avrupa onayı, çıkarılamayan ve yayılmamış tümörlerle sınırlıdır; tümörün boyutu ve yeri de uygunluğu etkiler. Uygunluğu hekiminiz değerlendirir."),
        ],
        sources=[
            ("De Ridder TR ve ark. Randomized controlled clinical study of intratumoral tigilanol tiglate for canine mast cell tumors (Journal of Veterinary Internal Medicine, 2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7848366/"),
            ("London CA ve ark. Multi-center, placebo-controlled, double-blind, randomized study of oral toceranib phosphate (Clinical Cancer Research, 2009)", "https://pubmed.ncbi.nlm.nih.gov/19470739/"),
            ("EMA – Stelfonta, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/stelfonta"),
            ("EMA – Palladia, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/palladia"),
        ],
        products=["palladia", "stelfonta"],
        compared=[("Stelfonta", "tigilanol tiglat", "stelfonta"), ("Palladia", "toseranib fosfat", "palladia")],
    ),

    # ------------------------------------------------------------------ Cushing
    dict(
        slug="kopeklerde-cushing-sendromu",
        title="Köpeklerde Cushing Sendromu: Belirtiler, Tanı ve Tedavi",
        seo_title="Köpeklerde Cushing Sendromu",
        desc="Köpeklerde Cushing sendromu (hiperadrenokortisizm) nedir? Çok su içme, karın şişliği gibi belirtiler, tanı testleri ve trilostan (Vetoryl) ile tedavi.",
        date="2026-12-11", updated="2026-12-11", cat="Endokrin ve Üreme",
        summary="Cushing sendromu, vücutta uzun süre fazla kortizol üretilmesiyle ortaya çıkan, genellikle orta yaşlı ve yaşlı köpeklerde görülen bir hormon hastalığıdır. Çok su içme, çok idrara çıkma, aşırı iştah, karın şişliği ve tüy dökülmesi en tipik belirtilerdir. İngiltere'deki geniş bir çalışmada köpeklerin %91'i trilostan ile tedavi edildi; tedavi ömür boyu sürer ve düzenli kan testiyle izlenir.",
        sections=[
            ("Köpeklerde Cushing sendromu nedir?",
             "<p>Cushing sendromu (hiperadrenokortisizm), böbreküstü bezlerinin uzun süre fazla kortizol üretmesiyle ortaya çıkan bir hormon hastalığıdır. Nedeni çoğunlukla beyindeki hipofiz bezinde, böbreküstü bezlerini aşırı uyaran küçük bir tümördür. Daha az sıklıkla tümör doğrudan böbreküstü bezinin kendisindedir.</p>"
             "<p>Uzun süre yüksek dozda kortizon içeren ilaç kullanımı da benzer bir tabloya yol açabilir. Buna ilaca bağlı (iyatrojenik) Cushing denir.</p>"),
            ("Cushing sendromu ne kadar yaygın?",
             "<p>İngiltere'de 905.544 köpeğin veteriner kaydını inceleyen VetCompass çalışmasına göre köpeklerin yaklaşık %0,17'sinde Cushing sendromu var; her yıl yaklaşık %0,06'sı yeni tanı alıyor. Aynı ekibin daha önceki çalışması oranı %0,28 olarak bulmuştu. Hastalık çoğunlukla orta yaşlı ve yaşlı köpeklerde görülür; yaş ilerledikçe risk artar.</p>"
             "<table><thead><tr><th>Risk faktörü</th><th>Bulgu (VetCompass, 2021)</th></tr></thead><tbody>"
             "<tr><td>Bichon Frise</td><td>Melez köpeklere göre 6,2 kat</td></tr>"
             "<tr><td>Border Terrier</td><td>5,4 kat</td></tr>"
             "<tr><td>Minyatür Schnauzer</td><td>3,1 kat</td></tr>"
             "<tr><td>Yorkshire ve Jack Russell Terrier</td><td>Yüksek risk</td></tr>"
             "<tr><td>Labrador Retriever</td><td>Daha düşük risk</td></tr>"
             "</tbody></table>"),
            ("Cushing sendromu belirtileri nelerdir?",
             "<ul><li>Çok su içme ve çok idrara çıkma, evde idrar kaçırma</li>"
             "<li>Aşırı iştah, sürekli yiyecek arama</li>"
             "<li>Karın şişliği (“göbek sarkması”)</li>"
             "<li>Gövdede iki yanda simetrik tüy dökülmesi, incelmiş deri</li>"
             "<li>Dinlenirken bile hızlı soluma</li>"
             "<li>Kas kaybı, halsizlik, egzersiz isteksizliği</li></ul>"
             "<p>Belirtiler yavaş geliştiği için çoğu zaman “yaşlandı” diye fark edilmez. Köpeğiniz eskisinden belirgin şekilde fazla su içiyorsa hekiminize danışın.</p>"),
            ("Cushing sendromu nasıl teşhis edilir?",
             "<p>Tek bir test yeterli değildir. Veteriner hekim önce rutin kan ve idrar testlerine bakar; ardından düşük doz deksametazon baskılama testi veya ACTH uyarı testi gibi hormon testleriyle tanıyı doğrular. Karın ultrasonu, sorunun hipofizden mi yoksa böbreküstü bezinden mi kaynaklandığını ayırt etmeye yardımcı olur.</p>"
             "<p>Hormon testleri başka hastalıklardan etkilenebildiği için tanı, belirtiler ve test sonuçları birlikte değerlendirilerek konur.</p>"),
            ("Cushing sendromu nasıl tedavi edilir?",
             "<p>Cushing sendromunun en yaygın tedavisi, kortizol üretimini azaltan trilostandır. Trilostan içeren <a href=\"../urun/vetoryl.html\">Vetoryl</a> ağızdan, yemekle birlikte verilen bir kapsüldür. VetCompass çalışmasında tanı alan köpeklerin %91'i trilostanla tedavi edildi; ameliyat yalnızca %0,4'ünde yapıldı.</p>"
             "<table><thead><tr><th>Seçenek</th><th>Ne zaman</th><th>Not</th></tr></thead><tbody>"
             "<tr><td>Trilostan (Vetoryl)</td><td>Hipofiz ve böbreküstü kaynaklı Cushing</td><td>Ömür boyu; düzenli kan testiyle doz ayarı</td></tr>"
             "<tr><td>Böbreküstü bezi ameliyatı</td><td>Böbreküstü bezinde tek tümör</td><td>Uzman cerrahi merkez gerekir</td></tr>"
             "<tr><td>Kortizon ilacının azaltılması</td><td>İlaca bağlı Cushing</td><td>Hekim gözetiminde, yavaş yavaş</td></tr>"
             "</tbody></table>"
             "<p>Tedaviye başladıktan sonra ilk haftalarda ve doz değiştiğinde kan testi tekrarlanır. Halsizlik, kusma, ishal veya iştahsızlık görürseniz ilacı vermeden önce hekiminizi arayın; bunlar kortizolün fazla düştüğünü gösterebilir. Ayrıntılar için <a href=\"vetoryl-nedir.html\">Vetoryl nedir?</a></p>"),
            ("Cushing tedavi edilmezse ne olur?",
             "<p>Tedavi edilmeyen Cushing sendromu; idrar yolu ve deri enfeksiyonları, yüksek tansiyon, şeker hastalığı ve pıhtı oluşumu gibi sorunların riskini artırır. Tedaviyle belirtiler çoğu köpekte haftalar ve aylar içinde azalır: su tüketimi ve iştah normale döner, tüyler yeniden çıkar.</p>"),
            ("Vetoryl nereden bulunur?", _nereden("Vetoryl", "vetoryl", " 10 mg ve 30 mg kapsüller için birkaç aylık ihtiyacınızı tek seferde ayırabiliriz.")),
        ],
        faqs=[
            ("Cushing sendromu tamamen iyileşir mi?", "Hipofiz kaynaklı Cushing ilaçla kontrol altına alınır ama tamamen iyileşmez; tedavi ömür boyu sürer. Böbreküstü bezindeki tek bir tümör ameliyatla çıkarılırsa iyileşme mümkündür."),
            ("Cushing'li köpek ne kadar yaşar?", "Tedavi edilen ve düzenli kontrole getirilen köpeklerin birçoğu yıllarca iyi bir yaşam sürer. Süre; köpeğin yaşına, eşlik eden hastalıklara ve hastalığın nedenine göre değişir."),
            ("Köpeğim çok su içiyor, Cushing olabilir mi?", "Olabilir, ancak çok su içme böbrek hastalığı, şeker hastalığı ve rahim iltihabı gibi başka sorunlarda da görülür. Nedenini kan ve idrar testleriyle hekiminiz belirler."),
            ("Vetoryl aç karnına verilir mi?", "Hayır. Vetoryl yemekle birlikte verilir; yemekle alındığında daha iyi emilir. Dozu ve saati veteriner hekiminiz belirler."),
        ],
        sources=[
            ("Schofield I ve ark. Frequency and risk factors for naturally occurring Cushing's syndrome in dogs attending UK primary-care practices (Journal of Small Animal Practice, 2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9299886/"),
            ("O'Neill DG ve ark. Epidemiology of hyperadrenocorticism among 210,824 dogs attending primary-care veterinary practices in the UK (Journal of Small Animal Practice, 2016)", "https://rvc-repository.worktribe.com/OutputFile/1396544"),
            ("FDA – Vetoryl (trilostan) onay özeti, NADA 141-291", "https://animaldrugsatfda.fda.gov/adafda/app/search/public/document/downloadFoi/855"),
        ],
        products=["vetoryl"],
    ),

    # ------------------------------------------------------------------ Parvo
    dict(
        slug="kopeklerde-parvovirus",
        title="Köpeklerde Parvovirüs: Belirtiler, İlk Saatler ve Tedavi",
        seo_title="Köpeklerde Parvo: Belirtiler ve Tedavi",
        desc="Köpeklerde parvovirüs nasıl bulaşır, ilk belirtileri nelerdir, ne zaman acil? Sıvı desteği, interferon omega (Virbagen Omega) ve aşıyla korunma.",
        date="2026-12-11", updated="2026-12-11", cat="Antiviral ve Bağışıklık",
        summary="Parvovirüs, özellikle aşısı tamamlanmamış yavru köpeklerde kusma, kanlı ishal ve hızlı sıvı kaybına yol açan, çok bulaşıcı bir virüs hastalığıdır. Belirti başladığında saatler önemlidir: hemen veteriner hekime gidin. Tedaviyle köpeklerin çoğu iyileşir; bir çalışmada yatırılarak tedavi edilen köpeklerin %90'ı, ayakta tedavi edilenlerin %80'i taburcu oldu.",
        sections=[
            ("Köpeklerde parvovirüs nedir, nasıl bulaşır?",
             "<p>Parvovirüs (CPV-2), bağırsak duvarını ve kemik iliğini hedef alan bir virüstür. Enfekte köpeğin dışkısıyla çevreye çok yüksek miktarda virüs yayılır. Virüs; ayakkabı, eller, mama kapları ve toprakla taşınır ve dışarıda aylarca canlı kalabilir.</p>"
             "<p>En çok 6 haftalık ile 6 aylık arası, aşıları tamamlanmamış yavrular risk altındadır. Aşısız erişkin köpekler de hastalanabilir.</p>"),
            ("Parvo belirtileri nelerdir?",
             "<ul><li>Ani halsizlik, oyun isteğinin kaybolması</li>"
             "<li>İştahsızlık</li>"
             "<li>Tekrarlayan kusma</li>"
             "<li>Kötü kokulu, sıklıkla kanlı ishal</li>"
             "<li>Ateş veya ileri dönemde vücut ısısının düşmesi</li>"
             "<li>Hızlı sıvı kaybı: çökmüş gözler, kuru diş eti</li></ul>"
             "<p>Belirtiler genellikle virüsle karşılaştıktan 3–7 gün sonra başlar.</p>"),
            ("Parvo şüphesinde ilk saatlerde ne yapmalı?",
             "<ol><li><strong>Hemen hekiminizi arayın.</strong> Aşısı eksik bir yavruda kusma ve ishal birlikteyse beklemeyin.</li>"
             "<li><strong>Kliniğe haber vererek gidin.</strong> Hastalık çok bulaşıcı olduğu için klinik sizi ayrı bir girişten alabilir.</li>"
             "<li><strong>Evde zorla su veya yemek vermeyin.</strong> Sürekli kusan köpekte bu kusmayı artırır; sıvı ihtiyacı damar yoluyla karşılanır.</li>"
             "<li><strong>Diğer köpekleri ayırın.</strong> Hasta köpeğin dışkısını hemen toplayın.</li></ol>"),
            ("Parvo nasıl teşhis edilir?",
             "<p>Veteriner hekim dışkıda parvovirüs antijenini arayan hızlı bir testle tanıyı çoğu zaman dakikalar içinde koyar. Kan sayımında beyaz kan hücrelerinin düşmesi de parvoyu destekleyen bir bulgudur ve hastalığın ağırlığını gösterir. Yakın zamanda aşılanan köpeklerde hızlı test yanlış pozitif çıkabilir; hekim bunu da değerlendirir.</p>"),
            ("Parvo nasıl tedavi edilir?",
             "<p>Parvovirüsü doğrudan yok eden bir ilaç yoktur. Tedavi, bağırsak iyileşene kadar köpeği hayatta tutan destek tedavisine dayanır:</p>"
             "<table><thead><tr><th>Destek</th><th>Amaç</th></tr></thead><tbody>"
             "<tr><td>Damar yoluyla sıvı</td><td>Sıvı kaybını ve şeker, potasyum eksikliğini gidermek</td></tr>"
             "<tr><td>Kusma önleyici (ör. maropitant, <a href=\"../urun/cerenia.html\">Cerenia</a>)</td><td>Kusmayı kontrol etmek, beslenmeyi mümkün kılmak</td></tr>"
             "<tr><td>Antibiyotik</td><td>Zarar görmüş bağırsaktan kana geçen bakterilere karşı</td></tr>"
             "<tr><td>Erken beslenme</td><td>Bağırsağın daha hızlı toparlanması</td></tr>"
             "<tr><td>İnterferon omega (<a href=\"../urun/virbagen-omega.html\">Virbagen Omega</a>)</td><td>Ölüm oranını ve belirtileri azaltmak</td></tr>"
             "</tbody></table>"
             "<p>Hastanede yatış genellikle birkaç gün sürer. Colorado Eyalet Üniversitesi'nin randomize çalışmasında yatırılarak tedavi edilen köpeklerin %90'ı, klinik destekli ayakta tedavi protokolündekilerin %80'i taburcu oldu; ortalama yatış süresi iki grupta da 4 gün civarındaydı.</p>"),
            ("Virbagen Omega parvoda ne işe yarar?",
             "<p>Virbagen Omega, kedi kaynaklı rekombinant interferon omega içerir ve vücudun virüse karşı savunmasını destekler. Avrupa İlaç Ajansı'nın değerlendirmesine göre, parvovirüslü köpeklerde Virbagen Omega ile tedavi edilenlerin ölüm oranı, tedavi edilmeyenlere göre 4,4 ile 6,4 kat daha düşüktü.</p>"
             "<p>Virbagen Omega destek tedavisinin yerine geçmez, ona eklenir. Klinikte damar içine uygulanır. Ayrıntılar için <a href=\"virbagen-omega-nedir.html\">Virbagen Omega nedir?</a></p>"),
            ("Parvodan nasıl korunulur?",
             "<ol><li><strong>Aşı:</strong> Yavru aşı serisini hekiminizin takvimine göre eksiksiz tamamlayın. Parvoya karşı en etkili koruma aşıdır.</li>"
             "<li><strong>Aşılar bitene kadar dikkat:</strong> Yavruyu parklara, bilinmeyen köpeklerin dolaştığı alanlara indirmeyin.</li>"
             "<li><strong>Temizlik:</strong> Virüs birçok dezenfektana dayanıklıdır. Hasta köpeğin bulunduğu alanı hekiminizin önereceği uygun bir dezenfektanla temizleyin.</li>"
             "<li><strong>Yeni yavru:</strong> Evde yakın zamanda parvo geçiren köpek olduysa yeni bir yavru almadan önce hekiminize danışın.</li></ol>"),
            ("Virbagen Omega nereden bulunur?", _nereden("Virbagen Omega", "virbagen-omega", " Ürün buzdolabında saklandığı için teslim alırken soğutucu çanta getirmenizi öneririz. Parvo acil bir durumdur; tedaviye başlamak için ilacı beklemeyin, önce hekiminize başvurun.")),
        ],
        faqs=[
            ("Parvo insanlara veya kedilere bulaşır mı?", "Köpek parvovirüsü insanlara bulaşmaz. Kedilerin kendine özgü parvovirüsü (kedi panlöykopenisi) vardır; köpek parvovirüsünün bazı türleri kedileri de enfekte edebilir. Ev hayvanlarınızın aşılarını hekiminizle konuşun."),
            ("Parvo geçiren köpek tekrar hastalanır mı?", "İyileşen köpekler genellikle uzun süreli bağışıklık kazanır. Ancak iyileştikten sonra bir süre dışkıyla virüs saçmaya devam edebilir; diğer köpeklerden ne kadar süre ayrı tutulacağını hekiminize sorun."),
            ("Aşılı köpek parvo olur mu?", "Aşı serisini tamamlamış köpeklerde parvo nadirdir. Yavrularda anneden gelen antikorlar aşının etkisini bir süre engelleyebildiği için seri tamamlanana kadar dikkatli olun."),
            ("Parvo evde tedavi edilebilir mi?", "Ağır vakalar hastanede tedavi edilmelidir. Hastanede yatış mümkün olmadığında, hekim gözetiminde yürütülen ayakta tedavi protokolleri bir alternatif olabilir; ancak günlük kontrol ve kan testi gerektirir."),
        ],
        sources=[
            ("Venn EC ve ark. Evaluation of an outpatient protocol in the treatment of canine parvoviral enteritis (Journal of Veterinary Emergency and Critical Care, 2017)", "https://pubmed.ncbi.nlm.nih.gov/27918639/"),
            ("EMA – Virbagen Omega, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/virbagen-omega"),
            ("UK VMD – Virbagen Omega ürün özellikleri özeti (SPC)", "https://www.vmd.defra.gov.uk/productinformationDatabase/files/SPC_Documents/SPC_3025102.PDF"),
        ],
        products=["virbagen-omega", "cerenia"],
    ),

    # ------------------------------------------------------------------ Leishmania ilaçları (4b)
    dict(
        slug="leishmania-tedavisinde-kullanilan-ilaclar",
        title="Leishmania Tedavisinde Kullanılan İlaçlar: Milteforan, Glucantime ve Allopurinol",
        seo_title="Leishmania Tedavisinde Kullanılan İlaçlar",
        desc="Köpeklerde leishmaniasis tedavisinde kullanılan ilaçların karşılaştırması: Milteforan, Glucantime, allopurinol ve domperidon. Kılavuzlar ne diyor?",
        date="2026-12-11", updated="2026-12-11", cat="Antiparaziter",
        summary="Köpeklerde leishmaniasis tedavisi iki ilacın birlikte kullanılmasına dayanır. Kılavuzlar miltefosin (Milteforan) veya meglumin antimonyatı (Glucantime) allopurinol ile birlikte ilk seçenek olarak önerir. Miltefosin ağızdan verilir, antimonyat ise enjeksiyonla uygulanır. Allopurinol aylarca sürdürülür. Domperidon bazı durumlarda destek olarak eklenebilir. Seçimi köpeğin evresi ve böbrek durumu belirler.",
        sections=[
            ("Leishmania tedavisinde hangi ilaçlar kullanılır?",
             "<p>Uluslararası LeishVet grubu ve Dünya Veteriner Dermatoloji Birliği'nin (WAVD) 2025 uzlaşı raporu iki ilk seçenek tanımlar: miltefosin ile allopurinol veya meglumin antimonyat ile allopurinol. Birinci ilaç parazit yükünü hızla düşürür; allopurinol ise parazitin çoğalmasını uzun süre baskılar.</p>"
             "<table><thead><tr><th>İlaç</th><th>Örnek ürün</th><th>Nasıl verilir</th><th>Süre</th><th>Tedavideki yeri</th></tr></thead><tbody>"
             "<tr><td>Miltefosin</td><td><a href=\"../urun/milteforan.html\">Milteforan</a></td><td>Ağızdan, yemeğe eklenerek</td><td>Ürün bilgisine göre 28 gün</td><td>Allopurinol ile ilk seçenek</td></tr>"
             "<tr><td>Meglumin antimonyat</td><td>Glucantime</td><td>Deri altı enjeksiyon</td><td>Birkaç hafta</td><td>Allopurinol ile ilk seçenek</td></tr>"
             "<tr><td>Allopurinol</td><td>Çeşitli</td><td>Ağızdan</td><td>LeishVet'e göre 6–12 ay</td><td>Her iki kombinasyonun ortak parçası</td></tr>"
             "<tr><td>Domperidon</td><td>Çeşitli</td><td>Ağızdan</td><td>LeishVet'e göre 1 ay</td><td>Bağışıklık desteği; ek seçenek</td></tr>"
             "</tbody></table>"
             "<p>Dozlar köpeğin kilosuna ve durumuna göre hekim tarafından belirlenir; bu yazıda doz verilmez.</p>"),
            ("Milteforan (miltefosin) nasıl etki eder?",
             "<p>Miltefosin, parazitin hücre zarını bozarak onu öldürür. Milteforan ağızdan, yemeğe karıştırılarak verilir; enjeksiyon gerekmez ve evde uygulanabilir. En sık görülen yan etkileri kusma ve ishaldir; bunlar genellikle hafif ve geçicidir. Yemekle birlikte vermek sindirim şikâyetlerini azaltır.</p>"
             "<p>WAVD raporu, miltefosinin tek başına kullanılmamasını, her zaman allopurinol ile birlikte verilmesini önerir. Ayrıntılar için <a href=\"milteforan-nedir.html\">Milteforan nedir?</a></p>"),
            ("Glucantime (meglumin antimonyat) nasıl etki eder?",
             "<p>Meglumin antimonyat, Akdeniz ülkelerinde uzun yıllardır kullanılan bir antimon bileşiğidir ve parazit yükünü güçlü şekilde düşürür. Her gün deri altına enjeksiyonla uygulanır. Enjeksiyon yerinde ağrı ve şişlik görülebilir. Böbrekler üzerindeki olası etkisi nedeniyle böbrek sorunu olan köpeklerde hekimler dikkatli davranır ve böbrek değerlerini yakından izler.</p>"
             "<p>Avrupa İlaç kataloğunda Glucantime bulunmuyor. Bu ilaç için veteriner hekiminize danışın.</p>"),
            ("Milteforan mı Glucantime mı?",
             "<p>Kılavuzlar iki seçeneği eşit derecede birinci basamak kabul eder; aralarında kesin bir üstünlük yoktur. Seçim pratikte köpeğin durumuna, sahibin günlük enjeksiyon yapıp yapamayacağına ve ilaca erişime göre yapılır.</p>"
             "<table><thead><tr><th></th><th>Milteforan</th><th>Glucantime</th></tr></thead><tbody>"
             "<tr><td>Uygulama</td><td>Ağızdan, evde</td><td>Günlük enjeksiyon</td></tr>"
             "<tr><td>En sık yan etki</td><td>Kusma, ishal</td><td>Enjeksiyon yerinde ağrı, şişlik</td></tr>"
             "<tr><td>Böbrek</td><td>Böbrek sorunu olan köpeklerde sık tercih edilir</td><td>Böbrek değerleri yakından izlenir</td></tr>"
             "<tr><td>Avantajı</td><td>İğnesiz, evde uygulanabilir</td><td>Uzun kullanım deneyimi, güçlü etki</td></tr>"
             "</tbody></table>"),
            ("Allopurinol ne işe yarar, ne kadar kullanılır?",
             "<p>Allopurinol parazitin çoğalmasını baskılar ama onu öldürmez. Bu yüzden her iki kombinasyonda da uzun süre, LeishVet kılavuzuna göre 6–12 ay verilir. Bazı köpeklerde daha uzun sürdürülür.</p>"
             "<p>Allopurinolün en önemli yan etkisi, idrarda ksantin kristalleri ve taşı oluşmasıdır. Bu nedenle tedavi boyunca idrar düzenli kontrol edilir ve hekim düşük pürinli bir diyet önerebilir. Kristal veya taş gelişirse hekim dozu azaltabilir ya da ilacı değiştirebilir.</p>"),
            ("Domperidon ne zaman kullanılır?",
             "<p>Domperidon, bağışıklık sistemini parazite karşı daha etkili bir yanıta yönlendiren bir ilaçtır. Kısa süreli kullanılır. LeishVet, allopurinole bağlı ksantin sorunu gelişen köpeklerde domperidonun allopurinole alternatif olarak düşünülebileceğini belirtir.</p>"
             "<p>2023'te yayımlanan plasebo kontrollü bir çalışmada, belirti göstermeyen ama antikoru pozitif olan köpeklerde hastalık gelişme oranı domperidon grubunda %19,4, plasebo grubunda %38,6 bulundu. Hasta köpeklerdeki kanıt ise henüz sınırlıdır.</p>"),
            ("Tedavi sonrası neler izlenir?",
             "<ol><li><strong>İlk ay:</strong> Kan sayımı, biyokimya, idrar ve idrarda protein ölçümü</li>"
             "<li><strong>İlk yıl:</strong> 3–6 ayda bir kontrol ve antikor düzeyi takibi</li>"
             "<li><strong>Sonrası:</strong> Köpek iyi görünse bile yılda en az bir veya iki kez kontrol</li></ol>"
             "<p>Parazit genellikle vücuttan tamamen temizlenmediği için hastalık tekrarlayabilir. Düzenli kontrol, tekrarlamayı erken yakalamanın tek yoludur. Hastalığın geneli için <a href=\"kopeklerde-leishmaniasis.html\">Köpeklerde leishmaniasis</a> rehberimize bakabilirsiniz.</p>"),
            ("Milteforan nereden bulunur?", _nereden("Milteforan", "milteforan", " Kaç şişe gerektiği köpeğin kilosuna göre değişir; 28 günlük kürün tamamını tek seferde ayırabiliriz.")),
        ],
        faqs=[
            ("Leishmania tedavisinde tek ilaç yeterli mi?", "Hayır. Güncel kılavuzlar miltefosin veya meglumin antimonyatın allopurinol ile birlikte kullanılmasını önerir. Tek ilaçla tedavi, hastalığın tekrarlama riskini artırır."),
            ("Milteforan kürü kaç gün sürer?", "Milteforan'ın Avrupa ürün bilgisinde kür süresi 28 gündür. Allopurinol ise bu sürenin ötesinde aylarca devam eder. Planı hekiminiz belirler."),
            ("Allopurinol ömür boyu mu kullanılır?", "LeishVet kılavuzu en az 6–12 ay önerir. Köpeğin klinik durumu ve test sonuçları iyiyse hekim ilacı kesebilir; bazı köpeklerde daha uzun süre gerekir."),
            ("Tedavi sırasında köpeğimin idrarı neden kontrol ediliyor?", "Allopurinol idrarda ksantin kristali ve taşı yapabilir; leishmaniasis de böbreklere zarar verebilir. İdrar kontrolü her iki sorunu erken yakalamak içindir."),
        ],
        sources=[
            ("WAVD Consensus Statement: Treatment and Prevention of Canine Leishmaniosis (2025)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12590123/"),
            ("LeishVet – Therapy of canine leishmaniosis", "https://www.leishvet.org/therapy/"),
            ("LeishVet guidelines for the practical management of canine leishmaniosis (Parasites & Vectors, 2011)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3125381/"),
            ("Baxarias M ve ark. A blinded, randomized and controlled multicenter clinical trial of Leisguard (domperidone) in healthy Leishmania infantum-seropositive dogs (Parasites & Vectors, 2023)", "https://link.springer.com/10.1186/s13071-023-05903-0"),
            ("AB Veteriner İlaç Veri Tabanı – Milteforan 20 mg/ml oral solüsyon", "https://medicines.health.europa.eu/veterinary/en/600000993036"),
        ],
        products=["milteforan"],
        compared=[("Milteforan", "miltefosin", "milteforan"), ("Glucantime", "meglumin antimonyat", None), ("Allopurinol", "allopurinol", None), ("Domperidon", "domperidon", None)],
    ),

    # ------------------------------------------------------------------ Suprelorin mi cerrahi mi (4b)
    dict(
        slug="suprelorin-mi-cerrahi-kisirlastirma-mi",
        title="Suprelorin mi Cerrahi Kısırlaştırma mı? Erkek Köpeklerde İki Yöntemin Karşılaştırması",
        seo_title="Suprelorin mi Cerrahi Kısırlaştırma mı?",
        desc="Kısırlaştırma çipi (Suprelorin) ile cerrahi kısırlaştırmanın farkları: kalıcılık, ne zaman etki eder, anestezi, geri dönüşüm ve hangi köpek için hangisi uygun?",
        date="2026-12-11", updated="2026-12-11", cat="Endokrin ve Üreme",
        summary="Suprelorin, erkek köpeklerde deri altına yerleştirilen ve geçici, geri dönüşümlü kısırlık sağlayan bir “kısırlaştırma çipi”dir. Etkisi yaklaşık 6 haftada başlar; 4,7 mg implant en az 6 ay, 9,4 mg implant en az 12 ay sürer. Cerrahi kısırlaştırma ise kalıcıdır ve tek seferde yapılır ama anestezi gerektirir. Kalıcı karar vermeden önce etkiyi görmek isteyenler için Suprelorin iyi bir seçenektir.",
        sections=[
            ("Suprelorin ile cerrahi kısırlaştırma arasındaki fark nedir?",
             "<p>Temel fark kalıcılıktır. Cerrahi kısırlaştırmada testisler alınır ve sonuç kalıcıdır. Suprelorin ise testosteron üretimini geçici olarak durdurur; implantın etkisi bitince doğurganlık geri döner.</p>"
             "<table><thead><tr><th></th><th>Suprelorin</th><th>Cerrahi kısırlaştırma</th></tr></thead><tbody>"
             "<tr><td>Kalıcılık</td><td>Geçici, geri dönüşümlü</td><td>Kalıcı</td></tr>"
             "<tr><td>Uygulama</td><td>Deri altına implant, anestezi gerekmez</td><td>Genel anestezi altında ameliyat</td></tr>"
             "<tr><td>Etkinin başlaması</td><td>Yaklaşık 6 hafta</td><td>Hormon etkisi haftalar içinde azalır</td></tr>"
             "<tr><td>Süre</td><td>4,7 mg: en az 6 ay · 9,4 mg: en az 12 ay</td><td>Ömür boyu</td></tr>"
             "<tr><td>Tekrar gerekir mi?</td><td>Evet, etki sürdürülmek isteniyorsa</td><td>Hayır</td></tr>"
             "<tr><td>Uzun vadede maliyet</td><td>Her yenilemede tekrar</td><td>Tek seferlik</td></tr>"
             "</tbody></table>"),
            ("Kısırlaştırma çipi (Suprelorin) nasıl çalışır?",
             "<p>Suprelorin, deslorelin adlı bir hormon benzeri madde içerir ve deri altına, genellikle iki kürek kemiği arasına yerleştirilir. Önce kısa bir süre hormon üretimini uyarır, ardından testosteron üretimini durdurur. Bu nedenle ilk birkaç hafta erkek davranışlarında geçici bir artış görülebilir.</p>"
             "<p>Avrupa ürün bilgisine göre kısırlık uygulamadan yaklaşık 6 hafta sonra başlar. Bu ilk 6 haftada köpeğin kızgın dişilerden uzak tutulması gerekir. Çok seyrek olarak kısırlık 18 aydan uzun sürebilir. Ayrıntılar için <a href=\"suprelorin-nedir.html\">Suprelorin nedir?</a></p>"),
            ("Suprelorin ne zaman daha uygun?",
             "<ul><li><strong>Kararsız sahipler:</strong> Kısırlaştırmanın köpeğin davranışını nasıl etkileyeceğini görmek isteyenler</li>"
             "<li><strong>Anestezi riski yüksek köpekler:</strong> Yaşlı veya kalp, solunum sorunu olan köpekler</li>"
             "<li><strong>Damızlıkta ara:</strong> İleride çiftleştirilecek ama bir süre kısır kalması istenen köpekler</li>"
             "<li><strong>Prostat sorunları:</strong> Testosterona bağlı prostat büyümesinde hekimin önerisiyle</li></ul>"),
            ("Cerrahi kısırlaştırma ne zaman daha uygun?",
             "<ul><li>Kalıcı bir çözüm isteniyorsa</li>"
             "<li>Testislerden biri veya ikisi karın içinde kalmışsa (inmemiş testis). Bu durumda tümör riski nedeniyle ameliyat önerilir.</li>"
             "<li>Testiste tümör veya başka bir hastalık varsa</li>"
             "<li>Her 6 veya 12 ayda bir yenileme yapmak pratik değilse</li></ul>"
             "<p>Cerrahi tek seferliktir ve doğurganlık sorununu kalıcı olarak çözer. Buna karşılık genel anestezi ve birkaç günlük iyileşme süreci gerektirir.</p>"),
            ("Suprelorin davranış sorunlarını çözer mi?",
             "<p>Testosterona bağlı davranışlar (işaretleme, dişi peşinde kaçma, bazı erkek köpeklere karşı saldırganlık) çoğu zaman azalır. Ancak her davranış sorunu testosterona bağlı değildir. Korku kaynaklı saldırganlık veya öğrenilmiş alışkanlıklar kısırlaştırmayla düzelmeyebilir ve bazı köpeklerde artabilir. Bu yüzden davranış nedeniyle kısırlaştırma düşünüyorsanız önce hekiminizle konuşun; Suprelorin burada geri dönüşü olan bir deneme imkânı sunar.</p>"),
            ("Yan etkileri nelerdir?",
             "<p><strong>Suprelorin:</strong> İlk haftalarda testosteron kısa süre yükselebilir. Uygulama yerinde birkaç hafta süren hafif şişlik görülebilir. Testislerde küçülme beklenen bir etkidir. Tüy yapısında değişiklik, iştah artışı ve kilo alma görülebilir.</p>"
             "<p><strong>Cerrahi:</strong> Anestezi riski, yara enfeksiyonu veya şişlik gibi ameliyat sonrası sorunlar görülebilir. Uzun vadede kilo alma eğilimi artabilir; mama miktarını hekiminizle ayarlayın.</p>"),
            ("Suprelorin nereden bulunur?", _nereden("Suprelorin", "suprelorin", " 4,7 mg ve 9,4 mg implantlar için stok sorabilirsiniz. İmplant yalnızca veteriner hekim tarafından yerleştirilir.")),
        ],
        faqs=[
            ("Kısırlaştırma çipi ne kadar sürede etki eder?", "Avrupa ürün bilgisine göre kısırlık yaklaşık 6 hafta sonra başlar. Bu süre içinde köpeğinizi kızgın dişilerden uzak tutun."),
            ("Suprelorin'in etkisi bitince köpek tekrar doğurgan olur mu?", "Evet. Suprelorin'in etkisi geri dönüşümlüdür; implantın etkisi bittikten sonra testosteron üretimi ve doğurganlık geri döner. Çok seyrek olarak bu süre 18 ayı aşabilir."),
            ("Suprelorin dişi köpeklerde kullanılır mı?", "Avrupa'daki köpek onayı erkek köpekler içindir. Dişi köpekler için seçenekleri veteriner hekiminize danışın."),
            ("Suprelorin sonrası cerrahi kısırlaştırma yapılabilir mi?", "Evet. Suprelorin denedikten sonra kalıcı çözüme geçmek isteyen sahipler köpeklerini daha sonra ameliyatla kısırlaştırabilir. Zamanlamayı hekiminizle planlayın."),
        ],
        sources=[
            ("EMA – Suprelorin, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/suprelorin"),
            ("AB Veteriner İlaç Veri Tabanı – Suprelorin 4,7 mg ürün bilgisi", "https://medicines.health.europa.eu/veterinary/en/documents/download/e3299023-7992-4b72-97b9-d268a3b4b77b"),
            ("EMA CVMP – Suprelorin 9,4 mg değerlendirme özeti", "https://www.ema.europa.eu/en/documents/smop/cvmp-post-authorisation-summary-positive-opinion-suprelorin-ii-0032-g_en.pdf"),
        ],
        products=["suprelorin"],
        compared=[("Suprelorin", "deslorelin", "suprelorin"), ("Cerrahi kısırlaştırma", None, None)],
    ),

    # ------------------------------------------------------------------ Cytopoint mi Apoquel mi (4b)
    dict(
        slug="cytopoint-mi-apoquel-mi",
        title="Cytopoint mi Apoquel mi? Köpeklerde Kaşıntı Tedavisinde İki Seçenek",
        seo_title="Cytopoint mi Apoquel mi?",
        desc="Cytopoint (lokivetmab) ile Apoquel (oklasitinib) arasındaki farklar: nasıl etki eder, nasıl verilir, kimler için uygun ve yan etkileri neler?",
        date="2026-12-11", updated="2026-12-16", cat="Dermatoloji ve Kulak",
        summary="Cytopoint ve Apoquel, köpeklerde alerjik kaşıntıyı kontrol eden iki farklı ilaçtır. Cytopoint, kaşıntı sinyalini taşıyan IL-31'i hedefleyen ve ayda bir klinikte yapılan bir enjeksiyondur. Apoquel ise her gün ağızdan verilen bir tablettir ve birkaç farklı kaşıntı ve iltihap sinyalini baskılar. Apoquel 12 aydan küçük ve 3 kg'dan hafif köpeklerde kullanılmaz.",
        sections=[
            ("Cytopoint ile Apoquel arasındaki fark nedir?",
             "<p>Cytopoint bir monoklonal antikordur: yalnızca kaşıntı sinyalini taşıyan interlökin-31'e (IL-31) bağlanır ve onu etkisiz hâle getirir. Apoquel ise bir JAK inhibitörüdür: IL-31 dahil birçok kaşıntı ve iltihap sinyalinin hücre içindeki iletimini baskılar. Cytopoint daha dar, Apoquel daha geniş bir etki alanına sahiptir.</p>"
             "<table><thead><tr><th></th><th>Cytopoint</th><th>Apoquel</th></tr></thead><tbody>"
             "<tr><td>Etken madde</td><td>Lokivetmab (monoklonal antikor)</td><td>Oklasitinib (JAK inhibitörü)</td></tr>"
             "<tr><td>Nasıl verilir</td><td>Klinikte deri altı enjeksiyon</td><td>Evde ağızdan tablet</td></tr>"
             "<tr><td>Sıklık</td><td>Ayda bir (AB ürün bilgisi)</td><td>Başta günde iki, sonra günde bir</td></tr>"
             "<tr><td>Etki başlangıcı</td><td>Laboratuvar modelinde 8 saat; saha çalışmasında 1 gün içinde</td><td>Hızlı; ilk günlerde</td></tr>"
             "<tr><td>Yaş ve kilo sınırı (AB)</td><td>Ürün bilgisine bakın</td><td>12 aydan küçük ve 3 kg'dan hafif köpeklerde kullanılmaz</td></tr>"
             "<tr><td>Saklama</td><td>Buzdolabında (2–8 °C)</td><td>Oda sıcaklığında</td></tr>"
             "</tbody></table>"),
            ("Cytopoint ne zaman tercih edilir?",
             "<ul><li>Her gün tablet vermenin zor olduğu köpeklerde</li>"
             "<li>Başka hastalıkları olan veya çok ilaç kullanan köpeklerde. Cytopoint vücutta protein gibi yıkılır, karaciğer ve böbrek üzerinden atılmaz.</li>"
             "<li>Kaşıntının ana şikâyet olduğu atopik dermatitte</li></ul>"
             "<p>Cytopoint yalnızca köpekler içindir. Ayrıntılar için <a href=\"cytopoint-nedir.html\">Cytopoint nedir?</a></p>"),
            ("Apoquel ne zaman tercih edilir?",
             "<ul><li>Kaşıntıyla birlikte belirgin iltihap ve kızarıklık olduğunda; geniş etkisi burada avantaj sağlayabilir</li>"
             "<li>Dozun günlük ayarlanması istendiğinde. Tablet olduğu için ilaç kolayca kesilebilir veya azaltılabilir.</li>"
             "<li>Kliniğe ayda bir gitmenin zor olduğu durumlarda</li></ul>"
             "<p>Apoquel'in Avrupa ürün bilgisine göre bağışıklığı baskılanmış veya ilerleyen kötü huylu tümörü olan köpeklerde kullanılmaması gerekir. Avrupa İlaç kataloğunda Apoquel bulunmuyor; bu ilaç için veteriner hekiminize danışın.</p>"),
            ("Hangisi daha etkili?",
             "<p>İki ilacın etkinliği köpeğe göre değişir. Bazı köpekler birine, bazıları diğerine daha iyi yanıt verir. Bir ilaçtan yeterli sonuç alınamadığında hekimler diğerine geçmeyi değerlendirir. Sonuçları karşılaştırmanın en iyi yolu, hekiminizle kaşıntıyı 0–10 arası puanlayarak haftalık takip etmektir.</p>"
             "<p>Bu iki ilacın dışında, kronik atopik dermatitte siklosporin içeren <a href=\"../urun/cyclavance.html\">Cyclavance</a> da bir seçenektir. Etkisi daha yavaş başlar; klinik yanıt genellikle 4–8 hafta içinde alınır.</p>"
             "<p>Her iki ilaç da kaşıntıyı kontrol eder ama alerjinin nedenini ortadan kaldırmaz. Pire kontrolü, besin alerjisi araştırması ve deri enfeksiyonlarının tedavisi her iki durumda da gereklidir.</p>"),
            ("Yan etkileri nelerdir?",
             "<p><strong>Cytopoint:</strong> Seyrek olarak kusma, ishal, halsizlik ve enjeksiyon yerinde tepki görülebilir. Çok seyrek alerjik reaksiyon bildirilmiştir.</p>"
             "<p><strong>Apoquel:</strong> Kusma, ishal ve iştahsızlık görülebilir. Bağışıklık sistemini etkilediği için uzun süre kullanan köpeklerde deri ve kulak enfeksiyonları, deride kitleler açısından düzenli kontrol ve kan testi önerilir.</p>"),
            ("Köpeğimin kaşıntısı neden geçmiyor?",
             "<p>Kaşıntı ilaca rağmen sürüyorsa genellikle altta yatan bir neden atlanmıştır: pire, uyuz, besin alerjisi veya deri ve kulakta bakteri ya da maya enfeksiyonu. Hekiminiz bu nedenleri araştırır. Kaşıntının genel nedenleri için <a href=\"kopeklerde-kasinti-ve-atopik-dermatit.html\">Köpeklerde kaşıntı ve atopik dermatit</a> rehberimize bakabilirsiniz.</p>"),
            ("Cytopoint nereden bulunur?", _nereden("Cytopoint", "cytopoint", " Ürün buzdolabında saklandığı için teslim alırken soğutucu çanta getirmenizi öneririz.")),
        ],
        faqs=[
            ("Cytopoint ve Apoquel birlikte kullanılabilir mi?", "Bazı durumlarda hekimler kısa süre birlikte kullanmayı değerlendirebilir. Bu karar köpeğinizin durumuna göre veteriner hekiminizindir."),
            ("Cytopoint kedilerde kullanılır mı?", "Hayır. Cytopoint köpeğe özgü bir antikordur ve yalnızca köpekler için onaylıdır. Kedilerde kaşıntı için hekiminize danışın."),
            ("Apoquel yavru köpeklerde kullanılır mı?", "Avrupa ürün bilgisine göre Apoquel 12 aydan küçük ve 3 kg'dan hafif köpeklerde kullanılmaz."),
            ("Cytopoint'in etkisi ne kadar sürer?", "Avrupa ürün bilgisinde Cytopoint ayda bir uygulanır. Etkinin süresi köpekten köpeğe değişebilir; tekrar aralığını hekiminiz belirler."),
        ],
        sources=[
            ("EMA – Cytopoint, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/cytopoint"),
            ("Avrupa Komisyonu – Apoquel ürün bilgisi (Ek I)", "https://ec.europa.eu/health/documents/community-register/2013/20130912126630/anx_126630_en.pdf"),
            ("Long term use of lokivetmab (Cytopoint®) in atopic dogs (2025)", "https://pubmed.ncbi.nlm.nih.gov/40133889/"),
            ("VMD – Cyclavance 100 mg/ml ürün bilgisi (2024)", "https://www.vmd.defra.gov.uk/ProductInformationDatabase/files/SPC_Documents/SPC_2529786.PDF"),
        ],
        products=["cytopoint", "cyclavance"],
        compared=[("Cytopoint", "lokivetmab", "cytopoint"), ("Apoquel", "oklasitinib", None)],
    ),

    # ------------------------------------------------------------------ Librela yan etkileri (paylaşılabilir)
    dict(
        slug="librela-yan-etkileri",
        title="Librela Yan Etkileri: Resmî Veriler Ne Diyor?",
        seo_title="Librela Yan Etkileri: Resmî Veriler",
        desc="Librela (bedinvetmab) yan etkileri hakkında FDA ve İngiltere VMD verileri: hangi etkiler bildirildi, ne sıklıkta görülüyor, nelere dikkat edilmeli?",
        date="2026-12-11", updated="2026-12-11", cat="Ağrı ve Osteoartrit",
        summary="Librela'nın yan etkileri resmî kurumlar tarafından yakından izleniyor. İngiltere'nin veteriner ilaç kurumu VMD'ye göre tedavi edilen her 1.000 köpekten 1–10'unda bir yan etki şüphesi bildiriliyor. ABD'de FDA, 2024'te veteriner hekimlere yazdığı mektupta denge kaybı, nöbet, idrar kaçırma ve çok su içme gibi bildirimlere dikkat çekti. Bu bildirimlerin ilaçla neden-sonuç ilişkisi her vakada kanıtlanmış değildir.",
        sections=[
            ("Librela'nın yan etkileri nelerdir?",
             "<p>Librela ile tedavi edilen köpeklerde en sık bildirilen etkiler denge kaybı (ataksi), iştahsızlık ve halsizliktir. FDA'nın değerlendirdiği bildirimler arasında nöbet, arka bacaklarda güçsüzlük, kalkamama, idrar kaçırma, çok su içme ve çok idrara çıkma da yer alıyor. Bazı bildirimlerde köpeğin öldüğü veya uyutulduğu belirtildi.</p>"
             "<p>Bir bildirimin yapılmış olması, o etkinin ilaçtan kaynaklandığını kanıtlamaz. Librela'yı kullanan köpeklerin çoğu yaşlıdır ve başka hastalıkları vardır. Kurumlar bu bildirimleri tek tek inceleyerek ilaçla ilişkiyi değerlendirir.</p>"),
            ("Librela yan etkileri ne sıklıkta görülüyor?",
             "<p>İngiltere'nin Veteriner İlaçları Direktörlüğü (VMD), Şubat 2026'da tamamladığı ayrıntılı değerlendirmede genel yan etki şüphesini tedavi edilen her 1.000 köpekte 1–10 olarak sınıflandırdı. Bu, Avrupa'daki terminolojide “seyrek” kategorisine karşılık gelir.</p>"
             "<table><thead><tr><th>Bildirim türü</th><th>Sıklık (VMD tahmini)</th></tr></thead><tbody>"
             "<tr><td>Herhangi bir yan etki şüphesi</td><td>1.000 köpekte 1–10</td></tr>"
             "<tr><td>Ölüm (nedeni ne olursa olsun bildirilen)</td><td>10.000 köpekte 1–10</td></tr>"
             "<tr><td>Etkisizlik</td><td>10.000 köpekte 1–10</td></tr>"
             "<tr><td>Eklem hastalığının beklenenden hızlı ilerlemesi</td><td>10.000 köpekte 1'den az</td></tr>"
             "</tbody></table>"
             "<p>Bu oranlar satılan doz sayısından tahmin edilen köpek sayısına dayanır. VMD'nin kendi açıklamasına göre hesaplamada kullanılan köpek başına doz varsayımı kamuya açık değildir. Bu yüzden oranlar yaklaşık değerlerdir.</p>"),
            ("FDA Librela hakkında ne dedi?",
             "<p>ABD Gıda ve İlaç Dairesi (FDA), 16 Aralık 2024'te veteriner hekimlere bir bilgilendirme mektubu (“Dear Veterinarian Letter”) yayımladı. Mektup, Librela ile tedavi edilen köpeklerde bildirilen nörolojik belirtiler, idrar kaçırma ve çok su içme gibi olaylara dikkat çekti. FDA, ürün etiketine onay sonrası deneyimlere ilişkin bir bölüm eklenmesini önerdi.</p>"
             "<p>Üretici Zoetis, mektubun bir uyarı değil bilgilendirme olduğunu ve neden-sonuç ilişkisinin kurulmadığını açıkladı. Mektup ilacın kullanımını durdurmadı; Librela ABD, Avrupa Birliği ve İngiltere'de onaylı olmaya devam ediyor.</p>"),
            ("Librela'dan sonra nelere dikkat etmeli?",
             "<ol><li><strong>İlk günler:</strong> Köpeğinizin yürüyüşünü, dengesini ve iştahını gözlemleyin.</li>"
             "<li><strong>Su ve idrar:</strong> Su tüketiminde veya idrar sıklığında belirgin artış, ev içinde idrar kaçırma olursa not edin.</li>"
             "<li><strong>Acil durum:</strong> Nöbet, ani güçsüzlük veya kalkamama görürseniz hemen hekiminize başvurun.</li>"
             "<li><strong>Bildirim:</strong> Şüphelendiğiniz her etkiyi hekiminize iletin; hekim bunu ilgili kuruma ve üreticiye bildirebilir.</li>"
             "<li><strong>Kayıt:</strong> Her enjeksiyonun tarihini ve flakonun seri numarasını saklayın.</li></ol>"),
            ("Librela kimlerde kullanılmamalı?",
             "<p>Avrupa ürün bilgisine göre Librela 12 aydan küçük köpeklerde, damızlık köpeklerde ve gebe veya emziren dişilerde kullanılmaz. Ürün bilgisi ayrıca, ilacın etkin maddesine aşırı duyarlılığı olan köpeklerde kullanılmamasını belirtir. Hekiminiz köpeğinizin diğer hastalıklarını ve kullandığı ilaçları göz önünde bulundurarak karar verir.</p>"
             "<p>Librela'nın nasıl etki ettiği için <a href=\"librela-nedir.html\">Librela nedir?</a>, osteoartritin genel tedavisi için <a href=\"kopeklerde-osteoartrit-belirtileri-ve-tedavisi.html\">Köpeklerde osteoartrit</a> rehberimize bakabilirsiniz.</p>"),
            ("Librela'nın faydası riskinden fazla mı?",
             "<p>Avrupa İlaç Ajansı, İngiltere VMD ve ABD FDA, mevcut verilerle Librela'nın fayda-risk dengesini olumlu değerlendirmeye devam ediyor. Ancak bu genel bir değerlendirmedir. Sizin köpeğiniz için doğru kararı, ağrı düzeyini, diğer tedavi seçeneklerini ve köpeğin sağlık durumunu bilen veteriner hekiminiz verir.</p>"),
            ("Librela nereden bulunur?", _nereden("Librela", "librela", " 15 mg/ml ve 30 mg/ml ambalajlar için birkaç aylık ihtiyacınızı tek seferde ayırabiliriz. Ürün buzdolabında saklandığı için teslim alırken soğutucu çanta getirin.")),
        ],
        faqs=[
            ("Librela yan etkileri ne kadar sürer?", "Bildirilen etkilerin süresi köpekten köpeğe değişir. Herhangi bir belirti görürseniz bir sonraki dozdan önce hekiminize danışın; hekim tedaviyi sürdürme kararını buna göre verir."),
            ("Librela böbreklere zarar verir mi?", "Librela bir antikordur ve vücutta protein gibi yıkılır; böbrek veya karaciğer üzerinden atılmaz. Bu nedenle NSAİİ'lerin kullanılamadığı bazı köpeklerde tercih edilir. Yine de çok su içme ve idrar kaçırma bildirimleri olduğu için bu belirtileri hekiminize iletin."),
            ("Librela'yı bırakınca ne olur?", "Librela'nın etkisi yaklaşık bir ay sürer. Bırakıldığında ağrı genellikle birkaç hafta içinde geri döner. Tedaviyi değiştirmeden önce hekiminizle alternatifleri konuşun."),
            ("Librela kedilerde kullanılır mı?", "Hayır. Kediler için aynı sınıftan, kediye özgü bir antikor olan Solensia kullanılır. Ayrıntılar için Solensia nedir rehberimize bakabilirsiniz."),
        ],
        sources=[
            ("FDA – Dear Veterinarian Letter: adverse events reported in dogs treated with Librela (Aralık 2024)", "https://www.fda.gov/animal-veterinary/product-safety-information/dear-veterinarian-letter-notifying-veterinarians-about-adverse-events-reported-dogs-treated-librela"),
            ("UK VMD – Results of in-depth assessment of selected adverse events for Librela", "https://www.gov.uk/government/publications/in-depth-assessment-of-selected-adverse-events-for-librela-solution-for-injection-for-dogs/results-of-in-depth-assessment-of-selected-adverse-events-for-librela-solution-for-injection-for-dogs"),
            ("UK VMD – Regulator completes in-depth assessment of osteoarthritis pain relief injections for dogs", "https://www.gov.uk/government/news/regulator-completes-in-depth-assessment-of-osteoarthritis-pain-relief-injections-for-dogs"),
            ("UK VMD – Librela ürün bilgisinde yer alan önemli güvenlik bilgileri", "https://www.gov.uk/government/publications/in-depth-assessment-of-selected-adverse-events-for-librela-solution-for-injection-for-dogs/important-safety-information-listed-in-the-product-information-for-librela"),
            ("Zoetis – Statement on the Safety of Librela (2024)", "https://news.zoetis.com/press-releases/press-release-details/2024/Zoetis-Statement-on-the-Safety-of-Librela/"),
            ("EMA – Librela, Avrupa Kamu Değerlendirme Raporu (EPAR)", "https://www.ema.europa.eu/en/medicines/veterinary/EPAR/librela"),
        ],
        products=["librela", "solensia"],
    ),

    # ------------------------------------------------------------------ Kıbrıs leishmania verileri (paylaşılabilir)
    dict(
        slug="kibrista-leishmaniasis-yayginligi",
        title="Kıbrıs'ta Köpek Leishmaniasis'i: Yaygınlık Verileri ve Korunma",
        seo_title="Kıbrıs'ta Köpek Leishmaniasis Yaygınlığı",
        desc="Kıbrıs'ta köpeklerde leishmaniasis ne kadar yaygın? Kuzey ve Güney Kıbrıs çalışmaları, Türkiye ile karşılaştırma ve korunma önerileri.",
        date="2026-12-11", updated="2026-12-11", cat="Antiparaziter",
        summary="Kıbrıs'ta yapılan çalışmalar köpeklerde leishmaniasis antikor pozitifliğini %1,9 ile %14,9 arasında buluyor. Adanın güneyinde yapılan ve 2010'da yayımlanan geniş bir taramada oran %14,9'du; bu, 10 yıl öncesine göre 9 kat artış demekti. Kuzey Kıbrıs'ta 2016'da test edilen 281 köpeğin %3,55'i pozitifti. Adadaki köpeklerde hastalığın etkeni Leishmania infantum, ana taşıyıcısı Phlebotomus tobbi tatarcığıdır.",
        sections=[
            ("Kıbrıs'ta köpek leishmaniasis'i ne kadar yaygın?",
             "<p>Kıbrıs'ta köpeklerde leishmaniasis yaygınlığı, çalışmanın yapıldığı yıla, bölgeye ve kullanılan teste göre %1,9 ile %14,9 arasında değişiyor. En yüksek oran, adanın güneyinde yapılan ve 10 yıl öncesine göre 9 kat artış gösteren taramadan geliyor. Kuzey Kıbrıs'taki çalışmalar daha düşük oranlar bildiriyor.</p>"
             "<table><thead><tr><th>Bölge ve yıl</th><th>Bulgu</th><th>Kaynak</th></tr></thead><tbody>"
             "<tr><td>Güney Kıbrıs (2010'da yayımlandı)</td><td>Köpeklerde antikor pozitifliği %14,9; 10 yıl öncesine göre 9 kat artış</td><td>Mazeris ve ark., American Journal of Tropical Medicine and Hygiene, 2010</td></tr>"
             "<tr><td>Kuzey Kıbrıs, 2016</td><td>281 köpeğin 10'u (%3,55) pozitif; bunların 4'ünde belirti var</td><td>Türkiye Parazitoloji Dergisi, 2016</td></tr>"
             "<tr><td>Kuzey Kıbrıs, çalışmalar arası</td><td>%1,9–13,2</td><td>Kıbrıs protozoon hastalıkları derlemesi, 2020</td></tr>"
             "</tbody></table>"
             "<p>Bu oranlar farklı yöntemlerle ölçüldüğü için birebir karşılaştırılamaz. Ortak sonuç şudur: leishmaniasis Kıbrıs'ın her iki tarafında da köpekler için kalıcı bir risktir.</p>"),
            ("Türkiye ile karşılaştırınca durum ne?",
             "<p>Türkiye'de yapılan çalışmalarda köpeklerde antikor pozitifliği %2,5 ile %46 arasında değişiyor ve ortalama yaklaşık %15,8 olarak bildiriliyor. Muğla'da test edilen 131 köpeğin %37,4'ü pozitif bulunurken İstanbul'da sahipli köpeklerde oran %1,06'ydı.</p>"
             "<p>Kıbrıs'taki oranlar Türkiye'nin Ege ve Akdeniz kıyılarındaki yüksek riskli bölgelere göre genellikle daha düşük, ama iç ve kuzey bölgelerine göre benzer veya daha yüksek. Kıbrıs'a köpeğiyle gelen ya da Türkiye'nin kıyı bölgelerinde yaşayan sahipler için korunma önlemleri aynıdır. Türkiye verilerinin ayrıntısı <a href=\"kopeklerde-leishmaniasis.html\">Köpeklerde leishmaniasis</a> rehberimizde.</p>"),
            ("Kıbrıs'ta hastalığı hangi tatarcık taşıyor?",
             "<p>Güney Kıbrıs çalışmasında köpeklerden elde edilen 62 Leishmania örneğinin %98,4'ü Akdeniz'de en yaygın tür olan L. infantum MON-1 çıktı. Köpeklere hastalığı taşıyan tatarcık türü Phlebotomus tobbi olarak belirlendi. Aynı çalışmada P. galilaeus ve P. papatasi de sık yakalanan türler arasındaydı.</p>"
             "<p>Araştırmacılar Kıbrıs'ı “Kıbrıs paradoksu” olarak tanımladı. Köpeklerde L. infantum yaygınken, insan vakaları farklı bir türden, L. donovani'den kaynaklanıyordu. Yani adada iki ayrı bulaşma döngüsü paralel işliyor gibi görünüyor.</p>"),
            ("Kıbrıs'ta tatarcık sezonu ne zaman?",
             "<p>Akdeniz ikliminde tatarcıklar genellikle ilkbahar sonundan sonbahara kadar aktiftir ve en çok alacakaranlıkta ve gece ısırır. Kıbrıs'ın uzun ve sıcak yazı bu sezonu uzatır. Korunma önlemlerinin sezon başlamadan önce başlatılması ve sezon bitene kadar aksatılmaması önerilir.</p>"),
            ("Kıbrıs'ta köpeğimi leishmaniasis'ten nasıl korurum?",
             "<ol><li><strong>Kovucu tasma veya damla:</strong> Hekiminizin önereceği tatarcık kovucu ürünü sezon boyunca kullanın.</li>"
             "<li><strong>Akşam içeride:</strong> Gün batımından gün doğumuna kadar köpeğinizi mümkünse içeride tutun.</li>"
             "<li><strong>Sineklik:</strong> Köpeğin yattığı alanda ince gözlü sineklik kullanın.</li>"
             "<li><strong>Yıllık test:</strong> Sezon bittikten sonra yılda bir kez tarama testi yaptırın.</li>"
             "<li><strong>Aşı:</strong> Uygun köpeklerde aşı ek koruma sağlar ama kovucuların yerine geçmez.</li></ol>"
             "<p>Korunma ve aşı hakkında ayrıntılar için Animare Veteriner Kliniği'nin <a href=\"https://animare.vet/tr/blog/kopeklerde-leishmaniasis/\" rel=\"noopener\">köpeklerde leishmaniasis rehberine</a> bakabilirsiniz.</p>"),
            ("Kıbrıs'a köpeğimle geliyorum, risk var mı?",
             "<p>Evet. Kısa süreli ziyaretlerde bile, özellikle yaz aylarında tatarcık ısırığı riski vardır. Yolculuktan önce hekiminize danışıp kovucu bir ürünü gelmeden başlatmanız önerilir. Döndükten sonraki aylarda tüy dökülmesi, deri yaraları veya kilo kaybı görürseniz hekiminize Kıbrıs'ta bulunduğunuzu söyleyin.</p>"),
            ("Leishmania ilacı Kıbrıs'ta nereden bulunur?", _nereden("Milteforan", "milteforan", " Tedavide kullanılan diğer ilaçlar için <a href=\"leishmania-tedavisinde-kullanilan-ilaclar.html\">leishmania tedavisinde kullanılan ilaçlar</a> yazımıza bakabilirsiniz.")),
        ],
        faqs=[
            ("Kıbrıs'ta leishmaniasis yaygın mı?", "Evet, leishmaniasis Kıbrıs'ta endemiktir. Çalışmalar köpeklerde antikor pozitifliğini %1,9 ile %14,9 arasında buluyor. Adanın her iki tarafında da korunma önlemleri öneriliyor."),
            ("Kıbrıs'ta leishmaniasis insanlara bulaşır mı?", "Leishmaniasis zoonotik bir hastalıktır ve insana da tatarcık ısırığıyla bulaşır; köpekle normal temas bulaş yolu değildir. Kıbrıs'ta bildirilen insan vakaları köpeklerdekinden farklı bir türden (L. donovani) kaynaklanmıştır."),
            ("Kıbrıs'ta hangi aylarda dikkat etmeliyim?", "Tatarcıklar genellikle ilkbahar sonundan sonbahara kadar aktiftir. Korunmayı sezon başlamadan önce başlatıp sezon bitene kadar sürdürün."),
        ],
        sources=[
            ("Mazeris A ve ark. Leishmaniases and the Cyprus Paradox (American Journal of Tropical Medicine and Hygiene, 2010)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2829906/"),
            ("Seroprevalence of Canine Leishmaniasis in Northern Cyprus (Türkiye Parazitoloji Dergisi, 2016)", "https://turkiyeparazitolderg.org/article/10.5152/tpd.2016.4807.pdf"),
            ("The Current Status of Protozoan Parasitic Diseases in Cyprus (Environmental Sciences Proceedings, 2020)", "https://doi.org/10.3390/environsciproc2020002061"),
            ("Muğla Yöresinde Köpek Visseral Leishmaniasis'in Moleküler ve Serolojik Prevalansı (Türkiye Parazitoloji Dergisi)", "https://turkiyeparazitolderg.org/tr/makaleler/mugla-yoresinde-kopek-visseral-leishmaniasisin-molekuler-ve-serolojik-prevalansi/doi/tpd.galenos.2020.7010"),
            ("İstanbul İlinde Sahipli Köpeklerde Leishmania Hastalığının Seroprevalansı (CÜSBED)", "http://cusbed.cumhuriyet.edu.tr/en/pub/article/1288702"),
            ("LeishVet – Directions for the diagnosis, clinical staging, treatment and prevention of canine leishmaniosis", "https://www.leishvet.org/canine-leishmaniosis-directions/"),
        ],
        products=["milteforan"],
    ),
]
