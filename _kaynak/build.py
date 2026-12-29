# -*- coding: utf-8 -*-
"""Avrupa İlaç statik site üreticisi. Çıktı: proje kök dizini
Kullanım: npm run build  (sayfaları üretir + CSS derler)"""
import json, os, re, html
from urllib.parse import quote
from blog_yazilari import POSTS
from blog_ilac_rehberleri import ILAC_POSTS

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # proje kökü
SITE = "https://avrupailac.animare.vet"
BRAND = "Avrupa İlaç"
OG_IMAGE = "assets/img/og-animare.jpg"  # sosyal paylaşım görseli; _kaynak/og_gorsel.py üretir


def brand_lockup(r, light=False):
    """Animare logosu + altında, logo genişliğine yayılmış 'AVRUPA İLAÇ' (orijinal logodaki
    'VETERINARY CLINIC' satırı gibi)."""
    img = "animare-logo-light.png" if light else "animare-logo.png"
    color = "text-white/85" if light else "text-[#242527]"
    letters = "".join('<span class="w-1.5"></span>' if ch == " " else f"<span>{ch}</span>"
                      for ch in BRAND.upper())
    return (f'<span class="inline-flex flex-col gap-1 leading-none">'
            f'<picture class="block"><source srcset="{r}assets/img/{img[:-4]}.webp" type="image/webp">'
            f'<img src="{r}assets/img/{img}" alt="Animare {BRAND}" width="175" height="32" class="h-7 sm:h-8 w-auto"></picture>'
            f'<span class="flex justify-between font-sans text-[10px] sm:text-[11px] font-semibold {color}" aria-hidden="true">{letters}</span>'
            f'</span>')
GTM_ID = "GTM-N29FR2BD"     # Google Tag Manager kapsayıcısı (GA4 etiketi GTM panelinden bağlanır)
WA = "905338449192"          # WhatsApp numarası (ülke kodu ile, + ve boşluk olmadan)
PHONE = "+90 533 844 91 92"
EMAIL = "info@animare.vet"
ADDRESS = "ŞHT Hüseyin Amca Cad. Mar 101 Dük: 1, Gönyeli / Lefkoşa, Kuzey Kıbrıs (KKTC)"
MAPS = "https://www.google.com/maps/search/?api=1&query=" + quote(ADDRESS)
TODAY = "2026-12-11"
HUB = "turkiyede-bulunmayan-veteriner-ilaclari.html"  # Sütun 1 merkez sayfası


def wa_link(text):
    return f"https://wa.me/{WA}?text={quote(text)}"


def esc(s):
    return html.escape(s, quote=True)

# --------------------------------------------------------------------------- data
# Ürünler VETCO listesindeki sırayla. Fiyat bilgisi sitede gösterilmez (WhatsApp'tan sorulur).
# img: assets/img/urun/ altındaki gerçek ürün görseli; yoksa {slug}.svg otomatik çizilir.
# img_note: görsel ürünle birebir aynı ambalajı göstermiyorsa ziyaretçiye gösterilen not.

def _p(slug, name, cat, species, form, size, active, maker, short, desc, uses, img=None, img_note=None):
    return dict(slug=slug, name=name, cat=cat, species=species, form=form, size=size, active=active, maker=maker,
                short=short, desc=desc, uses=uses, img=img, img_note=img_note)

_PALLADIA_DESC = ["Palladia, etken madde olarak toseranib fosfat içeren oral bir tirozin kinaz inhibitörüdür. Tümör büyümesi ve damarlanmasında rol oynayan reseptörleri (KIT, VEGFR, PDGFR) bloke eder.",
                  "Köpeklerde rezeke edilemeyen, rekürrent Patnaik derece II veya III kutanöz mast hücreli tümörlerin tedavisinde kullanılır. 10, 15 ve 50 mg tablet seçenekleri vücut ağırlığına göre dozlamayı kolaylaştırır. Antineoplastik bir ilaç olduğundan tabletler bölünmemeli, eldivenle tutulmalıdır."]
_PALLADIA_USES = ["Rekürrent kutanöz mast hücreli tümörler", "Patnaik derece II ve III tümörler", "Ağızdan verilen film kaplı tablet"]
_LIBRELA_DESC = ["Librela, köpek tipi bir monoklonal antikor olan bedinvetmab içerir. Ağrı iletiminde önemli rol oynayan sinir büyüme faktörüne (NGF) bağlanarak osteoartrit ağrısını azaltır.",
                 "Ayda bir kez deri altına uygulanır. Farklı güçleri (5, 10, 15, 20 ve 30 mg) köpeğin vücut ağırlığına göre seçilir. Buzdolabında (2–8 °C) saklanır."]
_LIBRELA_USES = ["Osteoartrite bağlı ağrının giderilmesi", "Ayda bir deri altı uygulama", "NGF hedefli monoklonal antikor"]
_VETORYL_DESC = ["Vetoryl, adrenal bezde kortizol üretimini azaltan trilostan içerir.",
                 "Köpeklerde hipofiz kaynaklı ve adrenal kaynaklı hiperadrenokortisizmin (Cushing sendromu) tedavisinde kullanılır. Tedavi süresince düzenli veteriner hekim kontrolü ve ACTH stimülasyon testleri önerilir."]
_VETORYL_USES = ["Hipofiz kaynaklı hiperadrenokortisizm", "Adrenal kaynaklı hiperadrenokortisizm", "Yemekle verilen sert kapsül"]
_SUPRELORIN_DESC = "Suprelorin, bir GnRH agonisti olan deslorelin içeren, deri altına yerleştirilen yavaş salımlı bir implanttır. Testosteron düzeyini düşürerek geri dönüşümlü (kimyasal) kısırlaştırma sağlar."
_MILTEFORAN_DESC = ["Milteforan, Leishmania parazitlerine karşı etkili olan miltefosin içerir.",
                    "Köpeklerde leishmaniasisin tedavisinde kullanılır. Yemekle birlikte ağızdan verilir; ambalajda doz şırıngası bulunur. 60 ml ve 90 ml ambalajlar, vücut ağırlığına göre tedavi süresince yeterli miktarı sağlamak için seçilir."]
_MILTEFORAN_USES = ["Köpeklerde leishmaniasis tedavisi", "Yemeğe eklenen oral solüsyon", "Ambalajla gelen doz şırıngası"]
_MEGADERM_USES = ["Deri bariyer fonksiyonuna destek", "Aşırı tüy dökülmesinde destek", "Parlak ve sağlıklı tüy", "Mamaya eklenen pratik tek dozluk poşet"]
_MEGADERM_ACTIVE = "Omega-6 ve omega-3 yağ asitleri, E vitamini, B grubu vitaminleri, çinko"

_CYCLAVANCE_DESC = ["Cyclavance, etken madde olarak siklosporin içeren seçici bir immünosupresiftir. T lenfositlerinde kalsinörin enzimini inhibe ederek başta IL-2 olmak üzere sitokin üretimini azaltır; alerjik reaksiyonda rol oynayan eozinofil ve mast hücrelerinin etkinliğini de baskılar.",
                    "Köpeklerde atopik dermatitin kronik belirtilerinin tedavisinde, kedilerde kronik alerjik dermatitin semptomatik tedavisinde kullanılır. Klinik yanıt genellikle 4–8 hafta içinde alınır; belirtiler kontrol altına alındığında veteriner hekim uygulama sıklığını azaltabilir.",
                    "Ambalajdaki ağız şırıngasıyla doğrudan ağza verilir. Köpeklerde yemekten en az 2 saat önce veya sonra uygulanır; kedilerde az miktarda mamaya da karıştırılabilir. Buzdolabına konulmaz; açıldıktan sonra 25 °C'nin üzerinde saklanmaz.",
                    "6 aydan küçük veya 2 kg'ın altındaki köpeklerde, FeLV veya FIV ile enfekte kedilerde ve kötü huylu tümör öyküsü olan hayvanlarda kullanılmaz. Aşı zamanlaması tedaviye göre planlanmalıdır; hayvanınızın Cyclavance kullandığını aşı öncesinde veteriner hekiminize bildirin."]
_CYCLAVANCE_USES = ["Köpeklerde kronik atopik dermatit", "Kedilerde kronik alerjik dermatit", "Ağız şırıngasıyla verilen oral çözelti"]
_CYCLAVANCE_SHORT = "Köpeklerde atopik dermatitin, kedilerde kronik alerjik dermatitin tedavisinde kullanılan siklosporin oral çözeltisi."

PRODUCTS = [
    _p("isoflutek-izofluran", "Isoflutek (İzofluran)", "Anestezi", "Köpek, kedi ve diğer hayvan türleri",
       "İnhalasyon anesteziği (sıvı)", "250 ml", "İzofluran (1000 mg/g)", "Karizoo",
       "Genel anestezinin başlatılması ve sürdürülmesi için kullanılan inhalasyon anesteziği.",
       ["İzofluran, halojenli eter grubundan bir inhalasyon anesteziğidir. Kalibre edilmiş bir vaporizatör aracılığıyla oksijen veya oksijen/azot protoksit karışımıyla verilir.",
        "Hızlı indüksiyon ve hızlı derlenme özelliği nedeniyle küçük ve büyük hayvan kliniklerinde yaygın olarak kullanılır."],
       ["Genel anestezinin indüksiyonu", "Genel anestezinin idamesi", "Vaporizatör ile kontrollü uygulama"], img="isoflutek-izofluran-250-ml.jpg"),
    _p("propalin", "Propalin Şurup", "Üroloji", "Köpek (dişi)", "Oral şurup", "100 ml",
       "Fenilpropanolamin (50 mg/ml)", "Vetoquinol",
       "Dişi köpeklerde üretral sfinkter yetersizliğine bağlı idrar kaçırmanın tedavisinde kullanılan oral şurup.",
       ["Propalin, etken madde olarak fenilpropanolamin içerir. Fenilpropanolamin, üretral sfinkter tonusunu artırarak idrar tutmaya yardımcı olan sempatomimetik bir ajandır.",
        "Özellikle kısırlaştırma sonrası dişi köpeklerde görülen idrar kaçırma sorununda kullanılır. Şurup formu, yemeğe eklenerek kolayca verilebilir."],
       ["Üretral sfinkter yetersizliğine bağlı idrar kaçırma", "Yemekle verilebilen şurup formu", "Şırınga ile kolay dozlama"],
       img="propalin-100-ml.jpg"),
    _p("easotic", "Easotic Kulak Damlası", "Dermatoloji ve Kulak", "Köpek", "Kulak damlası (süspansiyon)", "10 ml",
       "Hidrokortizon aseponat, mikonazol nitrat, gentamisin sülfat", "Virbac",
       "Köpeklerde dış kulak iltihabının (otitis eksterna) tedavisinde kullanılan kombine kulak süspansiyonu.",
       ["Easotic; bir kortikosteroid (hidrokortizon aseponat), bir antifungal (mikonazol) ve bir antibiyotik (gentamisin) içeren kombine bir kulak preparatıdır.",
        "Gentamisine duyarlı bakteriler ve Malassezia pachydermatis mayası ile ilişkili akut ve rekürrent dış kulak iltihabında kullanılır. Dozaj pompası sayesinde uygulama pratiktir."],
       ["Akut otitis eksterna", "Rekürrent otitis eksternanın alevlenmesi", "Kulak kanalına uygulanan dozaj pompası"],
       img="easotic-10-ml.jpg"),
    _p("megaderm", "Megaderm 4 ml", "Dermatoloji ve Kulak", "Kedi ve 10 kg altı köpek",
       "Oral solüsyon (tek dozluk poşet)", "28 × 4 ml", _MEGADERM_ACTIVE, "Virbac",
       "Deri bariyerini ve tüy sağlığını destekleyen, omega-3 ve omega-6 içeren tamamlayıcı yem.",
       ["Megaderm; dermatozlarda ve aşırı tüy dökülmesinde deri fonksiyonlarını desteklemek amacıyla formüle edilmiş tamamlayıcı bir yemdir. Esansiyel yağ asitlerini vitamin ve çinko ile bir arada sunar.",
        "4 ml'lik tek dozluk poşetler kediler ve 10 kg'a kadar köpekler için uygundur; mamanın üzerine dökülerek verilir."],
       _MEGADERM_USES, img="megaderm.jpg"),
    _p("megaderm", "Megaderm 8 ml", "Dermatoloji ve Kulak", "10 kg üzeri köpek",
       "Oral solüsyon (tek dozluk poşet)", "28 × 8 ml", _MEGADERM_ACTIVE, "Virbac",
       "Büyük köpekler için deri bariyerini ve tüy sağlığını destekleyen, omega-3 ve omega-6 içeren tamamlayıcı yem.",
       ["Megaderm; dermatozlarda ve aşırı tüy dökülmesinde deri fonksiyonlarını desteklemek amacıyla formüle edilmiş tamamlayıcı bir yemdir. Esansiyel yağ asitlerini vitamin ve çinko ile bir arada sunar.",
        "8 ml'lik tek dozluk poşetler 10 kg üzeri köpekler için uygundur; günlük miktar vücut ağırlığına göre ayarlanır ve mamanın üzerine dökülerek verilir."],
       _MEGADERM_USES, img="megaderm.jpg", img_note="Görsel 4 ml ambalajı göstermektedir; 8 ml ambalaj aynı seridendir."),
    _p("virbagen-omega", "Virbagen Omega", "Antiviral ve Bağışıklık", "Köpek, kedi",
       "Enjeksiyonluk liyofilizat + çözücü", "1 doz", "Rekombinant kedi interferonu omega", "Virbac",
       "Köpeklerde parvovirüs enfeksiyonunda ve kedilerde FeLV/FIV enfeksiyonlarında kullanılan rekombinant interferon.",
       ["Virbagen Omega, rekombinant kedi interferonu omega içeren bir immünomodülatördür. Liyofilize toz ve çözücü olarak sunulur, uygulama öncesi sulandırılır.",
        "Köpeklerde parvovirüs enfeksiyonuna bağlı klinik bulguların ve ölüm oranının azaltılmasında; kedilerde FeLV ve/veya FIV ile enfekte hayvanlarda klinik tablonun iyileştirilmesinde kullanılır. Buzdolabında (2–8 °C) saklanır."],
       ["Köpeklerde parvovirüs enteriti", "Kedilerde FeLV / FIV enfeksiyonu", "İmmünomodülatör etki"], img="virbagen-omega.jpg", img_note="Görseldeki ambalaj adedi farklı olabilir."),
    _p("cerenia", "Cerenia Enjeksiyonluk Çözelti", "Gastroenteroloji ve Karaciğer", "Köpek, kedi",
       "Enjeksiyonluk çözelti", "20 ml", "Maropitant (10 mg/ml)", "Zoetis",
       "Köpek ve kedilerde kusmanın önlenmesi ve tedavisinde kullanılan NK1 reseptör antagonisti.",
       ["Cerenia, etken madde olarak maropitant içerir. Maropitant, kusma refleksinde rol oynayan P maddesinin NK1 reseptörlerine bağlanmasını engelleyerek hem merkezi hem periferik kaynaklı kusmayı önler.",
        "Gastroenterit gibi durumlarda kusmanın tedavisinde, kemoterapiye bağlı kusmanın ve ameliyat öncesi/sonrası kusmanın önlenmesinde kullanılır."],
       ["Kusmanın tedavisi ve önlenmesi", "Kemoterapiye bağlı kusma", "Ameliyat öncesi/sonrası bulantı ve kusma", "Deri altı veya damar içi uygulama"],
       img="cerenia-20-ml.jpg"),
    _p("solensia", "Solensia 7 mg/ml", "Ağrı ve Osteoartrit", "Kedi", "Enjeksiyonluk çözelti", "1 × 1 ml",
       "Frunevetmab (7 mg/ml)", "Zoetis",
       "Kedilerde osteoartrite bağlı ağrının giderilmesi için ayda bir uygulanan monoklonal antikor.",
       ["Solensia, kedi tipi bir monoklonal antikor olan frunevetmab içerir. Ağrı iletiminde önemli rol oynayan sinir büyüme faktörüne (NGF) bağlanarak ağrı sinyallerini azaltır.",
        "Ayda bir kez deri altına uygulanır ve kedilerde hareketliliğin ve yaşam kalitesinin artmasına katkı sağlar. Buzdolabında (2–8 °C) saklanır."],
       ["Osteoartrite bağlı ağrı", "Ayda bir deri altı uygulama", "NGF hedefli monoklonal antikor"],
       img="solensia-7-mg-ml.jpg", img_note="Görseldeki ambalaj adedi farklı olabilir."),
    _p("cytopoint", "Cytopoint 40 mg", "Dermatoloji ve Kulak", "Köpek", "Enjeksiyonluk çözelti", "2 × 1 ml (2 doz)",
       "Lokivetmab (40 mg/ml)", "Zoetis",
       "Köpeklerde alerjik ve atopik dermatite bağlı kaşıntıyı kontrol eden monoklonal antikor.",
       ["Cytopoint, köpek tipi bir monoklonal antikor olan lokivetmab içerir. Kaşıntı sinyalinde anahtar rol oynayan interlökin-31'i (IL-31) nötralize eder.",
        "Tek bir deri altı enjeksiyonun etkisi genellikle 4–8 hafta sürer. 40 mg'lık flakon, vücut ağırlığına göre belirlenen kilo aralığındaki köpeklerde kullanılır. Buzdolabında (2–8 °C) saklanır."],
       ["Atopik dermatite bağlı kaşıntı", "Alerjik dermatite bağlı kaşıntı", "Uzun etkili deri altı enjeksiyon"],
       img="cytopoint-40-mg.jpg"),
    _p("stelfonta", "Stelfonta 1 mg/ml", "Onkoloji", "Köpek", "Tümör içi enjeksiyonluk çözelti", "1 flakon",
       "Tigilanol tiglat (1 mg/ml)", "Virbac",
       "Köpeklerde mast hücreli tümörlerin, tümör içine enjeksiyonla tedavisinde kullanılan ilaç.",
       ["Stelfonta, tigilanol tiglat içeren ve doğrudan tümörün içine uygulanan bir antineoplastik ilaçtır. Tümör dokusunda lokal yıkıma yol açarak tümörün ortadan kalkmasını ve ardından yaranın iyileşmesini sağlar.",
        "Metastaz yapmamış, rezeke edilemeyen kutanöz mast hücreli tümörler ile dirsek/diz eklemi ve altındaki deri altı mast hücreli tümörlerin tedavisinde kullanılır. Buzdolabında (2–8 °C) saklanır."],
       ["Kutanöz mast hücreli tümör", "Ekstremite alt bölgesindeki deri altı mast hücreli tümör", "Cerrahi gerektirmeyen tümör içi uygulama"],
       img="stelfonta.jpg"),
    _p("palladia", "Palladia 10 mg", "Onkoloji", "Köpek", "Film kaplı tablet", "20 tablet",
       "Toseranib fosfat (10 mg)", "Zoetis",
       "Köpeklerde rekürrent mast hücreli tümörlerin tedavisinde kullanılan tirozin kinaz inhibitörü.",
       _PALLADIA_DESC, _PALLADIA_USES, img="palladia.jpg", img_note="Görselde 15 mg ambalaj (30 tablet) gösterilmektedir."),
    _p("palladia", "Palladia 15 mg", "Onkoloji", "Köpek", "Film kaplı tablet", "20 tablet",
       "Toseranib fosfat (15 mg)", "Zoetis",
       "Köpeklerde rekürrent mast hücreli tümörlerin tedavisinde kullanılan tirozin kinaz inhibitörü.",
       _PALLADIA_DESC, _PALLADIA_USES, img="palladia.jpg", img_note="Görseldeki ambalaj adedi (30 tablet) farklı olabilir."),
    _p("palladia", "Palladia 50 mg", "Onkoloji", "Köpek", "Film kaplı tablet", "20 tablet",
       "Toseranib fosfat (50 mg)", "Zoetis",
       "Köpeklerde rekürrent mast hücreli tümörlerin tedavisinde kullanılan tirozin kinaz inhibitörü.",
       _PALLADIA_DESC, _PALLADIA_USES, img="palladia.jpg", img_note="Görselde 15 mg ambalaj (30 tablet) gösterilmektedir."),
    _p("librela", "Librela 15 mg/ml", "Ağrı ve Osteoartrit", "Köpek", "Enjeksiyonluk çözelti", "2 × 1 ml (2 doz)",
       "Bedinvetmab (15 mg/ml)", "Zoetis",
       "Köpeklerde osteoartrite bağlı ağrının giderilmesi için ayda bir uygulanan monoklonal antikor.",
       _LIBRELA_DESC, _LIBRELA_USES, img="librela.jpg", img_note="Görselde farklı dozlar bir arada gösterilmektedir."),
    _p("librela", "Librela 30 mg/ml", "Ağrı ve Osteoartrit", "Köpek", "Enjeksiyonluk çözelti", "2 × 1 ml (2 doz)",
       "Bedinvetmab (30 mg/ml)", "Zoetis",
       "Büyük köpeklerde osteoartrite bağlı ağrının giderilmesi için ayda bir uygulanan monoklonal antikor.",
       _LIBRELA_DESC, _LIBRELA_USES, img="librela.jpg", img_note="Görselde farklı dozlar bir arada gösterilmektedir."),
    _p("vetoryl", "Vetoryl 10 mg", "Endokrin ve Üreme", "Köpek", "Sert kapsül", "30 kapsül",
       "Trilostan (10 mg)", "Dechra",
       "Köpeklerde Cushing sendromunun (hiperadrenokortisizm) tedavisinde kullanılan trilostan.",
       _VETORYL_DESC, _VETORYL_USES, img="vetoryl.jpg", img_note="Görselde 5 mg ambalaj gösterilmektedir; diğer dozların ambalajı aynı seridendir."),
    _p("vetoryl", "Vetoryl 30 mg", "Endokrin ve Üreme", "Köpek", "Sert kapsül", "30 kapsül",
       "Trilostan (30 mg)", "Dechra",
       "Köpeklerde Cushing sendromunun (hiperadrenokortisizm) tedavisinde kullanılan trilostan.",
       _VETORYL_DESC, _VETORYL_USES, img="vetoryl.jpg", img_note="Görselde 5 mg ambalaj gösterilmektedir; diğer dozların ambalajı aynı seridendir."),
    _p("suprelorin", "Suprelorin 4,7 mg", "Endokrin ve Üreme", "Erkek köpek", "Deri altı implant", "2 implant",
       "Deslorelin (4,7 mg)", "Virbac",
       "Erkek köpeklerde en az 6 ay süren geçici kısırlık sağlayan deslorelin implantı.",
       [_SUPRELORIN_DESC, "4,7 mg implant, sağlıklı ve kısırlaştırılmamış erkek köpeklerde en az 6 ay süreyle geçici kısırlık oluşturmak amacıyla kullanılır. Etkinin geri dönüşümlü olması, cerrahi kısırlaştırmaya alternatif sunar."],
       ["Geri dönüşümlü kimyasal kısırlaştırma", "En az 6 ay etki süresi", "Önceden yüklü implant aplikatörü"], img="suprelorin-4-7-mg-2-implant.jpg"),
    _p("suprelorin", "Suprelorin 9,4 mg", "Endokrin ve Üreme", "Erkek köpek, erkek gelincik", "Deri altı implant", "2 implant",
       "Deslorelin (9,4 mg)", "Virbac",
       "Erkek köpeklerde en az 12 ay süren geçici kısırlık sağlayan deslorelin implantı.",
       [_SUPRELORIN_DESC, "9,4 mg implant, sağlıklı ve kısırlaştırılmamış erkek köpeklerde en az 12 ay süreyle geçici kısırlık oluşturmak amacıyla kullanılır; erkek gelinciklerde de kullanım endikasyonu bulunur."],
       ["Geri dönüşümlü kimyasal kısırlaştırma", "En az 12 ay etki süresi", "Önceden yüklü implant aplikatörü"], img="suprelorin-4-7-mg-2-implant.jpg", img_note="Görselde 4,7 mg ambalaj gösterilmektedir."),
    _p("ornipural", "Ornipural", "Gastroenteroloji ve Karaciğer", "Köpek, kedi, at, sığır, koyun, keçi, domuz",
       "Enjeksiyonluk çözelti", "100 ml", "Betain, arjinin, ornitin, sitrülin, sorbitol", "Vetoquinol",
       "Karaciğer ve sindirim fonksiyonlarını destekleyen hepatoprotektif enjeksiyonluk çözelti.",
       ["Ornipural; betain, arjinin, ornitin, sitrülin ve sorbitol içeren hepatoprotektif ve lipotropik bir preparattır.",
        "Karaciğer yetmezliği, sindirim bozuklukları ve iştahsızlık gibi durumlarda karaciğer fonksiyonlarını ve sindirimi desteklemek amacıyla kullanılır."],
       ["Karaciğer fonksiyonlarına destek", "Sindirim bozukluklarında destek", "Çok türde kullanım"], img="ornipural-100-ml.jpg"),
    _p("atopica-kedi", "Atopica Kedi Oral Solüsyon", "Dermatoloji ve Kulak", "Kedi", "Oral solüsyon", "5 ml",
       "Siklosporin (100 mg/ml)", "Elanco",
       "Kedilerde kronik alerjik dermatitin semptomatik tedavisinde kullanılan siklosporin oral solüsyonu.",
       ["Atopica, bağışıklık yanıtını düzenleyen bir kalsinörin inhibitörü olan siklosporin içerir.",
        "Kedilerde kronik alerjik dermatitin semptomatik tedavisinde kullanılır. Solüsyon, ambalajdaki şırınga ile ölçülerek yemeğe karıştırılır ya da doğrudan ağza verilir."],
       ["Kronik alerjik dermatit", "Kaşıntı ve deri lezyonlarının kontrolü", "Yemeğe karıştırılabilen oral solüsyon"], img="atopica-kedi-100-mg-ml-5-ml.jpg"),
    _p("cyclavance", "Cyclavance 100 mg/ml – 5 ml", "Dermatoloji ve Kulak", "Köpek, kedi", "Oral çözelti", "5 ml",
       "Siklosporin (100 mg/ml)", "Virbac",
       _CYCLAVANCE_SHORT, _CYCLAVANCE_DESC, _CYCLAVANCE_USES, img="cyclavance-100-mg-ml.jpg"),
    _p("cyclavance", "Cyclavance 100 mg/ml – 15 ml", "Dermatoloji ve Kulak", "Köpek", "Oral çözelti", "15 ml",
       "Siklosporin (100 mg/ml)", "Virbac",
       _CYCLAVANCE_SHORT, _CYCLAVANCE_DESC, _CYCLAVANCE_USES, img="cyclavance-100-mg-ml.jpg"),
    _p("milteforan", "Milteforan 20 mg/ml – 60 ml", "Antiparaziter", "Köpek", "Oral solüsyon", "60 ml",
       "Miltefosin (20 mg/ml)", "Virbac",
       "Köpeklerde leishmaniasis tedavisinde kullanılan oral miltefosin solüsyonu.",
       _MILTEFORAN_DESC, _MILTEFORAN_USES, img="milteforan-20-mg-ml-60-ml.jpg"),
    _p("milteforan", "Milteforan 20 mg/ml – 90 ml", "Antiparaziter", "Köpek", "Oral solüsyon", "90 ml",
       "Miltefosin (20 mg/ml)", "Virbac",
       "Büyük köpeklerde leishmaniasis tedavisinde kullanılan oral miltefosin solüsyonu.",
       _MILTEFORAN_DESC, _MILTEFORAN_USES, img="milteforan-20-mg-ml-90-ml.jpg"),
    _p("immiticide", "Immiticide 25 mg/ml", "Antiparaziter", "Köpek",
       "Enjeksiyonluk liyofilizat + çözücü", "5 × 2 ml", "Melarsomin dihidroklorür (25 mg/ml)", "Boehringer Ingelheim",
       "Köpeklerde erişkin kalp kurdu (Dirofilaria immitis) enfeksiyonunun tedavisinde kullanılan melarsomin.",
       ["Immiticide, erişkin Dirofilaria immitis (kalp kurdu) parazitlerine etkili, arsenik bazlı bir ilaç olan melarsomin içerir.",
        "Derin kas içi (lomber bölge) enjeksiyonla uygulanır. Tedavi protokolü hastanın klinik durumuna göre veteriner hekim tarafından planlanır ve tedavi süresince egzersiz kısıtlaması gerektirir."],
       ["Erişkin kalp kurdu tedavisi", "Derin kas içi enjeksiyon", "5 flakon toz + 5 flakon çözücü"],
       img="immiticide-25-mg-ml.jpg"),
]

# --- Varyantları birleştir: aynı slug'a sahip kayıtlar tek ürün sayfasında varyant olur (site mimarisi K1).
# Her varyant, sipariş kutusundaki seçicide görünür; sayfa düzeyindeki alanlar GROUP ile verilir.
GROUP = {
    "palladia": dict(name="Palladia", active="Toseranib fosfat (10, 15 veya 50 mg)", size="10 / 15 / 50 mg · 20 tablet",
                     img_note="Görselde 15 mg ambalaj (30 tablet) gösterilmektedir."),
    "librela": dict(name="Librela", active="Bedinvetmab (15 veya 30 mg/ml)", size="15 / 30 mg/ml · 2 × 1 ml",
                    img_note="Görselde farklı dozlar bir arada gösterilmektedir."),
    "vetoryl": dict(name="Vetoryl", active="Trilostan (10 veya 30 mg)", size="10 / 30 mg · 30 kapsül"),
    "suprelorin": dict(name="Suprelorin", active="Deslorelin (4,7 veya 9,4 mg)", size="4,7 / 9,4 mg · 2 implant",
                       species="Erkek köpek (9,4 mg: erkek gelincik de)",
                       short="Erkek köpeklerde 6 ay (4,7 mg) veya 12 ay (9,4 mg) süren geri dönüşümlü kısırlık sağlayan deslorelin implantı.",
                       desc=[_SUPRELORIN_DESC,
                             "4,7 mg implant en az 6 ay, 9,4 mg implant en az 12 ay süreyle geçici kısırlık oluşturmak amacıyla, sağlıklı ve kısırlaştırılmamış erkek köpeklerde kullanılır. 9,4 mg implantın erkek gelinciklerde de kullanım endikasyonu bulunur. Etkinin geri dönüşümlü olması, cerrahi kısırlaştırmaya alternatif sunar."],
                       uses=["Geri dönüşümlü kimyasal kısırlaştırma", "6 ay (4,7 mg) veya 12 ay (9,4 mg) etki süresi", "Önceden yüklü implant aplikatörü"],
                       img_note="Görselde 4,7 mg ambalaj gösterilmektedir."),
    "milteforan": dict(name="Milteforan 20 mg/ml", size="60 ml / 90 ml"),
    "cyclavance": dict(name="Cyclavance 100 mg/ml", species="Köpek, kedi (15 ml ambalaj: köpek)", size="5 ml / 15 ml"),
    "megaderm": dict(name="Megaderm", species="Kedi ve köpek", size="28 × 4 ml / 28 × 8 ml",
                     desc=["Megaderm; dermatozlarda ve aşırı tüy dökülmesinde deri fonksiyonlarını desteklemek amacıyla formüle edilmiş tamamlayıcı bir yemdir. Esansiyel yağ asitlerini vitamin ve çinko ile bir arada sunar.",
                           "4 ml'lik tek dozluk poşetler kediler ve 10 kg'a kadar köpekler, 8 ml'lik poşetler 10 kg üzeri köpekler için uygundur; mamanın üzerine dökülerek verilir."],
                     img_note=None),
}


def _variant_label(v, vs):
    """Varyantı diğerlerinden ayıran kısa etiket (ör. "15 mg/ml · 2 × 1 ml (2 doz)")."""
    paren = lambda s: (re.search(r"\(([^)]*)\)", s) or [None, ""])[1]
    parts = []
    if len({paren(x["active"]) for x in vs}) > 1:
        parts.append(paren(v["active"]))
    if len({x["size"] for x in vs}) > 1 or not parts:
        parts.append(v["size"])
    label = " · ".join(parts)
    if len({x["species"] for x in vs}) > 1:
        label += f" ({v['species']})"
    return label


def _merge(products):
    out, seen = [], {}
    for p in products:
        seen.setdefault(p["slug"], []).append(p)
    for slug, vs in seen.items():
        m = dict(vs[0])
        m.update(GROUP.get(slug, {}))
        m["variants"] = [dict(label=_variant_label(v, vs), order=f"{m['name']} – {_variant_label(v, vs)}") for v in vs] if len(vs) > 1 else []
        out.append(m)
    return out


PRODUCTS = _merge(PRODUCTS)

FAQ = [
    ("Sipariş", [
        ("Nasıl sipariş verebilirim?", "Ürün sayfasındaki <strong>“WhatsApp ile Sipariş Ver”</strong> butonuna tıklayın. Ürün adı ve adet bilgisi hazır bir mesajla WhatsApp'ta açılır; mesajı göndermeniz yeterlidir. Ekibimiz siparişinizi onaylar ve hazır olduğunda klinikten ne zaman teslim alabileceğinizi bildirir."),
        ("Siparişim ne zaman onaylanır?", "Mesai saatleri içinde gelen siparişler genellikle 15 dakika içinde WhatsApp üzerinden onaylanır. Mesai dışındaki siparişler ertesi iş günü ilk saatlerde yanıtlanır."),
        ("Birden fazla ürünü tek siparişte alabilir miyim?", "Evet. Ürünleri tek bir WhatsApp mesajında yazabilir ya da her ürün için butona tıklayıp aynı sohbete ekleyebilirsiniz."),
        ("Siparişimi iptal edebilir veya değiştirebilir miyim?", "Teslim almadan önce WhatsApp üzerinden yazarak siparişinizi ücretsiz iptal edebilir veya değiştirebilirsiniz."),
    ]),
    ("Teslim Alma", [
        ("Kargo ile gönderim yapıyor musunuz?", "Hayır, kargo ile gönderim yapmıyoruz. Siparişler WhatsApp üzerinden alınır ve <strong>klinikten teslim edilir</strong>."),
        ("Siparişimi nereden teslim alırım?", f"Siparişinizi kliniğimizden teslim alabilirsiniz: {ADDRESS}. Yol tarifi için İletişim sayfamızdaki harita bağlantısını kullanabilirsiniz."),
        ("Siparişim ne zaman hazır olur?", "Stokta bulunan ürünler genellikle aynı gün hazırlanır. Siparişiniz hazır olduğunda WhatsApp üzerinden size haber veririz."),
        ("Hangi saatlerde teslim alabilirim?", "Siparişinizi çalışma saatlerimizde teslim alabilirsiniz: hafta içi (Pazartesi–Cuma) 09:30–18:30, Cumartesi 10:00–15:00. Pazar günü kliniğimiz kapalıdır."),
        ("Siparişimi başkası teslim alabilir mi?", "Evet. Teslim alacak kişinin adını WhatsApp'tan önceden bildirmeniz yeterlidir."),
    ]),
    ("Türkiye'den Gelenler", [
        ("Türkiye'de bulamadığım ilacı sizden alabilir miyim?", f"Katalogdaki ilaçlar için WhatsApp'tan stok ve fiyat sorabilirsiniz. Ürün Gönyeli / Lefkoşa'daki kliniğimizden teslim edilir; kargo ile gönderim yapılmaz. Türkiye'de bulmakta zorlanılan ilaçların listesi için <a href=\"{HUB}\">bu sayfaya</a> bakabilirsiniz."),
        ("Kıbrıs'a gelmeden önce ilacı ayırtabilir miyim?", "Evet. Geliş tarihinizi, ürünü ve kutu sayısını WhatsApp'tan yazın. Ürün stoktaysa sizin için ayırırız; stokta değilse temin süresini bildiririz. Ödemeyi teslim alırken yapabilirsiniz."),
        ("Tedavi için birden fazla kutu alabilir miyim?", "Evet. Tedavi boyunca gereken kutu sayısını önceden yazarsanız hepsini tek seferde hazırlarız. Kaç kutu gerektiğine veteriner hekiminiz karar verir."),
        ("Türkiye'ye kargo gönderiyor musunuz?", "Hayır. Siparişler yalnızca klinikten teslim edilir. Ürünü sizin adınıza bir yakınınız da teslim alabilir; adını önceden WhatsApp'tan bildirmeniz yeterlidir."),
    ]),
    ("Ödeme", [
        ("Hangi ödeme yöntemlerini kabul ediyorsunuz?", "Ödemeyi ürünü teslim alırken klinikte nakit veya kredi kartı ile yapabilirsiniz. Dilerseniz havale/EFT ile önceden de ödeyebilirsiniz."),
        ("Ödemeyi önceden yapmam gerekiyor mu?", "Hayır. Ödemeyi ürünü klinikten teslim alırken yapabilirsiniz."),
        ("Fiyatları neden sitede göremiyorum?", "Ürün fiyatları stok ve kur durumuna göre değiştiği için sitede yayınlanmamaktadır. Güncel fiyat için ürün sayfasından WhatsApp'a yazmanız yeterlidir."),
        ("Fatura alabilir miyim?", "Evet, tüm siparişler için fatura düzenlenir. Kurumsal fatura için vergi bilgilerinizi WhatsApp'ta iletmeniz yeterlidir."),
    ]),
    ("Ürünler ve Kullanım", [
        ("Ürünler orijinal mi?", "Tüm ürünler yetkili distribütörlerden temin edilir, orijinal ambalajında, son kullanma tarihi uygun şekilde gönderilir."),
        ("Hayvanım için hangi ürünü kullanmalıyım?", "Sitedeki bilgiler genel bilgilendirme amaçlıdır. Ürün seçimi, doz ve tedavi süresi için veteriner hekiminize danışın."),
        ("Buzdolabında saklanması gereken ürünleri nasıl taşımalıyım?", "Cytopoint, Librela, Solensia, Stelfonta ve Virbagen Omega gibi ürünler 2–8 °C'de saklanır. Teslim aldıktan sonra ürünü kısa sürede buzdolabına koyun; dondurmayın."),
        ("Ürünü iade edebilir miyim?", "Sağlık ve hijyen nedeniyle ambalajı açılmış ürünler iade alınmaz. Teslim alırken ürünü kontrol edebilirsiniz; hasarlı veya hatalı bir ürün fark ederseniz teslim sonrası 48 saat içinde bize ulaşın, ürün ücretsiz olarak değiştirilir."),
    ]),
]

PBY = {p["slug"]: p for p in PRODUCTS}


def availability_answer(p):
    """40–60 kelimelik doğrudan yanıt (AEO). Ruhsat iddiası yapılmaz (kullanıcı kararı, 2026-12-11)."""
    return (f"{p['name']}, Türkiye'de bulmakta zorlanılan veteriner ilaçlarından biridir. Avrupa İlaç'ta {p['name']} için güncel stok ve fiyatı "
            f"WhatsApp'tan sorabilir, Kıbrıs'a gelmeden önce ayırtabilir ve Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alabilirsiniz. "
            f"Kargo ile gönderim yapılmaz.")


# Ürün sayfası şablonunun son içerik değişikliği (görünür "Son güncelleme" + şemada dateModified).
# Ürün metni veya şablon değişince güncelleyin.
PRODUCT_UPDATED = "2026-12-29"


# Saklama koşulu yalnızca doğrulanmış ürünler için (kaynak: hekim onaylı
# blog/buzdolabinda-saklanan-veteriner-ilaclari tablosu). Listede olmayan ürüne saklama satırı yazılmaz.
STORAGE = {
    "librela": "2–8 °C (buzdolabı); dondurmayın, orijinal kutusunda ışıktan koruyun",
    "solensia": "2–8 °C (buzdolabı); dondurmayın, orijinal kutusunda ışıktan koruyun",
    "cytopoint": "2–8 °C (buzdolabı)",
    "stelfonta": "2–8 °C (buzdolabı)",
    "virbagen-omega": "2–8 °C (buzdolabı)",
}


def product_facts_table(p, sources, r):
    """'Temel bilgiler' tablosu (AEO: tablo + resmi kaynak). Yalnızca ürün verisi ve doğrulanmış kaynaklar."""
    rows = [("Etken madde", p["active"]), ("Form", p["form"]), ("Ambalaj", p["size"]),
            ("Hedef tür", p["species"]), ("Üretici", p["maker"] or "–"), ("Kategori", p["cat"])]
    if p["slug"] in STORAGE:
        rows.append(("Saklama", STORAGE[p["slug"]] +
                     f' (<a href="{r}blog/buzdolabinda-saklanan-veteriner-ilaclari.html">ayrıntı</a>)'))
    if sources:
        n, u = sources[0]
        rows.append(("Resmi bilgi kaynağı", f'<a href="{u}" rel="noopener" target="_blank">{esc(n)}</a>'))
    rows += [("Kıbrıs'ta temin", "Avrupa İlaç / Animare Veteriner Kliniği, Gönyeli – Lefkoşa; klinikten teslim, kargo yok"),
             ("Fiyat", "Sitede yayınlanmaz; güncel fiyat ve stok WhatsApp'tan")]
    body = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows)
    return (f'<h2>{p["name"]} hakkında temel bilgiler</h2>'
            f'<table><caption class="sr-only">{esc(p["name"])} temel bilgiler</caption><tbody>{body}</tbody></table>')


def product_summary(p):
    """Ürün sayfası 'Kısaca' kutusu (AEO, hedef 40–60 kelime): ne olduğu + etken madde + nasıl temin edilir.
    Yalnızca ürün verisindeki bilgiler kullanılır; ruhsat iddiası yapılmaz."""
    active = p["active"].split("(")[0].strip()
    text = (f"{p['name']} nedir: {p['short']} Etken maddesi {active[0].lower() + active[1:]}, formu {p['form'].lower()}, "
            f"hedef tür: {p['species'].lower()}. Türkiye'de bulmakta zorlanılan {p['name']} için stok ve fiyatı WhatsApp'tan "
            f"sorabilir, Kıbrıs'a gelmeden ayırtıp Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alabilirsiniz")
    shipping = "; kargo ile gönderim yapılmaz."
    return text + shipping if len((text + shipping).split()) <= 60 else text + "."


def product_guide(p):
    """Ürünün '... nedir' rehberi (hekim onaylı, resmi kaynaklı); yoksa None."""
    return next((x for x in POSTS if x["slug"].endswith("-nedir") and p["slug"] in x["products"]), None)


def product_item_list(name, page_url, products):
    """Ürün listesi sayfaları için ItemList: sayfadaki görünür sırayla; her öğede ürün sayfası
    bağlantısı + etken madde ve kısa açıklama (yapay zeka motorları listeyi tek parça okuyabilsin)."""
    return {"@type": "ItemList", "@id": f"{SITE}/{page_url}#urunler", "name": name,
            "numberOfItems": len(products),
            "itemListElement": [
                {"@type": "ListItem", "position": i, "url": f"{SITE}/urun/{p['slug']}.html", "name": p["name"],
                 "item": {"@type": entity_type(p), "@id": f"{SITE}/urun/{p['slug']}.html#product",
                          "name": product_label(p), "activeIngredient": p["active"], "description": p["short"]}}
                for i, p in enumerate(products, 1)]}


def product_faqs(p):
    return [(f"{p['name']} Türkiye'de var mı, nereden bulunur?", availability_answer(p)),
            ("Kıbrıs'a gelmeden önce ayırtabilir miyim?", f"Evet. Geliş tarihinizi ve ihtiyacınız olan kutu sayısını WhatsApp'tan yazın; {p['name']} stoktaysa sizin için ayırırız, stokta değilse temin süresini bildiririz. Ürünü klinikte teslim alıp ödemeyi orada yapabilirsiniz."),
            (f"{p['name']} fiyatı ne kadar?", "Fiyatlar stok ve kur durumuna göre değiştiği için sitede yayınlanmamaktadır. Güncel fiyat ve stok bilgisi için WhatsApp'tan yazmanız yeterli; mesai saatlerinde ortalama 15 dakikada yanıt veriyoruz."),
            (f"{p['name']} hangi hayvanlarda kullanılır?", f"Hedef tür: {p['species']}. {p['short']} Doz ve kullanım için veteriner hekiminize danışın."),
            (f"{p['name']} içinde hangi etken madde var?", f"{p['name']}, etken madde olarak {p['active']} içerir. Ambalaj: {p['size']}, form: {p['form'].lower()}.")]




def entity_type(p):
    """schema.org tipi: Substance (MedicalEntity).
    Drug ve DietarySupplement schema.org'da Product alt tipi; Google bunları ürün snippet'i olarak
    doğrular ve offers/review/aggregateRating ister. Sitede fiyat ve yorum yayınlanmadığı için
    (2026-12-29 Zengin Sonuçlar Testi: kritik hata) Product dışı Substance kullanılır;
    activeIngredient korunur."""
    return "Substance"


def img_file(p):
    return p["img"] or f"{p['slug']}.svg"


def img_url(p):
    """Sosyal paylaşım için raster ürün görseli (SVG'ler WhatsApp/Facebook'ta görünmez)."""
    return f"{SITE}/assets/img/urun/{p['img']}" if p["img"] else None


def product_label(p):
    """Ürün adı + ambalaj; ad ambalaj bilgisini zaten içeriyorsa tekrarlamaz
    (ör. "Milteforan 20 mg/ml – 60 ml" + "60 ml" -> "Milteforan 20 mg/ml 60 ml").
    Varyantlı ürünlerde yalnızca ad kullanılır (varyantlar sayfa içinde seçilir)."""
    if p.get("variants"):
        return p["name"]
    words = p["name"].split()
    for k in range(len(words) - 1, 1, -1):
        tail = " ".join(words[-k:])
        if tail in p["size"]:
            return f"{' '.join(words[:-k]).rstrip(' –')} {p['size']}"
    return f"{p['name']} {p['size']}"


TITLE_MAX, DESC_MAX = 62, 160


def fit(limit, *options):
    """Sınıra sığan ilk seçeneği döndürür (arama sonuçlarında kesilmemesi için)."""
    return next((o for o in options if len(o) <= limit), options[-1])

# --------------------------------------------------------------------------- icons
I = {
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="{c}"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.4-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.08 1.76-.72 2-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35zM12.04 21.5h-.01a9.45 9.45 0 0 1-4.82-1.32l-.35-.2-3.58.94.96-3.49-.23-.36a9.43 9.43 0 0 1-1.45-5.03c0-5.22 4.25-9.47 9.48-9.47 2.53 0 4.9.99 6.7 2.78a9.41 9.41 0 0 1 2.77 6.7c0 5.22-4.25 9.46-9.47 9.46zm8.06-17.52A11.33 11.33 0 0 0 12.04.65C5.76.65.65 5.76.65 12.04c0 2.01.52 3.97 1.52 5.7L.55 23.65l6.04-1.58a11.37 11.37 0 0 0 5.44 1.39h.01c6.28 0 11.39-5.11 11.39-11.39 0-3.04-1.18-5.9-3.33-8.05z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "cat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M12 5c.67 0 1.35.09 2 .26 1.78-2 5.03-2.84 6.42-2.26 1.4.58-.42 7-.42 7 .57 1.07 1 2.24 1 3.44C21 17.9 16.97 21 12 21s-9-3-9-7.56c0-1.25.5-2.4 1-3.44 0 0-1.89-6.42-.5-7 1.39-.58 4.72.23 6.5 2.23A9.04 9.04 0 0 1 12 5Z"/><path d="M8 14v.5M16 14v.5M11.25 16.25h1.5L12 17l-.75-.75Z"/></svg>',
 "dog": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M11.25 16.25h1.5L12 17z"/><path d="M16 14v.5M8 14v.5"/><path d="M4.42 11.25A6 6 0 0 0 4 13.5C4 17.64 7.58 21 12 21s8-3.36 8-7.5a6 6 0 0 0-.42-2.25"/><path d="M8.5 7.5c-1.6-.4-3.4-1.4-4.5-3C3 7 2 9 3.5 11.5c.9 1.5 2.6 1.3 3.5.5"/><path d="M15.5 7.5c1.6-.4 3.4-1.4 4.5-3 1 2.5 2 4.5.5 7-.9 1.5-2.6 1.3-3.5.5"/><path d="M8.5 7.5A7 7 0 0 1 12 6.5a7 7 0 0 1 3.5 1"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M20 6 9 17l-5-5"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
 "truck": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 "pill": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z"/><path d="m8.5 8.5 7 7"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><path d="M5 12h14M13 5l7 7-7 7"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true" class="{c}"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="{c}"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/></svg>',
}

def icon(name, c="w-5 h-5"):
    return I[name].replace("{c}", c)

# --------------------------------------------------------------------------- layout
NAV = [("urunler.html", "Ürünler"), (HUB, "Türkiye'den Sipariş"), ("blog.html", "Rehberler"),
       ("sss.html", "Sıkça Sorulan Sorular"), ("hakkimizda.html", "Hakkımızda"), ("iletisim.html", "İletişim")]

# Tıbbi gözden geçirme: bir yazı yalnızca hekim gerçekten okuyup onayladıktan sonra buraya eklenir.
# Eklenen yazılarda "Tıbbi gözden geçirme: Dr. Gökay Yeşilovalı" satırı görünür.
REVIEWER = dict(name="Dr. Gökay Yeşilovalı", title="Veteriner Hekim, küçük hayvan cerrahisi",
                url="https://animare.vet/tr/hakkimizda/")
# 2026-12-11: 32 yazının tamamı Dr. Gökay Yeşilovalı tarafından onaylandı (kullanıcı iletti; kontrol listesi:
# https://claude.ai/artifact/3v3zTSgLYNNKretSN1VZFE). Yeni yazılar onaylanana kadar bu kümeye eklenmez.
# 2026-12-16: cyclavance-nedir ve Cyclavance eklenen 5 rehber Dr. Gökay Yeşilovalı tarafından onaylandı (kullanıcı iletti).
REVIEWED = {
    "atopica-kedi-nedir",
    "buzdolabinda-saklanan-veteriner-ilaclari",
    "cerenia-nedir",
    "cyclavance-nedir",
    "cytopoint-mi-apoquel-mi",
    "cytopoint-nedir",
    "easotic-kulak-damlasi-nedir",
    "immiticide-nedir",
    "izofluran-nedir",
    "kedilerde-osteoartrit-sessiz-agri",
    "kibrista-leishmaniasis-yayginligi",
    "kopeklerde-cushing-sendromu",
    "kopeklerde-kalp-kurdu",
    "kopeklerde-kasinti-ve-atopik-dermatit",
    "kopeklerde-leishmaniasis",
    "kopeklerde-mast-hucreli-tumor",
    "kopeklerde-osteoartrit-belirtileri-ve-tedavisi",
    "kopeklerde-parvovirus",
    "leishmania-tedavisinde-kullanilan-ilaclar",
    "librela-nedir",
    "librela-yan-etkileri",
    "megaderm-nedir",
    "milteforan-nedir",
    "ornipural-nedir",
    "palladia-mi-stelfonta-mi",
    "palladia-nedir",
    "propalin-surup-nedir",
    "solensia-nedir",
    "stelfonta-nedir",
    "suprelorin-mi-cerrahi-kisirlastirma-mi",
    "suprelorin-nedir",
    "vetoryl-nedir",
    "virbagen-omega-nedir",
}

ORG = {
    "@type": ["Organization", "LocalBusiness", "VeterinaryCare"], "@id": SITE + "/#org", "name": BRAND, "legalName": "Animare Veteriner Kliniği", "url": SITE + "/",
    "logo": SITE + "/assets/img/animare-logo.png", "image": f"{SITE}/{OG_IMAGE}",
    "email": EMAIL, "telephone": PHONE,
    "address": {"@type": "PostalAddress", "streetAddress": "ŞHT Hüseyin Amca Cad. Mar 101 Dük: 1", "addressLocality": "Gönyeli", "addressRegion": "Lefkoşa, KKTC", "addressCountry": "CY"},
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": PHONE,
                     "availableLanguage": ["tr"], "url": f"https://wa.me/{WA}"},
    "openingHours": ["Mo-Fr 09:30-18:30", "Sa 10:00-15:00"],
    "parentOrganization": {"@type": "VeterinaryCare", "name": "Animare Veteriner Kliniği", "url": "https://animare.vet/"},
    "areaServed": [{"@type": "Country", "name": "Kuzey Kıbrıs"}, {"@type": "Country", "name": "Türkiye"}],
    "knowsLanguage": ["tr", "en"],
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:30", "closes": "18:30"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "15:00"}],
}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": BRAND, "inLanguage": "tr-TR", "publisher": {"@id": SITE + "/#org"}}


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u} for i, (n, u) in enumerate(items)]}


def page(path, title, desc, body, schema=None, og_type="website", active="", image=None):
    depth = path.count("/")
    og_image = image or f"{SITE}/{OG_IMAGE}"
    og_dims = "" if image else '\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">'
    r = "../" * depth
    canonical = SITE + "/" + ("" if path == "index.html" else path)
    graph = [ORG, WEBSITE] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

    nav_links = "".join(
        f'<a href="{r}{u}" class="nav-link{" is-active" if u == active else ""}"{" aria-current=page" if u == active else ""}>{n if u != "sss.html" else "SSS"}</a>'
        for u, n in NAV)
    mob_links = "".join(f'<a href="{r}{u}" class="block rounded-lg px-3 py-2.5 text-ink-700 hover:bg-mint-50">{n}</a>' for u, n in NAV)
    foot_links = "".join(f'<li><a href="{r}{u}" class="hover:text-white">{n}</a></li>' for u, n in NAV)
    foot_prod = "".join(f'<li class="break-inside-avoid pb-2 leading-snug"><a href="{r}urun/{p["slug"]}.html" class="hover:text-white">{p["name"]}</a></li>'
                        for p in sorted(PRODUCTS, key=lambda p: p["name"].lower()))  # tüm katalog, alfabetik; yeni ürün kendiliğinden eklenir
    ilac_slugs = {x["slug"] for x in ILAC_POSTS}
    foot_post = lambda x: f'<li class="break-inside-avoid pb-2.5 leading-snug"><a href="{r}blog/{x["slug"]}.html" class="hover:text-white">{esc(short_title(x["title"]))}</a></li>'
    foot_konu = "".join(foot_post(x) for x in POSTS if x["slug"] not in ilac_slugs)
    foot_ilac = "".join(foot_post(x) for x in POSTS if x["slug"] in ilac_slugs)

    doc = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="msvalidate.01" content="8CDA55A07A4963563B59CC82222ACA63">
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
var _c; try {{ _c = localStorage.getItem("ai_consent"); }} catch (e) {{}}
gtag("consent", "default", {{ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied",
  analytics_storage: _c === "granted" ? "granted" : "denied", wait_for_update: 500}});
(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');
</script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="tr" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">{og_dims}
<meta property="og:image:alt" content="{esc(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="theme-color" content="#1261d4">
<link rel="icon" href="{r}favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="{r}assets/img/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body class="bg-cream font-sans text-ink-900 antialiased">
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<a href="#icerik" class="skip-link">İçeriğe geç</a>

<div class="bg-forest-900 text-mint-100 text-xs sm:text-sm">
  <div class="mx-auto max-w-6xl px-4 py-2 flex items-center justify-center gap-2 text-center">
    {icon("pin", "w-4 h-4 shrink-0")} <span>WhatsApp'tan sipariş verin · Klinikten teslim alın · Gönyeli / Lefkoşa</span>
  </div>
</div>

<header class="sticky top-0 z-40 border-b border-mint-200/70 bg-cream/90 backdrop-blur">
  <div class="mx-auto max-w-6xl px-4 h-16 flex items-center justify-between gap-4">
    <a href="{r}index.html" class="flex items-center shrink-0">
      {brand_lockup(r)}
    </a>
    <nav class="hidden lg:flex items-center gap-1 text-[15px]" aria-label="Ana menü">{nav_links}</nav>
    <div class="flex items-center gap-2">
      <a href="{wa_link('Merhaba, ürünleriniz hakkında bilgi almak istiyorum.')}" target="_blank" rel="noopener" data-wa data-msg="Merhaba, ürünleriniz hakkında bilgi almak istiyorum." class="max-sm:!hidden btn-wa !py-2 !px-4 text-sm">{icon("wa", "w-4 h-4")} WhatsApp</a>
      <button type="button" class="lg:hidden p-2 rounded-lg text-forest-900 hover:bg-mint-100" data-menu-toggle aria-expanded="false" aria-controls="mobil-menu" aria-label="Menüyü aç">{icon("menu", "w-6 h-6")}</button>
    </div>
  </div>
  <nav id="mobil-menu" class="lg:hidden hidden border-t border-mint-200 bg-cream px-4 py-3" aria-label="Mobil menü">{mob_links}</nav>
</header>

<main id="icerik">
{body}
</main>

<footer class="bg-forest-900 text-mint-100/80 mt-24">
  <div class="mx-auto max-w-6xl px-4 py-14 grid gap-10 sm:grid-cols-2 lg:grid-cols-[1.1fr_0.8fr_1.9fr_1.1fr]">
    <div>
      <div class="mb-4">{brand_lockup(r, light=True)}</div>
      <p class="text-sm leading-relaxed">Köpek ve kediler için veteriner ilaçları ve tamamlayıcı ürünlerin tanıtımı. Fiyat ve sipariş için WhatsApp'tan yazın, klinikten teslim alın.</p>
    </div>
    <div><h2 class="text-white font-semibold mb-3">Sayfalar</h2><ul class="space-y-2 text-sm">{foot_links}</ul></div>
    <div><h2 class="text-white font-semibold mb-3">Ürünler</h2><ul class="columns-2 gap-6 text-sm">{foot_prod}</ul></div>
    <div>
      <h2 class="text-white font-semibold mb-3">İletişim</h2>
      <address class="not-italic text-sm space-y-2">
        <p><a href="https://wa.me/{WA}" class="hover:text-white">WhatsApp: {PHONE}</a></p>
        <p><a href="mailto:{EMAIL}" class="hover:text-white">{EMAIL}</a></p>
        <p>{ADDRESS}</p>
        <p>Pzt–Cum 09:30–18:30<br>Cmt 10:00–15:00 · Pazar kapalı</p>
      </address>
    </div>
  </div>
  <div class="border-t border-white/10">
    <nav class="mx-auto max-w-6xl px-4 py-10" aria-labelledby="foot-bilgi">
      <div class="flex items-baseline justify-between gap-4 mb-5">
        <h2 id="foot-bilgi" class="text-white font-semibold">Bilgi Merkezi</h2>
        <a href="{r}blog.html" class="text-sm hover:text-white">Tüm yazılar →</a>
      </div>
      <div class="grid gap-y-8 gap-x-10 lg:grid-cols-2 text-sm">
        <div><h3 class="text-xs font-semibold uppercase tracking-wider text-mint-100/60 pb-2 mb-4 border-b border-white/10">Sağlık rehberleri</h3><ul class="sm:columns-2 gap-10">{foot_konu}</ul></div>
        <div><h3 class="text-xs font-semibold uppercase tracking-wider text-mint-100/60 pb-2 mb-4 border-b border-white/10">İlaç rehberleri</h3><ul class="sm:columns-2 gap-10">{foot_ilac}</ul></div>
      </div>
    </nav>
  </div>
  <div class="border-t border-white/10">
    <div class="mx-auto max-w-6xl px-4 py-6 text-xs leading-relaxed space-y-2">
      <p><strong class="text-white">Sağlık uyarısı:</strong> Bu sitedeki bilgiler genel bilgilendirme amaçlıdır; veteriner hekim muayenesi, teşhis veya tedavi yerine geçmez. Ürünler yalnızca hayvanlarda kullanım içindir. Doz, uygulama ve tedavi süresi için veteriner hekiminize danışınız.</p>
      <p>© <span data-year>2026</span> {BRAND}. Tüm hakları saklıdır.</p>
    </div>
  </div>
</footer>

<a href="{wa_link('Merhaba, sipariş vermek istiyorum.')}" data-wa data-msg="Merhaba, sipariş vermek istiyorum." target="_blank" rel="noopener" class="wa-float" aria-label="WhatsApp ile yazın">{icon("wa", "w-7 h-7")}<span class="wa-float-label">Sipariş ver</span></a>

<div class="consent" data-consent hidden role="dialog" aria-label="Çerez tercihi">
  <p>Siteyi nasıl kullandığınızı anlamak için analitik çerezler kullanıyoruz. Reklam çerezi kullanmıyoruz.</p>
  <div class="consent-actions"><button type="button" class="btn-ghost" data-consent-choice="denied">Reddet</button><button type="button" class="btn-wa" data-consent-choice="granted">Kabul et</button></div>
</div>

<script>window.WA_NUMBER = "{WA}";</script>
<script src="{r}assets/js/main.js" defer></script>
</body>
</html>
"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(doc)


# --------------------------------------------------------------------------- components
def crumbs(items, r):
    out = []
    for i, (n, u) in enumerate(items):
        if i == len(items) - 1:
            out.append(f'<li aria-current="page" class="text-ink-900">{n}</li>')
        else:
            out.append(f'<li><a href="{r}{u}" class="hover:text-forest-700">{n}</a></li><li aria-hidden="true">/</li>')
    return f'<nav aria-label="Sayfa yolu" class="mx-auto max-w-6xl px-4 pt-8"><ol class="flex flex-wrap gap-2 text-sm text-ink-500">{"".join(out)}</ol></nav>'


def product_card(p, r):
    msg = f"Merhaba, {p['name']} ({p['size']}) için fiyat ve stok bilgisi almak istiyorum."
    return f"""<article class="product-card group">
  <a href="{r}urun/{p['slug']}.html" class="block" aria-label="{p['name']} detayları">
    <div class="product-visual"><img src="{r}assets/img/urun/{img_file(p)}" alt="{esc(product_label(p))} ambalaj görseli" width="400" height="300" loading="lazy" class="w-full h-full object-contain"></div>
  </a>
  <div class="p-5 flex flex-col grow">
    <p class="text-xs font-semibold uppercase tracking-wider text-forest-700">{p['cat']} · {p['form']}</p>
    <h3 class="mt-1.5 text-lg font-semibold"><a href="{r}urun/{p['slug']}.html" class="hover:text-forest-700">{p['name']}</a></h3>
    <p class="mt-2 text-sm text-ink-500 leading-relaxed grow">{p['short']}</p>
    <div class="mt-4 flex items-center justify-between gap-3">
      <p class="text-sm text-ink-500"><span class="font-semibold text-ink-700">{p['size']}</span><br>{p['species']}</p>
      <a href="{wa_link(msg)}" data-wa data-msg="{esc(msg)}" target="_blank" rel="noopener" class="btn-wa !py-2 !px-3.5 text-sm shrink-0">{icon("wa", "w-4 h-4")} Fiyat Sor</a>
    </div>
  </div>
</article>"""



MONTHS = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

def trdate(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m)-1]} {y}"


TR_ASCII = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")

def anchor(text):
    return re.sub(r"[^a-z0-9]+", "-", text.translate(TR_ASCII).lower()).strip("-")


def short_title(t):
    """Footer için kısa başlık: ilk '?' veya ':' işaretine kadar."""
    m = re.match(r"[^?:]*\?|[^?:]*(?=:)", t)
    return (m.group(0) if m and m.group(0) else t).strip()


def read_minutes(post):
    words = len(re.sub("<[^>]+>", " ", post["summary"] + " ".join(h + " " + b for h, b in post["sections"])).split())
    return max(1, round(words / 200))


def post_card(post, r):
    return f"""<article class="post-card flex flex-col">
  <p class="text-xs font-semibold uppercase tracking-wider text-forest-700">{post['cat']}</p>
  <h3 class="mt-2 text-lg font-semibold leading-snug"><a href="{r}blog/{post['slug']}.html" class="hover:text-forest-700">{post['title']}</a></h3>
  <p class="mt-2 text-sm text-ink-500 leading-relaxed grow">{post['desc']}</p>
  <p class="mt-4 text-xs text-ink-500"><time datetime="{post['date']}">{trdate(post['date'])}</time> · {read_minutes(post)} dk okuma</p>
</article>"""


def posts_for_product(slug):
    return [x for x in POSTS if slug in x["products"]]


def faq_block(items, heading_tag="h3"):
    return "".join(f"""<div class="faq-item">
  <{heading_tag} class="faq-q">{q}</{heading_tag}>
  <p class="faq-a">{a}</p>
</div>""" for q, a in items)


def faq_schema(items):
    import re
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}


def cta_band(r):
    return f"""<section class="mx-auto max-w-6xl px-4 mt-24">
  <div class="cta-band">
    <div>
      <h2 class="font-display text-3xl sm:text-4xl text-white">Sorunuz mu var? Hemen yazın.</h2>
      <p class="mt-3 text-mint-100/90 max-w-xl">Ürün seçimi, stok ve teslim alma için WhatsApp'tan bize ulaşın. Mesai saatlerinde ortalama yanıt süremiz 15 dakika.</p>
    </div>
    <a href="{wa_link('Merhaba, bilgi almak istiyorum.')}" data-wa data-msg="Merhaba, bilgi almak istiyorum." target="_blank" rel="noopener" class="btn-wa text-base shrink-0">{icon("wa", "w-5 h-5")} WhatsApp'tan Yaz</a>
  </div>
</section>"""

# --------------------------------------------------------------------------- pages
HOME_FEATURED = ["librela", "palladia", "milteforan", "cytopoint", "solensia", "stelfonta"]
HOME_POSTS = ["kopeklerde-leishmaniasis", "kopeklerde-mast-hucreli-tumor", "librela-yan-etkileri"]
# Hastalık → ilaç → rehber tablosu (ana sayfa, AEO için tablo + iç bağlantı)
HOME_TABLE = [
    ("Köpekte osteoartrit (eklem ağrısı)", ["librela"], "kopeklerde-osteoartrit-belirtileri-ve-tedavisi"),
    ("Kedide osteoartrit", ["solensia"], "kedilerde-osteoartrit-sessiz-agri"),
    ("Kaşıntı, atopik dermatit", ["cytopoint", "cyclavance", "atopica-kedi"], "kopeklerde-kasinti-ve-atopik-dermatit"),
    ("Leishmaniasis", ["milteforan"], "kopeklerde-leishmaniasis"),
    ("Kalp kurdu", ["immiticide"], "kopeklerde-kalp-kurdu"),
    ("Mast hücreli tümör", ["palladia", "stelfonta"], "kopeklerde-mast-hucreli-tumor"),
    ("Cushing sendromu", ["vetoryl"], "kopeklerde-cushing-sendromu"),
    ("Parvovirüs", ["virbagen-omega"], "kopeklerde-parvovirus"),
]


def build_home():
    r = ""
    prods = "".join(product_card(PBY[s], r) for s in HOME_FEATURED)
    pby_post = {x["slug"]: x for x in POSTS}
    home_posts = [pby_post[s] for s in HOME_POSTS]
    faq_preview = [FAQ[2][1][1], FAQ[2][1][0], FAQ[4][1][0], FAQ[1][1][0]]
    def links(ps):
        return " · ".join('<a href="urun/%s.html">%s</a>' % (x, PBY[x]["name"].split(" ")[0]) for x in ps)
    rows = "".join(
        f'<tr><td>{d}</td><td>{links(ps)}</td><td><a href="blog/{g}.html">{short_title(pby_post[g]["title"])}</a></td></tr>'
        for d, ps, g in HOME_TABLE)
    answer = ("Avrupa İlaç, Türkiye'de ve Kıbrıs'ta bulmakta zorlanılan orijinal veteriner ilaçlarını Lefkoşa'daki Animare Veteriner Kliniği'nden teslim eder. "
              "Librela, Palladia, Milteforan ve Cytopoint gibi ilaçlar için stok ve fiyatı WhatsApp'tan sorabilir, Kıbrıs'a gelmeden ayırtabilir, "
              "tedavi için gereken kutuların hepsini tek seferde alabilirsiniz. Kargo yoktur; ürün klinikten teslim edilir.")
    body = f"""
<section class="hero">
  <div class="mx-auto max-w-6xl px-4 py-16 sm:py-24 grid lg:grid-cols-[1.15fr_1fr] gap-12 items-center">
    <div>
      <p class="inline-flex items-center gap-2 rounded-full bg-mint-100 px-3 py-1 text-sm font-medium text-forest-700">{icon("shield", "w-4 h-4")} Orijinal ürün · Klinikten teslim</p>
      <h1 class="mt-5 font-display text-4xl sm:text-5xl lg:text-6xl leading-[1.05] text-forest-900">Bulamadığınız veteriner ilacı,<br><span class="text-forest-500">Kıbrıs'ta bir mesaj uzağınızda.</span></h1>
      <p class="mt-6 text-lg text-ink-700 leading-relaxed max-w-xl">Librela, Palladia, Milteforan, Cytopoint ve Türkiye'de bulmakta zorlanılan diğer ilaçlar için <strong>WhatsApp'tan stok sorun</strong>, Kıbrıs'a gelmeden ayırtın, Lefkoşa'daki kliniğimizden teslim alın.</p>
      <div class="mt-8 flex flex-wrap gap-3">
        <a href="{wa_link('Merhaba, bir ilacın stoğunu sormak istiyorum.')}" data-wa data-msg="Merhaba, bir ilacın stoğunu sormak istiyorum." target="_blank" rel="noopener" class="btn-wa text-base">{icon("wa", "w-5 h-5")} WhatsApp'tan Stok Sor</a>
        <a href="urunler.html" class="btn-ghost text-base">İlaçları İncele {icon("arrow", "w-4 h-4")}</a>
      </div>
      <dl class="mt-10 grid grid-cols-3 gap-4 max-w-md">
        <div><dt class="text-xs text-ink-500">Yanıt (mesai içi)</dt><dd class="font-display text-2xl text-forest-900">~15 dk</dd></div>
        <div><dt class="text-xs text-ink-500">Stoktaki ürün</dt><dd class="font-display text-2xl text-forest-900">Aynı gün</dd></div>
        <div><dt class="text-xs text-ink-500">Teslim</dt><dd class="font-display text-2xl text-forest-900">Klinikten</dd></div>
      </dl>
    </div>
    <div class="hero-art" aria-hidden="true">
      <img src="assets/img/hero.svg" alt="" width="520" height="480" class="w-full h-auto">
    </div>
  </div>
</section>

<section class="mx-auto max-w-6xl px-4 -mt-6 relative z-10">
  <ul class="grid sm:grid-cols-3 gap-4">
    <li class="feature">{icon("shield", "w-7 h-7 text-forest-500")}<div><h2 class="font-semibold">Orijinal ürün, soğuk zincir</h2><p class="text-sm text-ink-500">Yetkili distribütörden, orijinal ambalajında. Buzdolabı ürünleri 2–8 °C'de saklanır.</p></div></li>
    <li class="feature">{icon("chat", "w-7 h-7 text-forest-500")}<div><h2 class="font-semibold">Gelmeden ayırtın</h2><p class="text-sm text-ink-500">Geliş tarihinizi ve kutu sayısını yazın; ürünü sizin için ayıralım.</p></div></li>
    <li class="feature">{icon("pin", "w-7 h-7 text-forest-500")}<div><h2 class="font-semibold">Lefkoşa'da klinikten teslim</h2><p class="text-sm text-ink-500">Gönyeli'deki Animare Veteriner Kliniği'nden alırsınız. Ödeme teslimde.</p></div></li>
  </ul>
</section>

<section class="mx-auto max-w-6xl px-4 mt-24" aria-labelledby="nereden">
  <div class="max-w-3xl">
    <p class="eyebrow">Kısaca</p>
    <h2 id="nereden" class="section-title">Türkiye'de bulunmayan veteriner ilaçlarını nereden bulabilirim?</h2>
    <div class="answer-box mt-6"><p>{answer}</p></div>
  </div>
  <div class="mt-8 grid md:grid-cols-2 gap-6">
    <a href="{HUB}" class="feature hover:border-forest-500">{icon("arrow", "w-7 h-7 text-forest-500")}<div><h3 class="font-semibold text-lg">Türkiye'den geliyorum</h3><p class="text-sm text-ink-500 mt-1">İlacı gelmeden nasıl ayırtırım, stokta yoksa ne olur, kaç kutu alabilirim? Türkiye'den sipariş sayfası tüm adımları anlatır.</p></div></a>
    <a href="urunler.html" class="feature hover:border-forest-500">{icon("pin", "w-7 h-7 text-forest-500")}<div><h3 class="font-semibold text-lg">Kıbrıs'ta yaşıyorum</h3><p class="text-sm text-ink-500 mt-1">Hekiminizin önerdiği ilacı katalogda bulun, WhatsApp'tan yazın; stoktaysa aynı gün hazırlarız.</p></div></a>
  </div>
</section>

<section class="mx-auto max-w-6xl px-4 mt-24" aria-labelledby="nasil">
  <div class="max-w-2xl">
    <p class="eyebrow">3 adımda sipariş</p>
    <h2 id="nasil" class="section-title">WhatsApp ile nasıl sipariş verilir?</h2>
    <p class="mt-3 text-ink-500">Üyelik ve form yok. Tüm süreç tek bir WhatsApp sohbetinde ilerler.</p>
  </div>
  <ol class="mt-10 grid md:grid-cols-3 gap-6 steps">
    <li><span class="step-n">1</span><h3 class="font-semibold text-lg">İlacı ve kutu sayısını yazın</h3><p class="text-ink-500 text-sm mt-1">Ürün sayfasındaki butona tıklayın; ürün adı hazır mesajla WhatsApp açılır. Türkiye'den geliyorsanız geliş tarihinizi ekleyin.</p></li>
    <li><span class="step-n">2</span><h3 class="font-semibold text-lg">Stok ve fiyatı bildiririz</h3><p class="text-ink-500 text-sm mt-1">Mesai içinde yaklaşık 15 dakikada yanıt veririz. Stokta değilse temin süresini söyler, ürünü sizin için ayırırız.</p></li>
    <li><span class="step-n">3</span><h3 class="font-semibold text-lg">Klinikten teslim alın</h3><p class="text-ink-500 text-sm mt-1">Ürün hazır olunca haber veririz. Gönyeli'deki kliniğe uğrayın, ödemeyi teslimde yapın. Buzdolabı ürünleri için soğutucu çanta getirin.</p></li>
  </ol>
</section>

<section class="mx-auto max-w-6xl px-4 mt-24" aria-labelledby="hastalik">
  <div class="max-w-2xl">
    <p class="eyebrow">Hastalığa göre</p>
    <h2 id="hastalik" class="section-title">Hangi hastalıkta hangi ilaç kullanılıyor?</h2>
    <p class="mt-3 text-ink-500">Katalogdaki ilaçların kullanıldığı başlıca hastalıklar ve ilgili rehberler. İlaç seçimi, doz ve tedavi süresi her zaman veteriner hekiminizin kararıdır.</p>
  </div>
  <div class="prose-site max-w-4xl mt-6">
    <table><thead><tr><th>Hastalık</th><th>Katalogdaki ilaç</th><th>Rehber</th></tr></thead><tbody>{rows}</tbody></table>
  </div>
</section>

<section class="mx-auto max-w-6xl px-4 mt-24" aria-labelledby="one-cikan">
  <div class="flex flex-wrap items-end justify-between gap-4">
    <div><p class="eyebrow">En çok sorulanlar</p><h2 id="one-cikan" class="section-title">En çok aranan ilaçlar</h2></div>
    <a href="urunler.html" class="link-arrow">Tüm ilaçlar {icon("arrow", "w-4 h-4")}</a>
  </div>
  <div class="mt-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{prods}</div>
</section>

<section class="mx-auto max-w-6xl px-4 mt-24" aria-labelledby="blogdan">
  <div class="flex flex-wrap items-end justify-between gap-4">
    <div><p class="eyebrow">Rehberler</p><h2 id="blogdan" class="section-title">Kaynaklı Türkçe rehberler</h2><p class="mt-3 text-ink-500 max-w-2xl">Her rehberde hastalık ve ilaç hakkında güncel kılavuzlar, Avrupa ve ABD ilaç kurumlarının verileri ve kaynak listesi yer alır.</p></div>
    <a href="blog.html" class="link-arrow">Tüm rehberler {icon("arrow", "w-4 h-4")}</a>
  </div>
  <div class="mt-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{"".join(post_card(x, r) for x in home_posts)}</div>
</section>

<section class="mx-auto max-w-6xl px-4 mt-24" aria-labelledby="sss-baslik">
  <div class="grid lg:grid-cols-[1fr_2fr] gap-10">
    <div>
      <p class="eyebrow">SSS</p>
      <h2 id="sss-baslik" class="section-title">Sıkça sorulan sorular</h2>
      <p class="mt-3 text-ink-500">Ayırtma, teslim ve ürünlerle ilgili en çok sorulanlar.</p>
      <a href="sss.html" class="mt-5 link-arrow">Tüm sorular {icon("arrow", "w-4 h-4")}</a>
    </div>
    <div class="grid sm:grid-cols-2 gap-4">{faq_block(faq_preview)}</div>
  </div>
</section>
{cta_band(r)}
"""
    page("index.html", f"Kıbrıs'ta Veteriner İlaçları – WhatsApp Sipariş | {BRAND}",
         "Türkiye'de bulmakta zorlanılan Librela, Palladia, Milteforan ve Cytopoint gibi veteriner ilaçları Kıbrıs'ta. WhatsApp'tan ayırtın, Lefkoşa'da teslim alın.",
         body, [faq_schema(faq_preview)], active="index.html")


def species_keys(p):
    t = p["species"].lower()
    return [k for k, w in (("kedi", "kedi"), ("kopek", "köpek")) if w in t]


def build_products():
    r = ""
    cats = list(dict.fromkeys(p["cat"] for p in PRODUCTS))
    sp = {x["slug"]: species_keys(x) for x in PRODUCTS}
    n_cat = sum("kedi" in v for v in sp.values()); n_dog = sum("kopek" in v for v in sp.values())
    tur_filters = (f'<button type="button" class="chip is-active" data-tur="all" aria-pressed="true">Tümü <span class="chip-n">{len(PRODUCTS)}</span></button>'
                   f'<button type="button" class="chip" data-tur="kedi" aria-pressed="false">{icon("cat", "w-4 h-4")} Kedi <span class="chip-n">{n_cat}</span></button>'
                   f'<button type="button" class="chip" data-tur="kopek" aria-pressed="false">{icon("dog", "w-4 h-4")} Köpek <span class="chip-n">{n_dog}</span></button>')
    filters = '<button type="button" class="chip is-active" data-filter="all" aria-pressed="true">Tüm kategoriler</button>' + "".join(
        f'<button type="button" class="chip" data-filter="{c}" aria-pressed="false">{c}</button>' for c in cats)
    cards = "".join(f'<div data-cat="{p["cat"]}" data-species="{" ".join(sp[p["slug"]])}" class="flex">{product_card(p, r)}</div>' for p in PRODUCTS)
    item_list = product_item_list("Ürünler", "urunler.html", PRODUCTS)
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("Ürünler", "urunler.html")], r)}
<section class="mx-auto max-w-6xl px-4 pt-6">
  <h1 class="font-display text-4xl sm:text-5xl text-forest-900">Köpek ve Kedi İlaçları</h1>
  <p class="mt-4 text-lg text-ink-700 max-w-2xl">Köpek ve kediler için veteriner ilaçlarımızı inceleyin. Fiyat ve stok bilgisi için ürün kartındaki <strong>WhatsApp</strong> butonuna tıklamanız yeterli.</p>
  <div class="mt-8 space-y-4">
    <div class="flex flex-wrap items-center gap-2" role="group" aria-label="Hayvan türü filtresi"><span class="filter-label">Tür</span>{tur_filters}</div>
    <div class="flex flex-wrap items-center gap-2" role="group" aria-label="Kategori filtresi"><span class="filter-label">Kategori</span>{filters}</div>
  </div>
  <p class="mt-6 text-sm text-ink-500" aria-live="polite" data-result-count>{len(PRODUCTS)} ürün gösteriliyor</p>
  <h2 class="sr-only">Tüm ürünler</h2>
  <div class="mt-4 grid sm:grid-cols-2 lg:grid-cols-3 gap-6" data-product-grid>{cards}</div>
  <p class="mt-4 hidden rounded-2xl border border-mint-200 bg-white p-6 text-ink-700" data-empty>Bu tür ve kategori için ürün bulunamadı. Aradığınız ürün için <a href="https://wa.me/{WA}" class="text-forest-700 underline underline-offset-4">WhatsApp'tan bize yazın</a>.</p>
</section>
{cta_band(r)}
"""
    page("urunler.html", f"Ürünler – Köpek ve Kedi İlaçları Kataloğu | {BRAND}",
         "Anestezi, dermatoloji, osteoartrit, onkoloji, endokrin ve antiparaziter veteriner ilaçları. Fiyat ve stok için WhatsApp'tan yazın, klinikten teslim alın.",
         body, [breadcrumb([("Ana Sayfa", ""), ("Ürünler", "urunler.html")]), item_list], active="urunler.html")


def build_hub():
    """Sütun 1 merkez sayfası: Türkiye'de bulmakta zorlanılan ilaçlar, Kıbrıs'tan temin.
    Ruhsat iddiası yok; taşıma/gümrük yönlendirmesi yok (kullanıcı kararları, 2026-12-11)."""
    r = ""
    cats = list(dict.fromkeys(p["cat"] for p in PRODUCTS))
    ordered = [p for c in cats for p in PRODUCTS if p["cat"] == c]  # tablo ve ItemList aynı sırada
    rows = "".join(
        f'<tr><td><a href="urun/{p["slug"]}.html" class="font-semibold text-forest-700 hover:underline">{p["name"]}</a></td>'
        f'<td>{p["short"]}</td><td>{p["species"]}</td></tr>'
        for p in ordered)
    faqs = [
        ("Türkiye'de bulamadığım veteriner ilacını nereden bulabilirim?",
         "Librela, Palladia, Milteforan ve Cytopoint gibi Türkiye'de bulmakta zorlanılan ilaçlar için Avrupa İlaç'a WhatsApp'tan yazabilirsiniz. Stok ve fiyatı bildiririz; ürünü Kıbrıs'a gelmeden ayırtıp Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alırsınız."),
        ("Kıbrıs'a gelmeden önce ilacı ayırtabilir miyim?",
         "Evet. Geliş tarihinizi, ürünü ve kutu sayısını WhatsApp'tan yazmanız yeterli. Ürün stoktaysa sizin için ayırırız; stokta değilse temin süresini bildiririz. Ödemeyi teslim alırken yapabilirsiniz."),
        ("Türkiye'ye kargo gönderiyor musunuz?",
         "Hayır. Siparişler yalnızca Gönyeli / Lefkoşa'daki klinikten teslim edilir. Ürünü sizin adınıza bir yakınınız da teslim alabilir; adını önceden WhatsApp'tan bildirmeniz yeterlidir."),
        ("Bu ilaçları reçetesiz kullanabilir miyim?",
         "Sitedeki bilgiler genel bilgilendirme amaçlıdır. İlaç seçimi, doz ve tedavi süresine hayvanınızı muayene eden veteriner hekim karar verir. Tedaviye başlamadan önce mutlaka hekiminize danışın."),
        ("Fiyatlar neden sitede yazmıyor?",
         "Fiyatlar stok ve kur durumuna göre değiştiği için sitede yayınlanmıyor. Güncel fiyatı WhatsApp'tan sorduğunuzda mesai saatlerinde ortalama 15 dakikada yanıt veriyoruz."),
    ]
    item_list = product_item_list("Türkiye'de bulmakta zorlanılan veteriner ilaçları",
                                  "turkiyede-bulunmayan-veteriner-ilaclari.html", ordered)
    summary = ("Librela, Palladia, Milteforan, Cytopoint ve Solensia gibi Türkiye'de bulmakta zorlanılan veteriner ilaçlarını "
               "Kıbrıs'tan temin edebilirsiniz. Avrupa İlaç'a WhatsApp'tan yazın, stok ve fiyatı öğrenin, ilacı Kıbrıs'a gelmeden ayırtın "
               "ve Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nden teslim alın. Kargo ile gönderim yapılmaz.")
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("Türkiye'de Bulunmayan Veteriner İlaçları", HUB)], r)}
<section class="mx-auto max-w-6xl px-4 pt-6 grid lg:grid-cols-[2fr_1fr] gap-12">
  <div class="prose-site max-w-3xl">
    <p class="eyebrow">Türkiye'den gelenler için</p>
    <h1 class="font-display !text-4xl sm:!text-5xl !mt-2 leading-tight">Türkiye'de Bulunmayan Veteriner İlaçları: Kıbrıs'tan Nasıl Temin Edilir?</h1>
    <p class="!mt-4 text-sm text-ink-500">{BRAND} · Son güncelleme: <time datetime="{TODAY}">{trdate(TODAY)}</time></p>
    <div class="answer-box mt-6"><p class="answer-label">Kısaca</p><p>{summary}</p></div>

    <h2 id="neden">Bu ilaçlar neden Türkiye'de zor bulunuyor?</h2>
    <p>Köpek ve kediler için geliştirilen yeni nesil ilaçların bir kısmı, örneğin osteoartrit ağrısında kullanılan monoklonal antikorlar ya da bazı onkoloji ilaçları, Türkiye'de eczane ve kliniklerde düzenli olarak bulunmuyor. Hayvan sahipleri çoğu zaman veteriner hekimin önerdiği ilacı aramak için günler harcıyor.</p>
    <p>Avrupa İlaç, Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nin ilaç kataloğudur. Aşağıdaki ilaçları orijinal ambalajında, yetkili distribütörlerden temin ediyor ve klinikte teslim ediyoruz.</p>

    <h2 id="nasil">Kıbrıs'tan ilaç nasıl temin edilir?</h2>
    <ol>
      <li><strong>Veteriner hekiminizin önerdiği ilacı ve dozu öğrenin.</strong> Hangi ilacın, hangi güçte ve kaç kutu gerektiğine hekiminiz karar verir.</li>
      <li><strong>WhatsApp'tan yazın.</strong> İlacın adını, dozunu, kutu sayısını ve Kıbrıs'a geliş tarihinizi iletin. Mesai saatlerinde ortalama 15 dakikada yanıt veriyoruz.</li>
      <li><strong>Stok ve fiyatı öğrenin.</strong> Ürün stoktaysa sizin için ayırırız; stokta değilse temin süresini bildiririz.</li>
      <li><strong>Klinikten teslim alın.</strong> Ürünü Gönyeli / Lefkoşa'daki kliniğimizden teslim alır, ödemeyi orada nakit veya kartla yaparsınız. Dilerseniz bir yakınınız sizin adınıza teslim alabilir.</li>
    </ol>
    <p>Buzdolabında saklanması gereken ürünler (Librela, Solensia, Cytopoint, Stelfonta, Virbagen Omega) teslim anına kadar 2–8 °C'de tutulur. Ayrıntılar için <a href="blog/buzdolabinda-saklanan-veteriner-ilaclari.html">buzdolabında saklanan veteriner ilaçları</a> rehberimize bakabilirsiniz.</p>

    <h2 id="liste">Hangi ilaçlar bulunuyor?</h2>
    <p>Katalogdaki {len(PRODUCTS)} ilaç, kullanım alanı ve hedef türüyle birlikte aşağıda. Her ilacın sayfasında doz seçenekleri ve sipariş butonu bulunur.</p>
    <div class="not-prose overflow-x-auto rounded-2xl border border-mint-200 bg-white">
      <table class="w-full text-left text-sm">
        <thead class="bg-mint-100 text-forest-900"><tr><th class="p-3">İlaç</th><th class="p-3">Ne için kullanılır</th><th class="p-3">Hedef tür</th></tr></thead>
        <tbody class="[&_td]:p-3 [&_td]:align-top [&_tr]:border-t [&_tr]:border-mint-200">{rows}</tbody>
      </table>
    </div>

    <h2 id="kargo">Kargo ile gönderim yapıyor musunuz?</h2>
    <p>Hayır. Siparişler yalnızca klinikten teslim edilir. Bu sayede soğuk zincir gerektiren ürünler teslim anına kadar uygun koşullarda saklanır ve ürünü teslim alırken ambalajını kontrol edebilirsiniz.</p>

    <h2 id="hekim">Tedavi kararı kime ait?</h2>
    <p>Bu sayfadaki bilgiler genel bilgilendirme amaçlıdır. İlacın hayvanınıza uygun olup olmadığına, dozuna ve tedavi süresine hayvanınızı muayene eden veteriner hekim karar verir. Sitede doz bilgisi yayınlamıyoruz.</p>

    <h2 id="sikca-sorulan-sorular">Sıkça Sorulan Sorular</h2>
    <div class="grid gap-4 not-prose">{faq_block(faqs)}</div>
  </div>
  <aside class="space-y-6 lg:sticky lg:top-24 self-start">
    <div class="rounded-2xl bg-mint-100 p-6">
      <h2 class="font-semibold text-forest-900">Kıbrıs'a gelmeden ayırtın</h2>
      <p class="mt-2 text-sm text-ink-700">İlacın adını, kutu sayısını ve geliş tarihinizi yazın; stok ve fiyatı hemen bildirelim.</p>
      <a href="{wa_link("Merhaba, Türkiye'den geleceğim. İlaç ayırtmak istiyorum.")}" data-wa data-msg="Merhaba, Türkiye'den geleceğim. İlaç ayırtmak istiyorum.&#10;&#10;İlaç:&#10;Kutu sayısı:&#10;Geliş tarihi:" target="_blank" rel="noopener" class="mt-4 btn-wa w-full justify-center">{icon("wa", "w-5 h-5")} WhatsApp ile Ayırt</a>
    </div>
    <div class="rounded-2xl border border-mint-200 bg-white p-6 text-sm text-ink-700">
      <h2 class="font-semibold text-forest-900">Teslim adresi</h2>
      <p class="mt-2">{ADDRESS}</p>
      <p class="mt-2">Pzt–Cum 09:30–18:30 · Cmt 10:00–15:00 · Pazar kapalı</p>
      <a href="{MAPS}" target="_blank" rel="noopener" class="mt-3 inline-block link-arrow">Yol tarifi al {icon("arrow", "w-4 h-4")}</a>
    </div>
  </aside>
</section>
{cta_band(r)}
"""
    page(HUB, fit(TITLE_MAX, "Türkiye'de Bulunmayan Veteriner İlaçları – Kıbrıs'tan Temin", "Türkiye'de Bulunmayan Veteriner İlaçları"),
         "Librela, Palladia, Milteforan, Cytopoint gibi Türkiye'de bulmakta zorlanılan veteriner ilaçlarını Kıbrıs'a gelmeden ayırtın, Lefkoşa'da klinikten teslim alın.",
         body, [breadcrumb([("Ana Sayfa", ""), ("Türkiye'de Bulunmayan Veteriner İlaçları", HUB)]), item_list, faq_schema(faqs)], active=HUB)


def build_product(p):
    r = "../"
    url = f"urun/{p['slug']}.html"
    msg = f"Merhaba, {p['name']} ({p['size']}) sipariş etmek istiyorum."
    variant_select = ("" if not p.get("variants") else
        '<label class="block text-sm font-medium text-ink-700">Seçenek<select data-variant class="mt-1.5 block w-full rounded-xl border border-mint-200 bg-white px-3 py-2.5 text-ink-900">'
        + "".join(f'<option value="{esc(v["order"])}">{esc(v["label"])}</option>' for v in p["variants"]) + "</select></label>")
    faqs = product_faqs(p)
    guide = product_guide(p)
    sources = guide["sources"] if guide and guide.get("sources") else []
    sources_html = ("" if not sources else
        '<h2>Kaynaklar</h2><ol class="text-sm">' +
        "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in sources) + "</ol>" +
        (f'<p class="text-sm">Ayrıntılı bilgi: <a href="{r}blog/{guide["slug"]}.html">{guide["title"]}</a></p>' if guide else ""))
    related = ([x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]] +
               [x for x in PRODUCTS if x["cat"] != p["cat"]])[:3]
    schema = [
        breadcrumb([("Ana Sayfa", ""), ("Ürünler", "urunler.html"), (p["name"], url)]),
        {"@type": entity_type(p), "@id": f"{SITE}/{url}#product", "name": product_label(p), "description": p["short"],
         "url": f"{SITE}/{url}", "image": f"{SITE}/assets/img/urun/{img_file(p)}",
         "activeIngredient": p["active"],
         "disambiguatingDescription": " · ".join(x for x in (
             f"Kategori: {p['cat']}", f"Form: {p['form']}", f"Ambalaj: {p['size']}", f"Hedef tür: {p['species']}",
             f"Üretici: {p['maker']}" if p["maker"] else "") if x)},
        {"@type": "WebPage", "@id": f"{SITE}/{url}", "url": f"{SITE}/{url}", "name": product_label(p),
         "inLanguage": "tr-TR", "dateModified": PRODUCT_UPDATED, "mainEntity": {"@id": f"{SITE}/{url}#product"},
         **({"citation": [{"@type": "CreativeWork", "name": n, "url": u} for n, u in sources]} if sources else {})},
        faq_schema(faqs),
    ]
    benefits = "".join(f'<li class="flex gap-2.5">{icon("check", "w-5 h-5 text-forest-500 shrink-0 mt-0.5")}<span>{b}</span></li>' for b in p["uses"])
    desc = "".join(f"<p>{d}</p>" for d in p["desc"])
    rel_html = "".join(product_card(x, r) for x in related)
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("Ürünler", "urunler.html"), (p["name"], url)], r)}
<section class="mx-auto max-w-6xl px-4 pt-6 grid lg:grid-cols-2 gap-10 lg:gap-14 items-start">
  <figure>
    <div class="product-visual product-visual--lg"><img src="{r}assets/img/urun/{img_file(p)}" alt="{esc(product_label(p))} ambalaj görseli" width="600" height="450" class="w-full h-full object-contain"></div>
    {f'<figcaption class="mt-2 text-xs text-ink-500">{p["img_note"]}</figcaption>' if p["img_note"] else ''}
  </figure>
  <div>
    <p class="eyebrow">{p['cat']} · {p['form']}</p>
    <h1 class="mt-2 font-display text-4xl sm:text-5xl text-forest-900 leading-tight">{p['name']}</h1>
    <p class="mt-4 text-lg text-ink-700 leading-relaxed">{p['short']}</p>
    <p class="mt-3 text-sm text-ink-500">{BRAND} · Son güncelleme: <time datetime="{PRODUCT_UPDATED}">{trdate(PRODUCT_UPDATED)}</time></p>
    <dl class="mt-6 grid grid-cols-2 gap-3 text-sm">
      <div class="spec col-span-2"><dt>Etken madde</dt><dd>{p['active']}</dd></div>
      <div class="spec"><dt>Form</dt><dd>{p['form']}</dd></div>
      <div class="spec"><dt>Ambalaj</dt><dd>{p['size']}</dd></div>
      <div class="spec"><dt>Hedef tür</dt><dd>{p['species']}</dd></div>
      <div class="spec"><dt>Üretici</dt><dd>{p['maker'] or '–'}</dd></div>
    </dl>
    <div class="mt-6 rounded-2xl border border-mint-200 bg-white p-5" data-order data-product="{esc(p['name'])} ({esc(p['size'])})">
      <p class="font-semibold text-forest-900">Fiyat ve stok bilgisi WhatsApp'ta</p>
      {f'<div class="mt-4">{variant_select}</div>' if variant_select else ''}
      <div class="mt-4 flex flex-wrap items-center gap-3">
        <div class="qty" role="group" aria-label="Adet">
          <button type="button" data-qty="-1" aria-label="Adedi azalt">−</button>
          <input type="number" min="1" max="20" value="1" aria-label="Adet" data-qty-input>
          <button type="button" data-qty="1" aria-label="Adedi artır">+</button>
        </div>
        <a href="{wa_link(msg)}" data-wa-order target="_blank" rel="noopener" class="btn-wa grow justify-center text-base">{icon("wa", "w-5 h-5")} WhatsApp ile Sipariş Ver</a>
      </div>
      <p class="mt-3 text-xs text-ink-500">Butona tıkladığınızda ürün ve adet bilgisi hazır bir WhatsApp mesajı açılır; güncel fiyatı size hemen iletiriz. Kıbrıs'a gelmeden ayırtmak için geliş tarihinizi de yazın.</p>
    </div>
  </div>
</section>

<section class="mx-auto max-w-6xl px-4 mt-16 grid lg:grid-cols-[2fr_1fr] gap-10">
  <div class="prose-site">
    <div class="answer-box"><p class="answer-label">Kısaca</p><p>{product_summary(p)}</p></div>
    <h2>{p['name']} nedir?</h2>
    {desc}
    {product_facts_table(p, sources, r)}
    <h2>{p['name']} Türkiye'de var mı, nereden bulunur?</h2>
    <p>{availability_answer(p)}</p>
    <p>Türkiye'den gelecekseniz geliş tarihinizi ve ihtiyacınız olan kutu sayısını önceden yazmanız yeterli. Tedavi boyunca birden fazla kutu gerekiyorsa tek seferde ayırabiliriz. Türkiye'de bulmakta zorlanılan diğer ilaçlar için <a href="{r}turkiyede-bulunmayan-veteriner-ilaclari.html">Türkiye'de bulunmayan veteriner ilaçları</a> sayfamıza bakabilirsiniz.</p>
    <h2>{p['name']} ne için kullanılır?</h2>
    <ul class="!list-none !pl-0 space-y-2.5">{benefits}</ul>
    <h2>{p['name']} etken maddesi nedir?</h2>
    <p>{p['active']}</p>
    <h2>{p['name']} nasıl kullanılır?</h2>
    <p>Doz, uygulama yolu ve tedavi süresi hayvanın türüne, vücut ağırlığına ve klinik durumuna göre belirlenir. Ürünle birlikte gelen prospektüsü okuyunuz ve veteriner hekiminizin önerisine göre kullanınız.</p>
    <div class="note"><strong>Uyarılar:</strong> Yalnızca hayvanlarda kullanım içindir. Çocukların ulaşamayacağı yerde, ambalaj üzerinde belirtilen saklama koşullarında muhafaza ediniz. Son kullanma tarihi geçmiş ürünleri kullanmayınız.</div>
    <h2>Sık sorulan sorular</h2>
    <div class="grid gap-4 not-prose">{faq_block(faqs)}</div>
    {sources_html}
  </div>
  <aside class="space-y-6">
    <div class="rounded-2xl bg-mint-100 p-6">
      <h2 class="font-semibold text-forest-900">Sipariş süreci</h2>
      <ol class="mt-3 space-y-2 text-sm text-ink-700 list-decimal pl-5"><li>Adedi seçin, WhatsApp butonuna tıklayın.</li><li>Hazır mesajı gönderin.</li><li>Hazır olunca size haber verelim.</li><li>Klinikten teslim alın, ödemeyi orada yapın.</li></ol>
    </div>
    {related_posts_box(p["slug"], r)}
  </aside>
</section>

<section class="mx-auto max-w-6xl px-4 mt-20">
  <h2 class="section-title">Benzer ürünler</h2>
  <div class="mt-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{rel_html}</div>
</section>
"""
    label = product_label(p)
    active_name = p["active"].split("(")[0].strip()
    # Etken madde başlığa yalnızca tek bileşenliyse ve ürün adında zaten geçmiyorsa eklenir.
    with_active = ([f"{label} ({active_name}) – Kıbrıs'tan Temin | {BRAND}", f"{label} ({active_name}) – Kıbrıs'tan Temin"]
                   if "," not in active_name and active_name.lower() not in label.lower() else [])
    page(url,
         fit(TITLE_MAX, *with_active, f"{label} – Kıbrıs'tan Temin | {BRAND}", f"{label} – Kıbrıs'tan Temin", f"{label} | {BRAND}", label),
         fit(DESC_MAX, f"{label} Türkiye'de bulunamıyor mu? {p['short']} WhatsApp'tan ayırtın, Lefkoşa'da klinikten teslim alın.",
             f"{label} Türkiye'de bulunamıyor mu? WhatsApp'tan ayırtın, Kıbrıs'ta klinikten teslim alın. {p['short']}",
             f"{label}. {p['short']} WhatsApp'tan sipariş, Lefkoşa'da klinikten teslim.", f"{label}. {p['short']}", p["short"]),
         body, schema, og_type="product", active="urunler.html", image=img_url(p))


def related_posts_box(slug, r):
    posts = posts_for_product(slug)
    if not posts:
        return ""
    items = "".join(f'<li><a href="{r}blog/{x["slug"]}.html" class="font-medium text-ink-900 hover:text-forest-700">{x["title"]}</a></li>' for x in posts)
    return f"""<div class="rounded-2xl border border-mint-200 bg-white p-6">
      <h2 class="font-semibold text-forest-900">İlgili yazılar</h2>
      <ul class="mt-3 space-y-3 text-sm leading-snug">{items}</ul>
    </div>"""


def build_blog_index():
    r = ""
    cards = "".join(post_card(x, r) for x in POSTS)
    blog_schema = {"@type": "Blog", "@id": SITE + "/blog.html#blog", "name": f"{BRAND} Blog", "url": SITE + "/blog.html",
                   "inLanguage": "tr-TR", "publisher": {"@id": SITE + "/#org"},
                   "blogPost": [{"@type": "BlogPosting", "headline": x["title"], "url": f"{SITE}/blog/{x['slug']}.html", "datePublished": x["date"],
                                  "dateModified": x.get("updated", x["date"]), "author": {"@id": SITE + "/#org"},
                                  "image": next((img_url(PBY[s]) for s in x["products"] if img_url(PBY[s])), f"{SITE}/{OG_IMAGE}")} for x in POSTS]}
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("Rehberler", "blog.html")], r)}
<section class="mx-auto max-w-6xl px-4 pt-6">
  <h1 class="font-display text-4xl sm:text-5xl text-forest-900">Köpek ve Kedi Sağlığı Rehberleri</h1>
  <p class="mt-4 text-lg text-ink-700 max-w-2xl">Köpek ve kedilerde sık görülen sağlık sorunları, belirtiler, tedavi seçenekleri ve ilaçların doğru saklanması üzerine anlaşılır rehberler.</p>
  <h2 class="sr-only">Tüm rehberler</h2>
  <div class="mt-10 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{cards}</div>
  <p class="mt-10 text-sm text-ink-500 max-w-3xl">Yazılar genel bilgilendirme amaçlıdır; veteriner hekim muayenesi, teşhis veya tedavi yerine geçmez.</p>
</section>
{cta_band(r)}
"""
    page("blog.html", f"Blog – Köpek ve Kedi Sağlığı Rehberleri | {BRAND}",
         "Köpek ve kedi sağlığı rehberleri ve katalogdaki her veteriner ilacı için ayrıntılı bilgi: ne işe yarar, nasıl etki eder, nelere dikkat edilir.",
         body, [breadcrumb([("Ana Sayfa", ""), ("Rehberler", "blog.html")]), blog_schema], active="blog.html")


def build_post(post):
    r = "../"
    url = f"blog/{post['slug']}.html"
    updated = post.get("updated", post["date"])
    reviewed_line = (f'<p class="!mt-1 text-sm text-ink-500">Tıbbi gözden geçirme: <a href="{REVIEWER["url"]}" rel="noopener">{REVIEWER["name"]}</a>, {REVIEWER["title"]}</p>'
                     if post["slug"] in REVIEWED else "")
    post = dict(post, sections=list(post["sections"]))
    ilac_slugs = {x["slug"] for x in ILAC_POSTS}
    if post["slug"] in ilac_slugs and post["products"]:
        main = PBY[post["products"][0]]
        post["sections"].append((f"{main['name']} Türkiye'de var mı, nereden bulunur?",
            f'<p>{availability_answer(main)}</p><p>Ürün bilgileri ve sipariş için <a href="{r}urun/{main["slug"]}.html">{main["name"]} ürün sayfasına</a>, '
            f'Türkiye\'de bulmakta zorlanılan diğer ilaçlar için <a href="{r}{HUB}">Türkiye\'de bulunmayan veteriner ilaçları</a> sayfasına bakabilirsiniz.</p>'))
    toc = "".join(f'<li><a href="#{anchor(h)}" class="hover:text-forest-700">{h}</a></li>' for h, _ in post["sections"])
    sources_html = ("" if not post.get("sources") else
        '<h2 id="kaynaklar">Kaynaklar</h2><ol class="text-sm">' +
        "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in post["sources"]) + "</ol>")
    sections = "".join(f'<h2 id="{anchor(h)}">{h}</h2>\n{b}\n' for h, b in post["sections"])
    prods = [PBY[s] for s in dict.fromkeys(post["products"])]
    prod_html = "".join(product_card(x, r) for x in prods)
    post_img = next((img_url(x) for x in prods if img_url(x)), None)
    others = [x for x in POSTS if x["slug"] != post["slug"]]
    others = ([x for x in others if x["cat"] == post["cat"]] + [x for x in others if x["cat"] != post["cat"]])[:3]
    schema = [
        breadcrumb([("Ana Sayfa", ""), ("Rehberler", "blog.html"), (post["title"], url)]),
        {"@type": "BlogPosting", "@id": f"{SITE}/{url}#post", "headline": post["title"], "description": post["desc"],
         "datePublished": post["date"], "dateModified": updated, "inLanguage": "tr-TR",
         "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
         "mainEntityOfPage": f"{SITE}/{url}", "image": post_img or f"{SITE}/{OG_IMAGE}",
         "articleSection": post["cat"], "isPartOf": {"@id": SITE + "/blog.html#blog"},
         "mentions": [{"@type": entity_type(x), "name": x["name"], "url": f"{SITE}/urun/{x['slug']}.html"} for x in prods],
         **({"citation": [{"@type": "CreativeWork", "name": n, "url": u} for n, u in post["sources"]]} if post.get("sources") else {})},
        faq_schema(post["faqs"]),
    ]
    if post.get("compared"):
        # Karşılaştırma yazıları: karşılaştırılan seçenekler ItemList olarak (yapay zeka motorları için).
        # Katalogdaki ilaç ürün sayfasına bağlanır; katalogda olmayan ilaç/işlem yalnızca adıyla.
        def compared_item(name, active, slug):
            if active is None:
                return {"@type": "MedicalProcedure", "name": name}
            item = {"@type": "Substance", "name": name, "activeIngredient": active}
            if slug:
                item["url"] = f"{SITE}/urun/{slug}.html"
            return item
        schema.append({"@type": "ItemList", "@id": f"{SITE}/{url}#karsilastirma",
                       "name": f"{post['title']}: karşılaştırılan seçenekler",
                       "itemListOrder": "https://schema.org/ItemListUnordered",
                       "numberOfItems": len(post["compared"]),
                       "itemListElement": [{"@type": "ListItem", "position": i, "item": compared_item(*c)}
                                           for i, c in enumerate(post["compared"], 1)]})
    if post["slug"] in REVIEWED:
        schema.append({"@type": "WebPage", "@id": f"{SITE}/{url}", "url": f"{SITE}/{url}", "lastReviewed": updated,
                       "reviewedBy": {"@type": "Person", "name": REVIEWER["name"], "jobTitle": REVIEWER["title"], "url": REVIEWER["url"]}})
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("Rehberler", "blog.html"), (post["title"], url)], r)}
<article class="mx-auto max-w-6xl px-4 pt-6 grid lg:grid-cols-[2fr_1fr] gap-12">
  <div class="prose-site max-w-3xl">
    <p class="eyebrow">{post['cat']}</p>
    <h1 class="font-display !text-4xl sm:!text-5xl !mt-2 leading-tight">{post['title']}</h1>
    <p class="!mt-4 text-sm text-ink-500">{BRAND} · Son güncelleme: <time datetime="{updated}">{trdate(updated)}</time> · {read_minutes(post)} dk okuma</p>
    {reviewed_line}
    <div class="answer-box mt-6"><p class="answer-label">Kısaca</p><p>{post['summary']}</p></div>
    {sections}
    <div class="note"><strong>Önemli:</strong> Bu yazı genel bilgilendirme amaçlıdır ve veteriner hekim muayenesi, teşhis veya tedavi yerine geçmez. İlaç seçimi, doz ve tedavi süresi için veteriner hekiminize danışınız.</div>
    <h2 id="sikca-sorulan-sorular">Sıkça Sorulan Sorular</h2>
    <div class="grid gap-4 not-prose">{faq_block(post["faqs"])}</div>
    {sources_html}
  </div>
  <aside class="space-y-6 lg:sticky lg:top-24 self-start">
    <nav class="rounded-2xl border border-mint-200 bg-white p-6" aria-label="İçindekiler">
      <h2 class="font-semibold text-forest-900">İçindekiler</h2>
      <ol class="mt-3 space-y-2 text-sm text-ink-700 list-decimal pl-5">{toc}<li><a href="#sikca-sorulan-sorular" class="hover:text-forest-700">Sıkça Sorulan Sorular</a></li></ol>
    </nav>
    <div class="rounded-2xl bg-mint-100 p-6">
      <h2 class="font-semibold text-forest-900">Sorunuz mu var?</h2>
      <p class="mt-2 text-sm text-ink-700">Ürünler, stok ve teslim alma için WhatsApp'tan yazın.</p>
      <a href="{wa_link('Merhaba, blog yazınızla ilgili bir sorum var.')}" data-wa data-msg="Merhaba, “{esc(post['title'])}” yazınızla ilgili bir sorum var." target="_blank" rel="noopener" class="mt-4 btn-wa w-full justify-center">{icon("wa", "w-5 h-5")} WhatsApp</a>
    </div>
  </aside>
</article>

<section class="mx-auto max-w-6xl px-4 mt-20">
  <h2 class="section-title">Yazıda geçen ürünler</h2>
  <div class="mt-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{prod_html}</div>
</section>

<section class="mx-auto max-w-6xl px-4 mt-20">
  <div class="flex flex-wrap items-end justify-between gap-4">
    <h2 class="section-title">Diğer yazılar</h2>
    <a href="{r}blog.html" class="link-arrow">Tüm yazılar {icon("arrow", "w-4 h-4")}</a>
  </div>
  <div class="mt-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{"".join(post_card(x, r) for x in others)}</div>
</section>
"""
    page(url, fit(TITLE_MAX, f"{post['seo_title']} | {BRAND}", post["seo_title"]), post["desc"], body, schema,
         og_type="article", active="blog.html", image=post_img)


def build_faq():
    r = ""
    all_items = [qa for _, items in FAQ for qa in items]
    jump = "".join(f'<a href="#{i}" class="chip">{c}</a>' for i, (c, _) in enumerate(FAQ))
    groups = "".join(f"""<section id="{i}" class="scroll-mt-24 mt-14" aria-labelledby="g{i}">
  <h2 id="g{i}" class="font-display text-2xl sm:text-3xl text-forest-900">{c}</h2>
  <div class="mt-6 grid md:grid-cols-2 gap-4">{faq_block(items)}</div>
</section>""" for i, (c, items) in enumerate(FAQ))
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("Sıkça Sorulan Sorular", "sss.html")], r)}
<section class="mx-auto max-w-6xl px-4 pt-6">
  <h1 class="font-display text-4xl sm:text-5xl text-forest-900">Sıkça Sorulan Sorular</h1>
  <p class="mt-4 text-lg text-ink-700 max-w-2xl">Sipariş, teslim alma, ödeme ve ürün kullanımı hakkında tüm cevaplar tek sayfada. Aradığınızı bulamazsanız WhatsApp'tan bize yazın.</p>
  <nav class="mt-8 flex flex-wrap gap-2" aria-label="Soru kategorileri">{jump}</nav>
  {groups}
</section>
{cta_band(r)}
"""
    page("sss.html", f"SSS – Sipariş, Teslim Alma ve Ödeme | {BRAND}",
         "WhatsApp ile sipariş, klinikten teslim alma, ödeme yöntemleri, iade ve ürün kullanımı hakkında sıkça sorulan soruların cevapları.",
         body, [breadcrumb([("Ana Sayfa", ""), ("Sıkça Sorulan Sorular", "sss.html")]), faq_schema(all_items)], active="sss.html")


def build_about():
    r = ""
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("Hakkımızda", "hakkimizda.html")], r)}
<section class="mx-auto max-w-6xl px-4 pt-6 grid lg:grid-cols-[2fr_1fr] gap-12">
  <div class="prose-site max-w-3xl">
    <h1 class="font-display !text-4xl sm:!text-5xl !mt-0">Hakkımızda</h1>
    <p class="text-lg">{BRAND}; köpek ve kediler için veteriner ilaçlarını ve tamamlayıcı ürünleri güvenilir bilgilerle tanıtan ve siparişleri WhatsApp üzerinden hızlıca ulaştıran bir sağlık ürünleri platformudur.</p>
    <h2>Neden {BRAND}?</h2>
    <ul>
      <li><strong>Orijinal ürün:</strong> Tüm ürünler yetkili distribütörlerden temin edilir.</li>
      <li><strong>Kişisel iletişim:</strong> Sipariş ve sorularınızı gerçek bir kişiyle, WhatsApp üzerinden konuşursunuz.</li>
      <li><strong>Klinikten teslim:</strong> Siparişiniz hazır olunca haber verilir, kliniğimizden teslim alırsınız.</li>
      <li><strong>Doğru bilgi:</strong> Ürün sayfalarındaki bilgiler anlaşılır ve sorumlu bir dille hazırlanır; veteriner hekim tavsiyesi yerine geçmez.</li>
    </ul>
    <h2>Editoryal ilkelerimiz</h2>
    <p>Ürün sayfalarımızdaki bilgiler genel bilgilendirme amacı taşır ve ürünlerin onaylı kullanım alanlarına dayanır. Abartılı beyanlardan kaçınırız; doz ve tedavi kararı her zaman veteriner hekime aittir.</p>
    <h2>Şirket bilgileri</h2>
    <p>Unvan: Animare Veteriner Kliniği<br>Adres: {ADDRESS}<br>E-posta: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Telefon / WhatsApp: {PHONE}</p>
  </div>
  <aside class="rounded-2xl bg-mint-100 p-6 self-start">
    <h2 class="font-semibold text-forest-900">Bize ulaşın</h2>
    <p class="mt-2 text-sm text-ink-700">Pzt–Cum 09:30–18:30<br>Cmt 10:00–15:00 · Pazar kapalı</p>
    <a href="{wa_link('Merhaba, bilgi almak istiyorum.')}" data-wa data-msg="Merhaba, bilgi almak istiyorum." target="_blank" rel="noopener" class="mt-4 btn-wa w-full justify-center">{icon("wa", "w-5 h-5")} WhatsApp</a>
  </aside>
</section>
"""
    page("hakkimizda.html", f"Hakkımızda – Animare Veteriner Kliniği | {BRAND}",
         f"{BRAND}, Gönyeli / Lefkoşa'daki Animare Veteriner Kliniği'nin ilaç kataloğudur. Orijinal veteriner ilaçları, WhatsApp ile sipariş ve editoryal ilkelerimiz.",
         body, [breadcrumb([("Ana Sayfa", ""), ("Hakkımızda", "hakkimizda.html")]),
                {"@type": "AboutPage", "url": SITE + "/hakkimizda.html", "about": {"@id": SITE + "/#org"}}], active="hakkimizda.html")


def build_contact():
    r = ""
    body = f"""
{crumbs([("Ana Sayfa", "index.html"), ("İletişim", "iletisim.html")], r)}
<section class="mx-auto max-w-6xl px-4 pt-6">
  <h1 class="font-display text-4xl sm:text-5xl text-forest-900">İletişim</h1>
  <p class="mt-4 text-lg text-ink-700 max-w-2xl">En hızlı iletişim kanalımız WhatsApp'tır. Sipariş, stok ve ürün sorularınız için bize yazın.</p>
  <div class="mt-10 grid md:grid-cols-3 gap-6">
    <a href="{wa_link('Merhaba, bilgi almak istiyorum.')}" data-wa data-msg="Merhaba, bilgi almak istiyorum." target="_blank" rel="noopener" class="contact-card bg-forest-900 text-white hover:bg-forest-700">
      {icon("wa", "w-8 h-8 text-wa")}<h2 class="mt-4 font-semibold text-lg">WhatsApp</h2><p class="text-mint-100/90">{PHONE}</p><p class="mt-2 text-sm text-mint-100/70">Ortalama yanıt: 15 dk</p>
    </a>
    <a href="mailto:{EMAIL}" class="contact-card bg-white border border-mint-200 hover:border-forest-500">
      {icon("chat", "w-8 h-8 text-forest-500")}<h2 class="mt-4 font-semibold text-lg">E-posta</h2><p class="text-ink-700">{EMAIL}</p><p class="mt-2 text-sm text-ink-500">1 iş günü içinde yanıt</p>
    </a>
    <div class="contact-card bg-white border border-mint-200">
      {icon("info", "w-8 h-8 text-forest-500")}<h2 class="mt-4 font-semibold text-lg">Teslim adresi ve saatler</h2><p class="text-ink-700">{ADDRESS}</p><p class="mt-2 text-sm text-ink-500">Pzt–Cum 09:30–18:30<br>Cmt 10:00–15:00 · Pazar kapalı</p><a href="{MAPS}" target="_blank" rel="noopener" class="mt-3 link-arrow text-sm">Yol tarifi al {icon("arrow", "w-4 h-4")}</a>
    </div>
  </div>
  <div class="mt-10 max-w-xl rounded-2xl border border-mint-200 bg-white p-6 sm:p-8">
    <h2 class="font-display text-2xl text-forest-900">Çalışma saatleri</h2>
    <p class="mt-1 text-sm text-ink-500">Siparişlerinizi bu saatlerde klinikten teslim alabilirsiniz.</p>
    <table class="mt-5 w-full text-[15px]">
      <tbody class="divide-y divide-mint-100">
        <tr><th scope="row" class="py-2.5 text-left font-normal text-ink-500">Pazartesi</th><td class="py-2.5 text-right font-semibold">09:30 – 18:30</td></tr>
        <tr><th scope="row" class="py-2.5 text-left font-normal text-ink-500">Salı</th><td class="py-2.5 text-right font-semibold">09:30 – 18:30</td></tr>
        <tr><th scope="row" class="py-2.5 text-left font-normal text-ink-500">Çarşamba</th><td class="py-2.5 text-right font-semibold">09:30 – 18:30</td></tr>
        <tr><th scope="row" class="py-2.5 text-left font-normal text-ink-500">Perşembe</th><td class="py-2.5 text-right font-semibold">09:30 – 18:30</td></tr>
        <tr><th scope="row" class="py-2.5 text-left font-normal text-ink-500">Cuma</th><td class="py-2.5 text-right font-semibold">09:30 – 18:30</td></tr>
        <tr><th scope="row" class="py-2.5 text-left font-normal text-ink-500">Cumartesi</th><td class="py-2.5 text-right font-semibold">10:00 – 15:00</td></tr>
        <tr><th scope="row" class="py-2.5 text-left font-normal text-ink-500">Pazar</th><td class="py-2.5 text-right font-semibold text-[#a36a00]">Kapalı</td></tr>
      </tbody>
    </table>
  </div>
</section>
"""
    page("iletisim.html", f"İletişim – WhatsApp Sipariş Hattı | {BRAND}",
         f"{BRAND} iletişim bilgileri: WhatsApp sipariş hattı, e-posta, Gönyeli / Lefkoşa'daki klinik adresimiz, yol tarifi ve çalışma saatleri.",
         body, [breadcrumb([("Ana Sayfa", ""), ("İletişim", "iletisim.html")]),
                {"@type": "ContactPage", "url": SITE + "/iletisim.html", "about": {"@id": SITE + "/#org"}}], active="iletisim.html")


# --------------------------------------------------------------------------- static files
def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


CAT_COLORS = {
    "Anestezi": ("#6a8fd8", "#e3ebfb"), "Üroloji": ("#f5b83d", "#fff3d6"),
    "Dermatoloji ve Kulak": ("#1b7f6a", "#e2f1e8"), "Antiviral ve Bağışıklık": ("#7b6bc9", "#ece8fb"),
    "Gastroenteroloji ve Karaciğer": ("#ef8f2f", "#fdebd6"), "Ağrı ve Osteoartrit": ("#3aa0a8", "#ddf2f3"),
    "Onkoloji": ("#d65a7a", "#fbe1e8"), "Endokrin ve Üreme": ("#0f5c4d", "#e2f1e8"),
    "Antiparaziter": ("#e8794a", "#fde6da"),
}

def product_svg(p):
    """Gerçek görseli olmayan ürünler için sade ambalaj çizimi."""
    c, bg = CAT_COLORS.get(p["cat"], ("#1776ff", "#dfeaff"))
    words = p["name"].split(" ")
    l1, l2 = words[0], " ".join(words[1:])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img" aria-label="{esc(p['name'])}">
<rect width="400" height="300" fill="{bg}"/>
<circle cx="335" cy="55" r="70" fill="#fff" opacity=".5"/><circle cx="55" cy="262" r="50" fill="#fff" opacity=".45"/>
<ellipse cx="200" cy="262" rx="120" ry="9" fill="#1a2332" opacity=".12"/>
<path d="M95 78 L125 52 H325 L295 78 Z" fill="{c}" opacity=".75"/>
<path d="M295 78 L325 52 V230 L295 256 Z" fill="{c}" opacity=".55"/>
<rect x="95" y="78" width="200" height="178" rx="4" fill="#fff"/>
<rect x="95" y="78" width="200" height="34" fill="{c}"/>
<text x="195" y="101" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="1.5" fill="#fff">{esc((p['maker'] or 'VETERİNER').upper())}</text>
<text x="195" y="158" text-anchor="middle" font-family="Georgia,serif" font-size="24" font-weight="600" fill="#1a2332">{esc(l1)}</text>
<text x="195" y="182" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#3f4a5c">{esc(l2)}</text>
<text x="195" y="214" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="{c}">{esc(p['size'])}</text>
<text x="195" y="238" text-anchor="middle" font-family="Arial,sans-serif" font-size="10" fill="#6b7280">{esc(p['form'])}</text>
</svg>"""



HERO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 480">
<circle cx="270" cy="240" r="210" fill="#dfeaff"/>
<circle cx="270" cy="240" r="150" fill="#c3d9ff"/>
<g transform="rotate(-18 200 220)"><rect x="120" y="190" width="170" height="64" rx="32" fill="#fff"/><path d="M205 190h53a32 32 0 0 1 0 64h-53z" fill="#f0a500"/></g>
<rect x="270" y="120" width="120" height="44" rx="10" fill="#1a2332"/>
<rect x="250" y="158" width="160" height="210" rx="30" fill="#1261d4"/>
<rect x="272" y="220" width="116" height="84" rx="10" fill="#f8fafc"/>
<path d="M330 236v52M304 262h52" stroke="#1776ff" stroke-width="12" stroke-linecap="round"/>
<circle cx="140" cy="350" r="26" fill="#f5b83d"/><circle cx="190" cy="380" r="18" fill="#fff"/><circle cx="430" cy="110" r="20" fill="#f0a500" opacity=".85"/>
<g transform="translate(360 330)"><rect width="130" height="64" rx="18" fill="#fff"/><circle cx="32" cy="32" r="18" fill="#25d366"/><path d="M24 33l5 5 10-11" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="58" y="22" width="56" height="8" rx="4" fill="#c3d9ff"/><rect x="58" y="36" width="38" height="8" rx="4" fill="#dfeaff"/></g>
</svg>"""


CSS = r"""/* Avrupa İlaç – Tailwind kaynak dosyası. Derleme: npm run build:css -> assets/css/site.css */
@import "tailwindcss";
@source "../../_kaynak";

@theme static {
  --font-sans: "Plus Jakarta Sans", ui-sans-serif, system-ui, sans-serif;
  --font-display: "Fraunces", Georgia, serif;
  --color-ink-900: #1a2332; --color-ink-700: #3f4a5c; --color-ink-500: #6b7280;
  --color-forest-900: #1a2332; --color-forest-700: #1261d4; --color-forest-500: #1776ff;
  --color-mint-50: #eff6ff; --color-mint-100: #dfeaff; --color-mint-200: #c3d9ff;
  --color-cream: #f8fafc; --color-coral: #f0a500; --color-wa: #25d366; --color-wa-dark: #128c4a;
}

/* Özel bileşen stilleri */
html { scroll-behavior: smooth; }
body { font-feature-settings: "ss01"; }
.font-display, .section-title, .prose-site h2 { font-variation-settings: "opsz" 96; letter-spacing: -0.015em; font-variant-numeric: lining-nums; }

.skip-link { position: absolute; left: -999px; top: 8px; z-index: 100; background: #1261d4; color: #fff; padding: .5rem 1rem; border-radius: .5rem; }
.skip-link:focus { left: 8px; }
:focus-visible { outline: 3px solid #1776ff; outline-offset: 2px; border-radius: 6px; }

.nav-link { padding: .5rem .75rem; border-radius: .6rem; color: #3f4a5c; font-weight: 500; transition: background .15s, color .15s; }
.nav-link:hover { background: #dfeaff; color: #1a2332; }
.nav-link.is-active { color: #1a2332; background: #dfeaff; }

.btn-wa, .btn-ghost { display: inline-flex; align-items: center; gap: .5rem; font-weight: 600; border-radius: 999px; padding: .85rem 1.4rem; transition: transform .15s, box-shadow .15s, background .15s; }
.btn-wa { background: #25d366; color: #06301b; box-shadow: 0 6px 18px -6px rgba(37,211,102,.6); }
.btn-wa:hover { background: #1fbe5a; transform: translateY(-1px); box-shadow: 0 10px 24px -8px rgba(37,211,102,.7); }
.btn-ghost { border: 1.5px solid #1261d4; color: #1261d4; }
.btn-ghost:hover { background: #1261d4; color: #fff; }
.link-arrow { display: inline-flex; align-items: center; gap: .4rem; font-weight: 600; color: #1261d4; }
.link-arrow:hover { gap: .65rem; }

.eyebrow { font-size: .8rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #1261d4; }
.section-title { margin-top: .4rem; font-family: var(--font-display); font-size: clamp(1.9rem, 3.2vw, 2.6rem); line-height: 1.1; color: #1a2332; letter-spacing: -0.015em; }

.hero { background: radial-gradient(1200px 500px at 85% -10%, #dfeaff 0%, transparent 60%), linear-gradient(#f8fafc, #f8fafc); }
.hero-art img { filter: drop-shadow(0 30px 40px rgba(26,35,50,.12)); }

.feature { display: flex; gap: 1rem; align-items: flex-start; background: #fff; border: 1px solid #dfeaff; border-radius: 1.25rem; padding: 1.25rem 1.35rem; box-shadow: 0 10px 30px -20px rgba(26,35,50,.35); }

.steps li { position: relative; background: #fff; border: 1px solid #dfeaff; border-radius: 1.25rem; padding: 1.6rem; }
.step-n { display: inline-grid; place-items: center; width: 2.4rem; height: 2.4rem; border-radius: 999px; background: #1261d4; color: #fff; font-weight: 700; margin-bottom: .9rem; }

.product-card { display: flex; flex-direction: column; width: 100%; background: #fff; border: 1px solid #dfeaff; border-radius: 1.25rem; overflow: hidden; transition: transform .2s, box-shadow .2s; }
.product-card:hover { transform: translateY(-3px); box-shadow: 0 20px 40px -24px rgba(26,35,50,.45); }
.product-visual { aspect-ratio: 4 / 3; background: #eff6ff; overflow: hidden; }
.product-visual--lg { border-radius: 1.5rem; border: 1px solid #dfeaff; }
.product-card:hover .product-visual img { transform: scale(1.03); }
.product-visual img { transition: transform .35s; }

.post-card { background: #fff; border: 1px solid #dfeaff; border-radius: 1.25rem; padding: 1.6rem; transition: border-color .2s; }
.post-card:hover { border-color: #1776ff; }

/* SSS: akordeon değil, tüm cevaplar açık */
.faq-item { background: #fff; border: 1px solid #dfeaff; border-left: 4px solid #1776ff; border-radius: 1rem; padding: 1.25rem 1.35rem; }
.faq-q { font-weight: 700; font-size: 1.05rem; color: #1a2332; line-height: 1.35; margin: 0; }
.faq-a { margin-top: .55rem; color: #3f4a5c; line-height: 1.7; font-size: .95rem; }

.chip { display: inline-flex; align-items: center; padding: .5rem 1rem; border-radius: 999px; border: 1px solid #c3d9ff; background: #fff; color: #3f4a5c; font-weight: 500; font-size: .9rem; cursor: pointer; transition: all .15s; }
.chip:hover { border-color: #1776ff; color: #1a2332; }
.chip.is-active { background: #1261d4; border-color: #1261d4; color: #fff; }
.chip { gap: .4rem; }
.chip-n { font-size: .75rem; font-weight: 700; padding: .05rem .45rem; border-radius: 999px; background: #dfeaff; color: #1261d4; }
.chip.is-active .chip-n { background: #fff; color: #1261d4; }
.filter-label { min-width: 4.5rem; font-size: .75rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: #6b7280; }

.spec { background: #fff; border: 1px solid #dfeaff; border-radius: .9rem; padding: .7rem .85rem; }
.spec dt { font-size: .75rem; color: #6b7280; }
.spec dd { font-weight: 600; margin: 0; }

.qty { display: inline-flex; align-items: center; border: 1.5px solid #c3d9ff; border-radius: 999px; overflow: hidden; background: #fff; }
.qty button { width: 2.6rem; height: 2.9rem; font-size: 1.25rem; color: #1261d4; }
.qty button:hover { background: #dfeaff; }
.qty input { width: 2.8rem; text-align: center; font-weight: 600; border: 0; outline: none; -moz-appearance: textfield; appearance: textfield; background: transparent; }
.qty input::-webkit-outer-spin-button, .qty input::-webkit-inner-spin-button { -webkit-appearance: none; margin: 0; }

.cta-band { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 2rem; padding: 2.75rem; border-radius: 1.75rem; background: radial-gradient(600px 240px at 90% 0%, #1776ff 0%, transparent 70%), #1a2332; }

.contact-card { display: block; border-radius: 1.25rem; padding: 1.75rem; transition: all .2s; }

/* Blog / içerik tipografisi */
.prose-site { color: #3f4a5c; line-height: 1.8; font-size: 1.05rem; }
.prose-site table { width: 100%; margin: 1.5rem 0; border-collapse: separate; border-spacing: 0; font-size: .925rem; border: 1px solid #c3d9ff; border-radius: 1rem; overflow: hidden; background: #fff; }
.prose-site thead th { background: #dfeaff; color: #1a2332; font-weight: 600; text-align: left; padding: .7rem .9rem; }
.prose-site tbody td { padding: .7rem .9rem; border-top: 1px solid #dfeaff; vertical-align: top; line-height: 1.5; }
.prose-site h1 { color: #1a2332; }
.prose-site h2 { font-family: var(--font-display); font-size: 1.7rem; line-height: 1.2; color: #1a2332; margin: 2.4rem 0 .8rem; letter-spacing: -0.01em; scroll-margin-top: 6rem; }
.prose-site h3 { font-weight: 700; color: #1a2332; margin: 1.6rem 0 .5rem; }
.prose-site p { margin: 0 0 1.1rem; }
.prose-site ul { list-style: disc; padding-left: 1.4rem; margin: 0 0 1.2rem; }
.prose-site ol { list-style: decimal; padding-left: 1.4rem; margin: 0 0 1.2rem; }
.prose-site li { margin: .35rem 0; }
.prose-site strong { color: #1a2332; }
.prose-site a { color: #1261d4; text-decoration: underline; text-underline-offset: 3px; }
.prose-site .faq-item p { margin: .55rem 0 0; }
.note { background: #fff7ed; border: 1px solid #fde3a7; border-radius: 1rem; padding: 1rem 1.2rem; margin: 1.6rem 0; font-size: .95rem; }
.answer-box { background: #dfeaff; border-radius: 1.1rem; padding: 1.25rem 1.4rem; margin-bottom: 2rem; }
.answer-box p { margin: 0; color: #1a2332; }
.answer-label { font-size: .75rem !important; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #1261d4 !important; margin-bottom: .35rem !important; }

/* Sabit WhatsApp butonu */
.wa-float { position: fixed; right: 1.1rem; bottom: 1.1rem; z-index: 50; display: inline-flex; align-items: center; gap: .5rem; background: #25d366; color: #fff; padding: .85rem; border-radius: 999px; box-shadow: 0 12px 30px -8px rgba(18,140,74,.6); transition: transform .2s; }
.wa-float:hover { transform: scale(1.05); }
.wa-float::before { content: ""; position: absolute; inset: 0; border-radius: inherit; background: #25d366; z-index: -1; animation: wa-pulse 2.4s infinite; }
.wa-float-label { display: none; font-weight: 700; padding-right: .35rem; }
@media (min-width: 640px) { .wa-float { padding: .8rem 1.2rem .8rem .9rem; } .wa-float-label { display: inline; } }
@keyframes wa-pulse { 0% { transform: scale(1); opacity: .55; } 80%, 100% { transform: scale(1.35); opacity: 0; } }
@media (prefers-reduced-motion: reduce) { *, *::before { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }

/* Çerez izni bandı */
.consent { position: fixed; left: 1rem; bottom: 1rem; z-index: 60; max-width: 24rem; background: #fff; border: 1px solid #c3d9ff; border-radius: 1rem; padding: 1rem 1.1rem; box-shadow: 0 16px 40px -20px rgba(26,35,50,.45); font-size: .875rem; color: #1a2332; }
.consent[hidden] { display: none; }
.consent-actions { margin-top: .75rem; display: flex; gap: .5rem; justify-content: flex-end; }
@media (max-width: 640px) { .consent { left: .75rem; right: .75rem; bottom: 5.5rem; max-width: none; } }

@media print { header, footer, .wa-float, .consent, .cta-band { display: none !important; } }
"""

JS = r"""/* Avrupa İlaç – menü, WhatsApp sipariş bağlantıları, filtre */
(function () {
  var WA = window.WA_NUMBER;
  function waLink(text) { return "https://wa.me/" + WA + "?text=" + encodeURIComponent(text); }

  // Mobil menü
  var toggle = document.querySelector("[data-menu-toggle]");
  var menu = document.getElementById("mobil-menu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("hidden") === false;
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Menüyü kapat" : "Menüyü aç");
    });
  }

  // Genel WhatsApp linkleri (data-msg ile; sayfa adresini ekler)
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    var msg = a.getAttribute("data-msg") || "Merhaba";
    a.href = waLink(msg + "\n\nSayfa: " + location.href.split("#")[0]);
  });

  // Ürün sayfası: adet seçimi + sipariş mesajı
  document.querySelectorAll("[data-order]").forEach(function (box) {
    var input = box.querySelector("[data-qty-input]");
    var link = box.querySelector("[data-wa-order]");
    var sel = box.querySelector("[data-variant]");
    function update() {
      var q = Math.min(20, Math.max(1, parseInt(input.value, 10) || 1));
      input.value = q;
      var product = sel ? sel.value : box.getAttribute("data-product");
      link.href = waLink("Merhaba, sipariş vermek istiyorum.\n\nÜrün: " + product + "\nAdet: " + q + "\n\nSayfa: " + location.href.split("#")[0]);
    }
    if (sel) sel.addEventListener("change", update);
    box.querySelectorAll("[data-qty]").forEach(function (b) {
      b.addEventListener("click", function () { input.value = (parseInt(input.value, 10) || 1) + parseInt(b.getAttribute("data-qty"), 10); update(); });
    });
    input.addEventListener("input", update);
    update();
  });

  // Ürün filtresi: tür (kedi/köpek) + kategori
  var grid = document.querySelector("[data-product-grid]");
  if (grid) {
    var state = { tur: "all", cat: "all" };
    var countEl = document.querySelector("[data-result-count]");
    var emptyEl = document.querySelector("[data-empty]");
    function setActive(attr, val) {
      document.querySelectorAll("[" + attr + "]").forEach(function (c) {
        var on = c.getAttribute(attr) === val;
        c.classList.toggle("is-active", on);
        c.setAttribute("aria-pressed", String(on));
      });
    }
    function turOk(item) {
      return state.tur === "all" || (" " + item.getAttribute("data-species") + " ").indexOf(" " + state.tur + " ") > -1;
    }
    // Seçili türde ürünü olmayan kategori butonlarını gizle
    function syncCats() {
      var has = {};
      grid.querySelectorAll("[data-cat]").forEach(function (item) { if (turOk(item)) has[item.getAttribute("data-cat")] = true; });
      document.querySelectorAll("[data-filter]").forEach(function (c) {
        var f = c.getAttribute("data-filter");
        c.hidden = f !== "all" && !has[f];
      });
      if (state.cat !== "all" && !has[state.cat]) { state.cat = "all"; setActive("data-filter", "all"); }
    }
    function apply() {
      var n = 0;
      syncCats();
      grid.querySelectorAll("[data-cat]").forEach(function (item) {
        var okTur = turOk(item);
        var okCat = state.cat === "all" || item.getAttribute("data-cat") === state.cat;
        item.hidden = !(okTur && okCat);
        if (!item.hidden) n++;
      });
      if (countEl) countEl.textContent = n + " ürün gösteriliyor";
      if (emptyEl) emptyEl.classList.toggle("hidden", n > 0);
    }
    document.querySelectorAll("[data-tur]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.tur = chip.getAttribute("data-tur");
        setActive("data-tur", state.tur);
        var url = state.tur === "all" ? location.pathname : "#" + state.tur;
        if (location.hash.replace("#", "") !== (state.tur === "all" ? "" : state.tur)) history.pushState(null, "", url);
        apply();
      });
    });
    document.querySelectorAll("[data-filter]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.cat = chip.getAttribute("data-filter");
        setActive("data-filter", state.cat);
        apply();
      });
    });
    // Adres çubuğundaki #kedi / #kopek ile senkron (açılış, elle değiştirme, geri/ileri)
    function fromHash() {
      var h = location.hash.replace("#", "");
      state.tur = (h === "kedi" || h === "kopek") ? h : "all";
      setActive("data-tur", state.tur);
      apply();
    }
    window.addEventListener("hashchange", fromHash);
    if (location.hash) fromHash();
  }

  // Yıl
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Çerez izni (Consent Mode v2: varsayılan reddedildi, tercih localStorage'da)
  var banner = document.querySelector("[data-consent]");
  var choice = null;
  try { choice = localStorage.getItem("ai_consent"); } catch (e) {}
  if (banner && !choice) banner.hidden = false;
  document.querySelectorAll("[data-consent-choice]").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-consent-choice");
      try { localStorage.setItem("ai_consent", v); } catch (e) {}
      if (window.gtag) gtag("consent", "update", { analytics_storage: v });
      if (banner) banner.hidden = true;
    });
  });

  // Dönüşüm olayları: WhatsApp ve telefon tıklamaları (GTM'de "Özel Etkinlik" tetikleyicisiyle GA4'e gönderilir)
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a") : null;
    if (!a || !window.dataLayer) return;
    var href = a.getAttribute("href") || "";
    if (href.indexOf("wa.me") > -1) {
      var box = a.closest("[data-order]");
      var sel = box && box.querySelector("[data-variant]");
      var qty = box && box.querySelector("[data-qty-input]");
      window.dataLayer.push({
        event: "whatsapp_click",
        click_location: a.classList.contains("wa-float") ? "yuzen_buton" : (a.hasAttribute("data-wa-order") ? "urun_siparis" : "sayfa_ici"),
        product_name: box ? (sel ? sel.value : box.getAttribute("data-product")) : undefined,
        quantity: qty ? parseInt(qty.value, 10) : undefined
      });
    } else if (href.indexOf("tel:") === 0) {
      window.dataLayer.push({ event: "phone_click" });
    }
  });
})();
"""


def build_static():
    write("assets/css/input.css", CSS)
    write("assets/js/main.js", JS)
    write("assets/img/hero.svg", HERO)
    for p in PRODUCTS:
        if not p["img"]:
            write(f"assets/img/urun/{p['slug']}.svg", product_svg(p))

    urls = [("", "1.0", TODAY), ("urunler.html", "0.9", TODAY), (HUB, "0.9", TODAY),
            ("sss.html", "0.8", TODAY), ("hakkimizda.html", "0.5", TODAY), ("iletisim.html", "0.5", TODAY)]
    urls += [(f"urun/{p['slug']}.html", "0.8", TODAY) for p in PRODUCTS]
    urls += [("blog.html", "0.7", TODAY)] + [(f"blog/{x['slug']}.html", "0.7", x.get("updated", x["date"])) for x in POSTS]
    sm = "".join(f"  <url><loc>{SITE}/{u}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>\n" for u, pr, d in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')

    write("robots.txt", f"""# Arama motorları ve yapay zeka arama botları
User-agent: *
Allow: /

# Yapay zeka arama / yanıt motorları (görünürlük için açık)
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Perplexity-User
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Bingbot
Allow: /

Sitemap: {SITE}/sitemap.xml
""")

    prod_lines = "\n".join(f"- [{p['name']}]({SITE}/urun/{p['slug']}.html): {p['short']} (Etken madde: {p['active']}; {p['form']}, {p['size']}; hedef tür: {p['species']})" for p in PRODUCTS)
    blog_lines = "\n".join(f"- [{x['title']}]({SITE}/blog/{x['slug']}.html): {x['summary']}" for x in POSTS)
    faq_lines = "\n".join(f"- **{q}** {__import__('re').sub('<[^>]+>', '', a)}" for _, items in FAQ for q, a in items)
    write("llms.txt", f"""# {BRAND}

> {BRAND}, köpek ve kediler için veteriner ilaçlarını tanıtan bir web sitesidir. Fiyatlar sitede yayınlanmaz; güncel fiyat ve stok WhatsApp'tan sorulur. Siparişler yalnızca WhatsApp üzerinden alınır (https://wa.me/{WA}). Kargo ile gönderim yapılmaz; siparişler Gönyeli / Lefkoşa'daki klinikten teslim alınır.

## Sipariş nasıl verilir
1. Ürün sayfasında adedi seçin.
2. "WhatsApp ile Sipariş Ver" butonuna tıklayın; ürün ve adet bilgisi hazır mesajla açılır.
3. Sipariş hazır olduğunda WhatsApp'tan haber verilir.
4. Ürünü klinikten teslim alın ({ADDRESS}). Ödeme: teslimde nakit veya kredi kartı, ya da önceden havale/EFT.

## Türkiye'de bulunmayan veteriner ilaçları
Türkiye'de bulmakta zorlanılan ilaçlar Kıbrıs'a gelmeden WhatsApp'tan ayırtılabilir ve Gönyeli / Lefkoşa'daki klinikten teslim alınır: {SITE}/{HUB}

## Ürünler
{prod_lines}

## Blog
{blog_lines}


## Sıkça Sorulan Sorular
{faq_lines}

## İletişim
- WhatsApp / Telefon: {PHONE}
- E-posta: {EMAIL}
- Unvan: Animare Veteriner Kliniği
- Adres: {ADDRESS}
- Çalışma saatleri: Pazartesi–Cuma 09:30–18:30, Cumartesi 10:00–15:00, Pazar kapalı

## Önemli
Sitedeki bilgiler genel bilgilendirme amaçlıdır ve veteriner hekim tavsiyesi yerine geçmez. Ürünler yalnızca hayvanlarda kullanım içindir.
""")

    write("404.html", "")  # replaced below


def build_404():
    body = f"""<section class="mx-auto max-w-3xl px-4 py-24 text-center">
  <p class="eyebrow">404</p>
  <h1 class="mt-2 font-display text-5xl text-forest-900">Sayfa bulunamadı</h1>
  <p class="mt-4 text-ink-700">Aradığınız sayfa taşınmış veya kaldırılmış olabilir.</p>
  <div class="mt-8 flex justify-center gap-3"><a href="index.html" class="btn-ghost">Ana sayfa</a><a href="urunler.html" class="btn-wa">Ürünler</a></div>
</section>"""
    page("404.html", f"Sayfa bulunamadı | {BRAND}", "Aradığınız sayfa bulunamadı.", body)
    # 404 indekslenmesin
    f = os.path.join(OUT, "404.html")
    s = open(f, encoding="utf-8").read().replace('content="index, follow, max-image-preview:large, max-snippet:-1"', 'content="noindex, follow"')
    # 404 her klasörden sunulabilir (ör. /blog/yok.html); göreli linkler kökten çözülsün
    s = s.replace("<head>", '<head>\n<base href="/">', 1)
    open(f, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    build_static()
    build_home()
    build_products()
    build_hub()
    for p in PRODUCTS:
        build_product(p)
    build_blog_index()
    for x in POSTS:
        build_post(x)
    build_faq()
    build_about()
    build_contact()
    build_404()
    print("ok")
