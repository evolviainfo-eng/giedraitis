#!/usr/bin/env python3
# Static generator: LT + EN pages for Giedraitis / Architektai
import os, json, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
META = json.load(open(os.path.join(ROOT, "assets/data/imgmeta.json"))) if os.path.exists(os.path.join(ROOT, "assets/data/imgmeta.json")) else {}
DOMAIN = "https://g-architektai.lt"
TODAY = "2026-08-20"

T = {
 "lt": {
  "nav": [("Projektai", "/projektai/"), ("Studija", "/studija/"), ("Kontaktai", "/kontaktai/")],
  "brand_alt": "Giedraitis / Architektai",
  "menu": "Meniu", "close": "Uždaryti",
  "hero_h1a": "Nesenstanti architektūra", "hero_h1b": "ir interjeras",
  "hero_sub": "Architektų studija Kaune. Nuo 2006 m. pastatą ir jo vidų projektuojame kaip vieną visumą.",
  "hero_cta1": "Pradėti projektą", "hero_cta2": "Peržiūrėti darbus",
  "hero_cap": "Vienybės aikštė, Kaunas",
  "quote": "Gyvenimas per trumpas, kad kurtume beveidę architektūrą, todėl kiekviena erdvė, kurią sukuriame, yra unikali — kaip ir mūsų gyvenimas.",
  "quote_by": "Justina ir Rimantas Giedraičiai, studijos įkūrėjai",
  "facts_line": ["Kaunas, Vilniaus g. 27", "Nuo 2006 m.", "Architektūra ir interjeras"],
  "works_h": "Rinktiniai darbai", "works_all": "Visi projektai",
  "studio_h": "Dvidešimt metų — dviese",
  "studio_p": "Studijai vadovauja architektų duetas — Justina ir Rimantas Giedraičiai. Nuo individualių namų iki pagrindinės Kauno aikštės: pastatas, interjeras ir baldai gimsta vienose rankose, todėl idėja nepasimeta pakeliui.",
  "studio_facts": [
    ("German Design Award", "Vienybės aikštė, kartu su „3deluxe“ (Vokietija)"),
    ("UNESCO paveldo patirtis", "Kauno modernizmo pastato „Daina“ atgimimas"),
    ("Viena studija", "Architektūra, interjeras ir autoriniai baldai kartu"),
  ],
  "studio_more": "Apie studiją",
  "process_h": "Kaip dirbame",
  "process": [
    ("Pokalbis", "Išklausome: vieta, poreikiai, biudžeto rėmai. Susitinkame studijoje Kauno senamiestyje arba objekte."),
    ("Koncepcija", "Erdvinė idėja, eskizai ir apimtys. Sutariame, ką statome ir kodėl."),
    ("Projektas", "Techninis ir darbo projektas, derinimai ir leidimai."),
    ("Interjeras", "Medžiagos, šviesa ir baldai — projektuojami kartu su architektūra, ne po jos."),
    ("Autorinė priežiūra", "Lydime statybą iki rakto, kad brėžinys taptų tuo, kas buvo sutarta."),
  ],
  "insights_h": "Atsako architektai",
  "insights_p": "Trumpi vaizdo atsakymai į klausimus, kuriuos girdime dažniausiai.",
  "insights": [
    ("Ši detalė lemia, ar namuose bus gera gyventi", "https://www.facebook.com/reel/1073166521884890/"),
    ("Vienas sprendimas, kuris sutaupo tūkstančius — 1 dalis", "https://www.facebook.com/reel/37324050030574657/"),
    ("Vienas sprendimas, kuris sutaupo tūkstančius — 2 dalis", "https://www.facebook.com/reel/2263224847760642/"),
  ],
  "insights_all": "Daugiau — „Facebook“ paskyroje",
  "contact_h": "Papasakokite apie savo erdvę",
  "contact_p": "Atsakome per 1–2 darbo dienas. Jei patogiau — skambinkite arba užsukite į studiją.",
  "form_name": "Vardas", "form_contact": "El. paštas arba telefonas", "form_msg": "Trumpai apie projektą: vieta, apimtis, etapas",
  "form_btn": "Gauti konsultaciją",
  "form_ok_h": "Ačiū, žinutė gauta.", "form_ok_p": "Susisieksime per 1–2 darbo dienas. Skubiu atveju skambinkite +370 699 11770.",
  "addr_h": "Studija", "req_h": "Rekvizitai",
  "footer_note": "Architektūros ir interjero studija Kaune",
  "proj_h": "Projektai",
  "proj_intro": "Architektūra, interjerai ir viešosios erdvės — dvylika darbų nuo pagrindinės Kauno aikštės iki pirties namelio.",
  "f_type": "Tipas", "f_prog": "Programa", "f_all": "Visi",
  "f_arch": "Architektūra", "f_int": "Interjeras",
  "f_gyv": "Gyvenamoji", "f_kom": "Komercinė", "f_vie": "Viešoji",
  "meta_place": "Vieta", "meta_prog": "Programa", "meta_status": "Statusas",
  "next_p": "Kitas projektas", "prev_p": "Ankstesnis", "all_p": "Visi projektai",
  "studija_title": "Studija",
  "kontaktai_title": "Kontaktai",
  "career": "Ieškome architektų ir projektų vadovų.",
  "career_cta": "Rašykite",
  "map_note": "Vilniaus g. 27, Kauno senamiestis",
 },
 "en": {
  "nav": [("Projects", "/en/projects/"), ("Studio", "/en/studio/"), ("Contact", "/en/contact/")],
  "brand_alt": "Giedraitis / Architektai",
  "menu": "Menu", "close": "Close",
  "hero_h1a": "Timeless spaces", "hero_h1b": "for visionary clients",
  "hero_sub": "An architecture and interior studio in Kaunas, Lithuania. Since 2006 we design the building and its interior as one whole.",
  "hero_cta1": "Start a project", "hero_cta2": "View works",
  "hero_cap": "Unity Square, Kaunas",
  "quote": "Life is too short to build faceless architecture. Every space we create is unique — like our lives.",
  "quote_by": "Justina and Rimantas Giedraitis, founders — translated from the studio’s introduction",
  "facts_line": ["Kaunas, Vilniaus st. 27", "Since 2006", "Architecture & interiors"],
  "works_h": "Selected works", "works_all": "All projects",
  "studio_h": "Twenty years, two architects",
  "studio_p": "The studio is led by an architect duo — Justina and Rimantas Giedraitis. From private houses to the main square of Kaunas: building, interior and furniture come from the same hands, so the idea never gets lost on the way.",
  "studio_facts": [
    ("German Design Award", "Unity Square, together with 3deluxe (Germany)"),
    ("UNESCO heritage experience", "Rebirth of the modernist “Daina” cinema in Kaunas"),
    ("One studio", "Architecture, interiors and custom furniture together"),
  ],
  "studio_more": "About the studio",
  "process_h": "How we work",
  "process": [
    ("Conversation", "We listen: site, needs, budget frame. At our studio in Kaunas Old Town or on site."),
    ("Concept", "Spatial idea, sketches and scope. We agree on what we build and why."),
    ("Design", "Technical and detailed design, approvals and permits."),
    ("Interior", "Materials, light and furniture — designed together with the architecture, not after it."),
    ("Site supervision", "We stay with the build to the key, so the drawing becomes what was agreed."),
  ],
  "insights_h": "Architects answer",
  "insights_p": "Short video answers to the questions we hear most often.",
  "insights": [
    ("The detail that decides whether a home feels good to live in", "https://www.facebook.com/reel/1073166521884890/"),
    ("One decision that saves thousands — part 1", "https://www.facebook.com/reel/37324050030574657/"),
    ("One decision that saves thousands — part 2", "https://www.facebook.com/reel/2263224847760642/"),
  ],
  "insights_all": "More on Facebook",
  "contact_h": "Tell us about your space",
  "contact_p": "We reply within 1–2 working days. If it is easier — call, or drop by the studio.",
  "form_name": "Name", "form_contact": "Email or phone", "form_msg": "Briefly about the project: location, scope, stage",
  "form_btn": "Request a consultation",
  "form_ok_h": "Thank you — message received.", "form_ok_p": "We will get back within 1–2 working days. If urgent, call +370 699 11770.",
  "addr_h": "Studio", "req_h": "Company details",
  "footer_note": "Architecture and interior studio in Kaunas",
  "proj_h": "Projects",
  "proj_intro": "Architecture, interiors and public spaces — twelve works, from the main square of Kaunas to a sauna house.",
  "f_type": "Type", "f_prog": "Programme", "f_all": "All",
  "f_arch": "Architecture", "f_int": "Interior",
  "f_gyv": "Residential", "f_kom": "Commercial", "f_vie": "Public",
  "meta_place": "Location", "meta_prog": "Programme", "meta_status": "Status",
  "next_p": "Next project", "prev_p": "Previous", "all_p": "All projects",
  "studija_title": "Studio",
  "kontaktai_title": "Contact",
  "career": "We are hiring architects and project managers.",
  "career_cta": "Write to us",
  "map_note": "Vilniaus st. 27, Kaunas Old Town",
 }
}

# type: arch/int ; prog: gyv/kom/vie
PROJECTS = [
 dict(slug="vienybes-aikste", slug_en="unity-square", typ="arch", prog="vie",
  name={"lt":"Vienybės aikštė","en":"Unity Square"},
  city={"lt":"Kaunas","en":"Kaunas"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Viešoji erdvė","en":"Public space"},
  lead={"lt":"Pagrindinė Kauno aikštė, iš naujo sujungusi miestą su Žaliakalniu. Projektas, kurtas kartu su Vokietijos studija „3deluxe“, tarptautiniame „German Design Award“ konkurse pelnė apdovanojimą „Miesto erdvės“ kategorijoje.",
        "en":"The main square of Kaunas, reconnecting the city with Žaliakalnis. Designed together with the German studio 3deluxe, the project won the international German Design Award in the Urban Space category."},
  body={"lt":"Aikštės paviršius sujungia skirtingus lygius į vieną nepertraukiamą judesį: ovalios žaliosios salos, terasos ir vandens veidrodis grąžino gyvybę erdvei, dešimtmečius tarnavusiai tik tranzitui. Šiandien aikštė gyva visais sezonais — nuo šiltų vakarų iki kalėdinio miestelio.",
        "en":"The surface joins different levels into one continuous movement: oval green islands, terraces and a water mirror brought life back to a space that had served only as transit for decades. Today the square lives in every season — from warm evenings to the Christmas town."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Kaunas","en":"Kaunas"}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Viešoji erdvė","en":"Public space"}),
         ({"lt":"Partneris","en":"Partner"},{"lt":"3deluxe (Vokietija)","en":"3deluxe (Germany)"}),
         ({"lt":"Apdovanojimas","en":"Award"},{"lt":"German Design Award — „Miesto erdvės“","en":"German Design Award — Urban Space"}),
         ({"lt":"Foto","en":"Photo"},{"lt":"afoto.eu","en":"afoto.eu"})],
  imgs=[("wide","vienybes-1"),("pair","vienybes-4","vienybes-5"),("body",None),("big","vienybes-2"),("pair","vienybes-7","vienybes-8"),("wide","vienybes-6"),("big","vienybes-3")]),

 dict(slug="kino-teatras-daina", slug_en="daina-cinema", typ="arch", prog="vie",
  name={"lt":"Kino teatras „Daina“","en":"“Daina” Cinema"},
  city={"lt":"Kaunas","en":"Kaunas"},
  status={"lt":"Atidaryta 2026","en":"Opened 2026"},
  hero_focus="50% 82%",
  hero_aspect="1 / 1",
  hero_wcap="74vh",
  prog_label={"lt":"Restauravimas","en":"Restoration"},
  lead={"lt":"Vienas pirmųjų Kauno kino teatrų (1936 m., arch. V. Landsbergio-Žemkalnio projektas) po trijų dešimtmečių tylos vėl atvėrė duris. Restauracija balansuoja tarp išsaugojimo ir naujos prasmės — UNESCO pripažinto Kauno modernizmo kontekste.",
        "en":"One of the first cinemas in Kaunas (1936, designed by architect V. Landsbergis-Žemkalnis) reopened after three decades of silence. The restoration balances preservation and new meaning — within the context of UNESCO-recognised Kaunas modernism."},
  body={"lt":"Kelerius metus trukęs darbas su archyvine projekto medžiaga grąžino pastatui fasadą su istoriniu neonu, o vidui — teatrinę prietemą. Interjeras kurtas kaip fonas renginiams: tamsūs tonai, kryptinga šviesa, plieno baras ir pagal studijos brėžinius pagaminti baldai.",
        "en":"Several years of work with the archival drawings returned the facade with its historic neon sign, and a theatrical dusk to the interior. It is designed as a background for events: dark tones, directed light, a steel bar and furniture made to the studio’s drawings."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Kaunas","en":"Kaunas"}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Kultūros pastatas — restauravimas","en":"Cultural building — restoration"}),
         ({"lt":"Pastatas","en":"Building"},{"lt":"1936 m., arch. V. Landsbergis-Žemkalnis","en":"1936, arch. V. Landsbergis-Žemkalnis"}),
         ({"lt":"Atidaryta","en":"Opened"},{"lt":"2026","en":"2026"}),
         ({"lt":"Baldai","en":"Furniture"},{"lt":"Furniture Punks","en":"Furniture Punks"}),
         ({"lt":"Foto","en":"Photo"},{"lt":"Lina Adi Photography","en":"Lina Adi Photography"})],
  imgs=[("wide","daina-1"),("pair","daina-2","daina-3"),("body",None),("big","daina-4"),("pair","daina-5","daina-7")]),

 dict(slug="savanoriu-verslo-centras", slug_en="savanoriu-office-building", typ="arch", prog="kom",
  name={"lt":"Verslo centras Savanorių pr.","en":"Office building on Savanorių Ave."},
  city={"lt":"Kaunas","en":"Kaunas"},
  status={"lt":"Projektuojama","en":"In design"},
  prog_label={"lt":"Verslo centras","en":"Office building"},
  lead={"lt":"Septynių aukštų verslo centras Kauno Savanorių prospekte. Fasado oda — perforuotas metalas; du jo charakteriai buvo pristatyti bendruomenei balsuoti.",
        "en":"A seven-storey office building on Savanorių Avenue in Kaunas. The facade skin is perforated metal; two of its characters were presented to the community for a vote."},
  body={"lt":"„Kuris perforuoto metalo «rūbas» tinka šiam septynaukščiui gražuoliui, kuris išaugs Kauno Savanorių prospekte?“ — klausėme miesto. Taškų raštas ar banga: abu variantai keičia pastato plastiką, šešėlį ir naktinį švytėjimą. Projektavimas tęsiasi.",
        "en":"“Which perforated metal “outfit” suits this seven-storey beauty that will rise on Savanorių Avenue in Kaunas?” — we asked the city. Dots or a wave: each changes the plasticity, the shadow and the night glow. Design work continues."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Kaunas, Savanorių pr.","en":"Kaunas, Savanorių Ave."}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Verslo centras","en":"Office building"}),
         ({"lt":"Aukštų","en":"Storeys"},{"lt":"7","en":"7"}),
         ({"lt":"Statusas","en":"Status"},{"lt":"Projektuojama","en":"In design"})],
  imgs=[("wide","savanoriu-1"),("body",None),("pair","savanoriu-2","savanoriu-3"),("big","savanoriu-4")]),

 dict(slug="siusk-pigiau-biurai", slug_en="siusk-pigiau-offices", typ="arch", prog="kom",
  name={"lt":"„Siųsk pigiau“ biurai","en":"“Siųsk pigiau” offices"},
  city={"lt":"Kaunas","en":"Kaunas"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Biurai — konversija","en":"Offices — conversion"},
  lead={"lt":"Sovietinio industrinio pastato konversija į logistikos įmonės biurus. Juodas tūris, perforuoto tinklo oda ir neoninis ženklas laiptinėje.",
        "en":"A Soviet-era industrial building converted into offices for a logistics company. A black volume, an expanded-mesh skin and a neon sign in the stairwell."},
  body={"lt":"Vietoje priestatų ir sluoksnių — vienas aiškus tūris. Perforuotas metalas dieną slepia, vakare praleidžia šviesą taškais. Viduje palikta industrinė kalba: atviros konstrukcijos, veidrodžiai, augalai.",
        "en":"Instead of extensions and layers — one clear volume. The perforated metal conceals by day and lets light through in dots by night. Inside, the industrial language remains: exposed structure, mirrors, plants."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Kaunas","en":"Kaunas"}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Biurai — konversija","en":"Offices — conversion"}),
         ({"lt":"Foto","en":"Photo"},{"lt":"Deimantė Stankevičienė","en":"Deimantė Stankevičienė"})],
  imgs=[("wide","siuskp-1"),("pair","siuskp-2","siuskp-3"),("body",None),("big","siuskp-4"),("pair","siuskp-5","siuskp-6")]),

 dict(slug="namas-bold", slug_en="house-bold", typ="arch", prog="gyv",
  name={"lt":"Namas „Bold“","en":"House “Bold”"},
  city={"lt":"Lietuva","en":"Lithuania"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Gyvenamasis namas","en":"Private house"},
  lead={"lt":"Individualus namas, kurio charakterį kuria corten plieno fasadas — medžiaga, kuri rūdija oriai ir keičiasi su laiku.",
        "en":"A private house whose character comes from a corten steel facade — a material that rusts with dignity and changes with time."},
  body={"lt":"Corten tūriai komponuojami su juodu medžiu ir betono taku. Fasadas neprašo priežiūros — tik laiko: kiekvienas sezonas palieka savo atspalvį.",
        "en":"The corten volumes are composed with black timber and a concrete path. The facade asks for no maintenance — only time: every season leaves its own shade."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Lietuva","en":"Lithuania"}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Gyvenamasis namas","en":"Private house"}),
         ({"lt":"Fasadas","en":"Facade"},{"lt":"Corten plienas","en":"Corten steel"})],
  imgs=[("wide","bold-1"),("pair","bold-2","bold-3"),("body",None),("big","bold-4")]),

 dict(slug="pirties-namas", slug_en="sauna-house", typ="arch", prog="gyv",
  name={"lt":"Pirties namas","en":"Sauna house"},
  city={"lt":"Lietuva","en":"Lithuania"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Poilsio pastatas","en":"Leisure building"},
  lead={"lt":"Juodo medžio poilsio pastatas su baseinu — privati šilumos terapija. Horizontalios lentjuostės, stiklo siena ir vakaro šviesa vandenyje.",
        "en":"A black timber leisure building with a pool — private heat therapy. Horizontal battens, a glass wall and evening light in the water."},
  body={"lt":"Pastatas sąmoningai tylus: vienas aukštas, viena medžiaga, viena šviesos juosta palei stogą. Visa dramaturgija — atspindyje.",
        "en":"The building is deliberately quiet: one storey, one material, one strip of light along the roof. All the drama is in the reflection."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Lietuva","en":"Lithuania"}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Pirties namas su baseinu","en":"Sauna house with a pool"}),
         ({"lt":"Foto","en":"Photo"},{"lt":"Aistė Rakauskaitė","en":"Aistė Rakauskaitė"})],
  imgs=[("wide","sauna-1"),("pair","sauna-2","sauna-3"),("body",None),("big","sauna-4")]),

 dict(slug="tylusis-minimalizmas", slug_en="silent-minimalism", typ="int", prog="gyv",
  name={"lt":"Tylusis minimalizmas","en":"Silent minimalism"},
  city={"lt":"Lietuva","en":"Lithuania"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Butas šeimai","en":"Family apartment"},
  lead={"lt":"Pilna buto rekonstrukcija keturių asmenų šeimai. Tyli, minimalistinė estetika: šviesus tūris, tamsaus medžio akcentai, skulptūriška laiptų siena.",
        "en":"A full reconstruction of an apartment for a family of four. Silent, minimalistic aesthetics: a bright volume, dark wood accents, a sculptural stair wall."},
  body={"lt":"Šeimos kasdienybei reikia tylos, ne efektų. Erdvė dėliota apie šviesą iš viršaus: stoglangis virš stalo, minkšti pereinamumai, uždaromos funkcijos.",
        "en":"Family life needs silence, not effects. The space is arranged around light from above: a skylight over the table, soft transitions, functions that close away."},
  facts=[({"lt":"Programa","en":"Programme"},{"lt":"Butas šeimai — pilna rekonstrukcija","en":"Family apartment — full reconstruction"}),
         ({"lt":"Vieta","en":"Location"},{"lt":"Lietuva","en":"Lithuania"})],
  imgs=[("wide","tylusis-1"),("pair","tylusis-2","tylusis-3"),("body",None),("big","tylusis-4"),("pair","tylusis-5","tylusis-6")]),

 dict(slug="upes-apartamentai", slug_en="river-apartments", typ="int", prog="gyv",
  name={"lt":"Upės apartamentai","en":"River apartments"},
  city={"lt":"Lietuva","en":"Lithuania"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Apartamentai","en":"Apartments"},
  lead={"lt":"Apartamentai prie upės: interjerą jungia riešutmedžio tonai ir languose įrėminti vandens vaizdai.",
        "en":"Apartments by the river: walnut tones and water views framed by the windows hold the interior together."},
  body={"lt":"Medis čia ne apdaila, o struktūra — sienos, spintos ir laiptai sudaro vieną tęstinį paviršių. Spalvos akcentai dozuojami kaip taškai ant plano.",
        "en":"Wood here is not a finish but a structure — walls, wardrobes and stairs form one continuous surface. Colour accents are dosed like dots on a plan."},
  facts=[({"lt":"Programa","en":"Programme"},{"lt":"Apartamentai","en":"Apartments"}),
         ({"lt":"Vieta","en":"Location"},{"lt":"Lietuva","en":"Lithuania"})],
  imgs=[("wide","upes-1"),("pair","upes-2","upes-3"),("body",None),("big","upes-4")]),

 dict(slug="kopos-namuose", slug_en="dunes-at-home", typ="int", prog="gyv",
  name={"lt":"„Kopos namuose“","en":"“Dunes at home”"},
  city={"lt":"Lietuva","en":"Lithuania"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Vonios interjeras","en":"Bathroom interior"},
  lead={"lt":"Vonios ir SPA zona, nulipdyta kaip smėlio kopa: minkšti tinko paviršiai, ovalūs veidrodžiai su šviesos aureole, jokių aštrių briaunų.",
        "en":"A bathroom and spa zone sculpted like a sand dune: soft plaster surfaces, oval mirrors with a halo of light, no sharp edges."},
  body={"lt":"Vienos medžiagos disciplina: smėlio spalvos tinkas dengia sienas, nišas ir vonios lovį. Šviesa niekur nespindi tiesiai — tik atsispindi.",
        "en":"The discipline of one material: sand-coloured plaster covers the walls, niches and the bath. Light never shines directly — only reflects."},
  facts=[({"lt":"Programa","en":"Programme"},{"lt":"Vonios interjeras","en":"Bathroom interior"}),
         ({"lt":"Vieta","en":"Location"},{"lt":"Lietuva","en":"Lithuania"})],
  imgs=[("wide","kopos-1"),("pair","kopos-2","kopos-3"),("body",None),("big","kopos-4")]),

 dict(slug="man-cave", slug_en="man-cave", typ="int", prog="gyv",
  name={"lt":"Man Cave","en":"Man Cave"},
  city={"lt":"Lietuva","en":"Lithuania"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Butas","en":"Apartment"},
  lead={"lt":"Monochrominis butas vienam: juoda virtuvė, stiklo dušas, veidrodinės spintos ir grafiškas šviesos scenarijus.",
        "en":"A monochrome apartment for one: a black kitchen, a glass shower, mirrored wardrobes and a graphic lighting scenario."},
  body={"lt":"Juoda čia ne spalva, o rėmas — jame šviesos linijos, odos tekstūra ir vienas baltas kambarys kaip pauzė.",
        "en":"Black here is not a colour but a frame — holding lines of light, leather texture and one white room as a pause."},
  facts=[({"lt":"Programa","en":"Programme"},{"lt":"Butas","en":"Apartment"}),
         ({"lt":"Vieta","en":"Location"},{"lt":"Lietuva","en":"Lithuania"})],
  imgs=[("wide","mancave-1"),("pair","mancave-2","mancave-3"),("body",None),("big","mancave-4")]),

 dict(slug="hyge-zverynas", slug_en="hyge-zverynas", typ="int", prog="gyv",
  name={"lt":"HYGE, Žvėrynas","en":"HYGE, Žvėrynas"},
  city={"lt":"Vilnius","en":"Vilnius"},
  status={"lt":"Įgyvendinta","en":"Completed"},
  prog_label={"lt":"Butas","en":"Apartment"},
  lead={"lt":"Skandinaviško jaukumo butas mediniame Žvėryne: baltos plytos, natūralus medis ir vienas spalvos akcentas — žalia sofa.",
        "en":"An apartment of Scandinavian cosiness in wooden Žvėrynas: white brick, natural wood and one colour accent — a green sofa."},
  body={"lt":"Sena plytų siena palikta kaip atmintis, viskas kita — nauja ir ramu. Šviesa vaikšto per baltus paviršius, medis šildo.",
        "en":"The old brick wall is kept as memory; everything else is new and calm. Light walks across white surfaces, wood keeps it warm."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Vilnius, Žvėrynas","en":"Vilnius, Žvėrynas"}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Butas","en":"Apartment"})],
  imgs=[("wide","hyge-1"),("pair","hyge-2","hyge-3"),("body",None),("big","hyge-4")]),

 dict(slug="huracan-coffee", slug_en="huracan-coffee", typ="int", prog="kom",
  name={"lt":"Huracán Coffee","en":"Huracán Coffee"},
  city={"lt":"Vilnius","en":"Vilnius"},
  status={"lt":"Daugiau nei dešimtmetis","en":"More than a decade"},
  prog_label={"lt":"Kavinių tinklas","en":"Café chain"},
  lead={"lt":"Draugystė, trunkanti daugiau nei dešimtmetį: nuo pirmųjų kavinių iki dešimties veikiančių erdvių Vilniuje. Kiekviena — vis kita tos pačios tapatybės interpretacija.",
        "en":"A friendship of more than a decade: from the first cafés to ten spaces operating in Vilnius today. Each one is a different interpretation of the same identity."},
  body={"lt":"Tarp jų — 33 m² kioskas „Akropolyje“, kuris, pasak lubų sistemų gamintojos „Armstrong“, — vienas geriausių objektų, įgyvendintų su jų produkcija, ir 80-ųjų įkvėpta stotelė „Europos“ centre.",
        "en":"Among them — a 33 m² kiosk in Akropolis, which, according to the ceiling manufacturer Armstrong, is among the best projects realised with its products, and an 80s-inspired stand in the Europa centre."},
  facts=[({"lt":"Vieta","en":"Location"},{"lt":"Vilnius — 10 erdvių","en":"Vilnius — 10 spaces"}),
         ({"lt":"Programa","en":"Programme"},{"lt":"Kavinių tinklas","en":"Café chain"}),
         ({"lt":"Laikotarpis","en":"Period"},{"lt":"Daugiau nei dešimtmetis","en":"More than a decade"})],
  imgs=[("wide","huracan-1"),("pair","huracan-2","huracan-3"),("body",None),("big","huracan-4"),("big","huracan-5")]),
]

def esc(s): return html.escape(s, quote=True)

def mask(s): return f'<span class="mask"><span class="mask-l">{esc(s)}</span></span>'

def orient(iid):
    m = META.get(iid)
    if not m or not m.get("h"): return "land"
    r = m["w"] / m["h"]
    return "land" if r >= 1.45 else "tall"

def img_tag(iid, sizes, cls="", alt="", eager=False, w100=True):
    m = META.get(iid)
    if not m:
        return f'<!-- missing img {iid} -->'
    widths = m["widths"]
    srcset = ", ".join(f"/assets/img/w/{iid}-{w}.webp {w}w" for w in widths)
    big = max(widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="/assets/img/w/{iid}-{big}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{m["w"]}" height="{m["h"]}" alt="{esc(alt)}" {load} class="{cls}">')

def head(lang, title, desc, path, path_alt, og_img="/assets/og/og-home.jpg", preload=None, jsonld=""):
    alt_lang = "en" if lang == "lt" else "lt"
    pre = ""
    if preload:
        for href, srcset, media in preload:
            m = f' media="{media}"' if media else ""
            pre += f'<link rel="preload" as="image" href="{href}" imagesrcset="{srcset}" imagesizes="100vw"{m} fetchpriority="high">'
    return f"""<!DOCTYPE html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<link rel="alternate" hreflang="{lang}" href="{DOMAIN}{path}">
<link rel="alternate" hreflang="{alt_lang}" href="{DOMAIN}{path_alt}">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}{path if lang=='lt' else path_alt}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{DOMAIN}{og_img}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#1b1a18">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@300;400;500&display=swap" rel="stylesheet">
{pre}
<link rel="stylesheet" href="/assets/css/main.css">
<script>document.documentElement.classList.replace('no-js','js');</script>
{jsonld}
</head>
<body>
<div class="pt" id="pt"></div>"""

def nav(lang, current="", dark_hero=False):
    t = T[lang]
    links = "".join(f'<a href="{h}" class="nav-a{" is-cur" if h==current else ""}">{esc(n)}</a>' for n, h in t["nav"])
    home = "/" if lang == "lt" else "/en/"
    # language switch targets set per page via data attr on html; simpler: pass through global var
    cls = "nav--hero" if dark_hero else ""
    return f"""
<header class="nav {cls}" id="nav">
  <div class="nav-in">
    <a class="brand" href="{home}" aria-label="{esc(T[lang]['brand_alt'])}">
      <img src="/assets/img/brand/wm-paper-30.png" alt="{esc(T[lang]['brand_alt'])}" width="319" height="30">
    </a>
    <nav class="nav-links" aria-label="Pagrindinis meniu">{links}<span class="lang" id="langsw"></span></nav>
    <button class="nav-burger" id="burger" aria-label="{esc(t['menu'])}" aria-expanded="false"><span></span><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav" hidden>
  <div class="mnav-in">
    {"".join(f'<a href="{h}" class="mnav-a">{esc(n)}</a>' for n, h in t["nav"])}
    <div class="mnav-foot"><a href="tel:+37069911770">+370 699 11770</a><span class="lang lang--m" id="langswm"></span></div>
  </div>
</div>"""

def footer(lang):
    t = T[lang]
    y = "2026"
    kont = "/kontaktai/" if lang == "lt" else "/en/contact/"
    return f"""
<footer class="foot invert">
  <div class="wrap foot-top">
    <div class="foot-brand">
      <img src="/assets/img/brand/wm-paper-26.png" alt="{esc(t['brand_alt'])}" width="277" height="26">
      <p class="foot-note">{esc(t['footer_note'])}</p>
    </div>
    <div class="foot-col">
      <p class="foot-h">{esc(t['addr_h'])}</p>
      <p>Vilniaus g. 27, LT-44286 Kaunas<br>
      <a href="tel:+37069911770">+370 699 11770</a><br>
      <a href="mailto:direktorius@g-architektai.lt">direktorius@g-architektai.lt</a></p>
    </div>
    <div class="foot-col">
      <p class="foot-h">Soc. tinklai</p>
      <p><a href="https://www.facebook.com/garchitektai/" rel="noopener" target="_blank">Facebook</a><br>
      <a href="https://www.instagram.com/giedraitis_architektai/" rel="noopener" target="_blank">Instagram</a></p>
    </div>
    <div class="foot-col">
      <p class="foot-h">{esc(t['req_h'])}</p>
      <p class="foot-req">UAB „Giedraitis &amp; architektai“<br>Į. k. 300522624 · PVM LT100002274111<br>Reg. Draugystės g. 15B, Kaunas</p>
    </div>
  </div>
  <div class="wrap foot-bot">
    <p>© {y} Giedraitis / Architektai</p>
    <a href="{kont}">{esc(t['contact_h'])} →</a>
  </div>
</footer>
<script src="/assets/js/lenis.min.js" defer></script>
<script src="/assets/js/main.js" defer></script>
</body>
</html>"""

def lang_pair(lt_path, en_path):
    return f"""<script>window.__alt={{lt:"{lt_path}",en:"{en_path}"}};</script>"""

# ---------- INDEX ----------
def page_index(lang):
    t = T[lang]
    preload = []
    md, mm = META.get("home-hero"), META.get("home-hero-m")
    if md:
        ss = ", ".join(f"/assets/img/w/home-hero-{w}.webp {w}w" for w in md["widths"])
        preload.append((f"/assets/img/w/home-hero-{max(md['widths'])}.webp", ss, "(min-width: 901px)"))
    if mm:
        ss = ", ".join(f"/assets/img/w/home-hero-m-{w}.webp {w}w" for w in mm["widths"])
        preload.append((f"/assets/img/w/home-hero-m-{max(mm['widths'])}.webp", ss, "(max-width: 900px)"))
    base = "" if lang == "lt" else "/en"
    proj = "/projektai/" if lang == "lt" else "/en/projects/"
    stud = "/studija/" if lang == "lt" else "/en/studio/"
    kont = "/kontaktai/" if lang == "lt" else "/en/contact/"
    def purl(p): return f"/projektai/{p['slug']}/" if lang == "lt" else f"/en/projects/{p['slug_en']}/"
    qtxt = ('„' + t['quote'] + '“') if lang == 'lt' else t['quote']
    qwords = ' '.join(f'<span class="qw">{esc(w)}</span>' for w in qtxt.split())
    jsonld = ""
    if lang == "lt":
        jsonld = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Giedraitis / Architektai","legalName":"UAB Giedraitis & architektai","url":"https://g-architektai.lt","foundingDate":"2006-01-10","telephone":"+37069911770","email":"direktorius@g-architektai.lt","address":{"@type":"PostalAddress","streetAddress":"Vilniaus g. 27","addressLocality":"Kaunas","postalCode":"LT-44286","addressCountry":"LT"},"sameAs":["https://www.facebook.com/garchitektai/","https://www.instagram.com/giedraitis_architektai/"]}</script>"""
    title = "Giedraitis / Architektai — architektūros ir interjero studija Kaune" if lang == "lt" else "Giedraitis / Architektai — architecture & interior studio in Kaunas"
    desc = ("Architektūros ir interjero studija Kaune nuo 2006 m. Nesenstančios erdvės — nuo individualių namų iki Vienybės aikštės. „German Design Award“ laureatai."
            if lang == "lt" else
            "Architecture and interior studio in Kaunas since 2006. Timeless spaces — from private houses to Unity Square. German Design Award winners.")
    h = head(lang, title, desc, "/" if lang == "lt" else "/en/", "/en/" if lang == "lt" else "/", preload=preload, jsonld=jsonld)
    h += lang_pair("/", "/en/")
    h += nav(lang, current="", dark_hero=True)

    rows = [
        ("wide", [("vienybes-6", PROJECTS[0])]),
        ("duo",  [("daina-1", PROJECTS[1]), ("bold-1", PROJECTS[4])]),
        ("wide", [("sauna-1", PROJECTS[5])]),
        ("duo",  [("siuskp-1", PROJECTS[3]), ("show-tylusis", PROJECTS[6])]),
        ("wide", [("huracan-1", PROJECTS[11])]),
    ]
    cards = ""
    fi = 0
    for kind, items in rows:
        if kind == "wide":
            iid, p = items[0]; fi += 1
            cards += f"""
    <a class="show" href="{purl(p)}">
      <div class="show-in">
        <figure class="show-fig rv-img"><div class="imgw">{img_tag(iid, "(max-width: 900px) 100vw, 108vh", alt=p['name'][lang])}</div></figure>
        <div class="show-cap rv">
          <span class="show-idx">{fi:02d} / 07</span>
          <span class="show-name">{esc(p['name'][lang])}</span>
          <span class="show-meta">{esc(p['city'][lang])} — {esc(p['prog_label'][lang])}</span>
        </div>
      </div>
    </a>"""
        else:
            duo = ""
            for iid, p in items:
                fi += 1
                duo += f"""
      <a class="show-card" href="{purl(p)}">
        <figure class="show-card-fig rv-img"><div class="imgw">{img_tag(iid, "(max-width: 900px) 100vw, 46vw", alt=p['name'][lang])}</div></figure>
        <div class="show-card-cap rv">
          <span class="show-idx">{fi:02d} / 07</span>
          <span class="show-card-name">{esc(p['name'][lang])}</span>
          <span class="show-meta">{esc(p['city'][lang])} — {esc(p['prog_label'][lang])}</span>
        </div>
      </a>"""
            cards += f'\n    <div class="show-duo">{duo}\n    </div>'

    proc = "".join(f"""
      <li class="proc-row rv"><span class="proc-n">{i+1:02d}</span>
        <h3 class="proc-h">{esc(a)}</h3><p class="proc-p">{esc(b)}</p></li>""" for i, (a, b) in enumerate(t["process"]))

    body = f"""
<main id="main">
  <section class="hero2">
    <div class="wrap hero2-top">
      <h1 class="hero-h"><span class="mask"><span class="mask-l">{esc(t['hero_h1a'])}</span></span>
      <span class="mask"><span class="mask-l">{esc(t['hero_h1b'])}</span></span></h1>
      <div class="hero2-row">
        <p class="hero-sub">{esc(t['hero_sub'])}</p>
        <a class="btn" href="{kont}">{esc(t['hero_cta1'])}</a>
      </div>
    </div>
    <figure class="hero2-fig">
      <div class="imgw" id="heroMedia"><picture>
        <source media="(max-width: 900px)" srcset="{', '.join(f'/assets/img/w/home-hero-m-{w}.webp {w}w' for w in META['home-hero-m']['widths'])}" sizes="100vw">
        {img_tag("home-hero", "100vw", alt=t["hero_cap"], eager=True)}
      </picture></div>
      <figcaption class="hero2-cap">{esc(t['hero_cap'])}</figcaption>
    </figure>
  </section>

  <section class="sec statement">
    <div class="wrap statement-grid">
      <blockquote class="quote" id="quoteScrub"><p>{qwords}</p>
      <cite class="rv">{esc(t['quote_by'])}</cite></blockquote>
      <ul class="statfacts rv">
        <li><span>{'Įkurta' if lang=='lt' else 'Founded'}</span><span>2006</span></li>
        <li><span>{'Studija' if lang=='lt' else 'Studio'}</span><span>{'Vilniaus g. 27, Kaunas' if lang=='lt' else 'Vilniaus st. 27, Kaunas'}</span></li>
        <li><span>{'Apdovanojimas' if lang=='lt' else 'Award'}</span><span>German Design Award</span></li>
        <li><span>{'Laukas' if lang=='lt' else 'Field'}</span><span>{'Architektūra · interjeras · baldai' if lang=='lt' else 'Architecture · interiors · furniture'}</span></li>
      </ul>
    </div>
  </section>

  <section class="sec shows">
    <div class="wrap sec-head rv"><h2>{esc(t['works_h'])}</h2><a class="link" href="{proj}">{esc(t['works_all'])} (12)</a></div>
    <div class="shows-list">{cards}</div>
    <div class="wrap shows-more rv"><a class="link" href="{proj}">{esc(t['works_all'])} (12) →</a></div>
  </section>

  <section class="sec studio">
    <div class="wrap studio-grid">
      <figure class="studio-fig rv"><div class="imgw">{img_tag("home-portrait", "(max-width: 900px) 100vw, 40vw", alt="Justina ir Rimantas Giedraičiai")}</div></figure>
      <div class="studio-tx">
        <h2 class="rv">{esc(t['studio_h'])}</h2>
        <p class="rv">{esc(t['studio_p'])}</p>
        <ul class="studio-facts">
          {"".join(f'<li class="rv"><span>{esc(a)}</span><span>{esc(b)}</span></li>' for a, b in t["studio_facts"])}
        </ul>
        <a class="link rv" href="{stud}">{esc(t['studio_more'])}</a>
      </div>
    </div>
  </section>

  <section class="sec process">
    <div class="wrap process-grid">
      <div><h2 class="rv">{esc(t['process_h'])}</h2>
      <p class="process-sub rv">{'Nuo pokalbio iki rakto — vienose rankose.' if lang=='lt' else 'From the first conversation to the key — in one pair of hands.'}</p></div>
      <ol class="proc">{proc}</ol>
    </div>
  </section>

  <section class="invert contact-cta">
    <div class="wrap">
      <div class="cta2">
        <div class="cta2-l rv">
          <h2>{esc(t['contact_h'])}</h2>
          <p class="cta2-p">{'Atsakome per 1–2 darbo dienas.' if lang=='lt' else 'We reply within 1–2 working days.'}</p>
          <a class="btn" href="{kont}">{esc(t['hero_cta1'])}</a>
        </div>
        <div class="cta2-r">
          <div class="rv"><span class="cta-l">{'Skambinkite' if lang=='lt' else 'Call'}</span><a href="tel:+37069911770">+370 699 11770</a></div>
          <div class="rv"><span class="cta-l">{'Rašykite' if lang=='lt' else 'Write'}</span><a href="mailto:direktorius@g-architektai.lt">direktorius@g-architektai.lt</a></div>
          <div class="rv"><span class="cta-l">{'Užsukite' if lang=='lt' else 'Visit'}</span><span>Vilniaus g. 27, Kaunas</span></div>
        </div>
      </div>
    </div>
  </section>
</main>"""
    return h + body + footer(lang)

# ---------- ARCHIVE ----------
PREVIEW = {'vienybes-aikste': 'vienybes-6', 'kino-teatras-daina': 'daina-1', 'savanoriu-verslo-centras': 'savanoriu-1', 'siusk-pigiau-biurai': 'siuskp-1', 'namas-bold': 'bold-1', 'pirties-namas': 'sauna-1', 'tylusis-minimalizmas': 'tylusis-1', 'upes-apartamentai': 'upes-1', 'kopos-namuose': 'kopos-1', 'man-cave': 'mancave-1', 'hyge-zverynas': 'hyge-1', 'huracan-coffee': 'huracan-1'}

def page_archive(lang):
    t = T[lang]
    path = "/projektai/" if lang == "lt" else "/en/projects/"
    alt = "/en/projects/" if lang == "lt" else "/projektai/"
    def purl(p): return f"/projektai/{p['slug']}/" if lang == "lt" else f"/en/projects/{p['slug_en']}/"
    rows = ""
    previews = ""
    for pi, p in enumerate(PROJECTS):
        pid = PREVIEW[p["slug"]]
        m = META.get(pid)
        if m:
            w0 = min(x for x in m["widths"] if x >= 900) if any(x >= 900 for x in m["widths"]) else max(m["widths"])
            previews += f'<figure class="ap-slide{" is-on" if pi == 0 else ""}" data-i="{pi}"><img src="/assets/img/w/{pid}-{w0}.webp" alt="" loading="lazy" decoding="async"></figure>'
    for p in PROJECTS:
        th = "th-" + {"vienybes-aikste":"vienybes","kino-teatras-daina":"daina","savanoriu-verslo-centras":"savanoriu",
                      "siusk-pigiau-biurai":"siuskp","namas-bold":"bold","pirties-namas":"sauna","tylusis-minimalizmas":"tylusis",
                      "upes-apartamentai":"upes","kopos-namuose":"kopos","man-cave":"mancave","hyge-zverynas":"hyge","huracan-coffee":"huracan"}[p["slug"]]
        rows += f"""
    <a class="arow rv" href="{purl(p)}" data-t="{p['typ']}" data-p="{p['prog']}">
      <figure class="arow-fig"><div class="imgw">{img_tag(th, "(max-width: 640px) 34vw, 220px", alt=p['name'][lang])}</div></figure>
      <span class="arow-name">{esc(p['name'][lang])}</span>
      <span class="arow-meta">{esc(p['city'][lang])}</span>
      <span class="arow-meta">{esc(p['prog_label'][lang])}</span>
      <span class="arow-meta arow-meta--st">{esc(p['status'][lang])}</span>
      <span class="arow-arr" aria-hidden="true">→</span>
    </a>"""
    title = ("Projektai — Giedraitis / Architektai" if lang == "lt" else "Projects — Giedraitis / Architektai")
    desc = t["proj_intro"]
    h = head(lang, title, desc, path, alt, og_img="/assets/og/og-projects.jpg")
    h += lang_pair("/projektai/", "/en/projects/")
    h += nav(lang, current=path)
    body = f"""
<main id="main" class="pagetop">
  <section class="sec sec--first">
    <div class="wrap">
      <h1 class="page-h rv-mask">{mask(t['proj_h'])}</h1>
      <p class="page-intro rv">{esc(t['proj_intro'])}</p>
      <div class="filters rv" id="filters">
        <div class="fgroup" role="group" aria-label="{esc(t['f_type'])}">
          <span class="flabel">{esc(t['f_type'])}</span>
          <button class="fbtn is-on" data-f="t" data-v="">{esc(t['f_all'])}</button>
          <button class="fbtn" data-f="t" data-v="arch">{esc(t['f_arch'])}</button>
          <button class="fbtn" data-f="t" data-v="int">{esc(t['f_int'])}</button>
        </div>
        <div class="fgroup" role="group" aria-label="{esc(t['f_prog'])}">
          <span class="flabel">{esc(t['f_prog'])}</span>
          <button class="fbtn is-on" data-f="p" data-v="">{esc(t['f_all'])}</button>
          <button class="fbtn" data-f="p" data-v="gyv">{esc(t['f_gyv'])}</button>
          <button class="fbtn" data-f="p" data-v="kom">{esc(t['f_kom'])}</button>
          <button class="fbtn" data-f="p" data-v="vie">{esc(t['f_vie'])}</button>
        </div>
      </div>
      <div class="arch2">
        <div class="alist" id="alist">{rows}</div>
        <div class="apreview" aria-hidden="true"><div class="ap-stage" id="apStage">{previews}</div></div>
      </div>
    </div>
  </section>
</main>"""
    return h + body + footer(lang)

# ---------- PROJECT ----------
THUMB = {"vienybes-aikste":"vienybes","kino-teatras-daina":"daina","savanoriu-verslo-centras":"savanoriu",
         "siusk-pigiau-biurai":"siuskp","namas-bold":"bold","pirties-namas":"sauna","tylusis-minimalizmas":"tylusis",
         "upes-apartamentai":"upes","kopos-namuose":"kopos","man-cave":"mancave","hyge-zverynas":"hyge","huracan-coffee":"huracan"}

def page_project(lang, p, prev_p, next_p):
    t = T[lang]
    path = f"/projektai/{p['slug']}/" if lang == "lt" else f"/en/projects/{p['slug_en']}/"
    alt = f"/en/projects/{p['slug_en']}/" if lang == "lt" else f"/projektai/{p['slug']}/"
    def purl(x): return f"/projektai/{x['slug']}/" if lang == "lt" else f"/en/projects/{x['slug_en']}/"
    facts = "".join(f'<div class="fact rv"><dt>{esc(k[lang])}</dt><dd>{esc(v[lang])}</dd></div>' for k, v in p["facts"])
    hero_id = p["imgs"][0][1]
    hero_tall = orient(hero_id) == "tall"
    body_html = f'<div class="wrap proj-body rv"><p>{esc(p["body"][lang])}</p></div>' if p.get("body") else ""
    essay = ""
    for item in p["imgs"][1:]:
        if item[0] == "wide":
            if orient(item[1]) == "tall":
                essay += f'<figure class="es es--tall rv-img"><div class="imgw">{img_tag(item[1], "(max-width: 900px) 100vw, 54vw", alt=p["name"][lang])}</div></figure>'
            else:
                essay += f'<figure class="es es--wide rv-img"><div class="imgw">{img_tag(item[1], "(max-width: 900px) 100vw, 111vh", alt=p["name"][lang])}</div></figure>'
        elif item[0] == "big":
            if orient(item[1]) == "tall":
                essay += f'<figure class="es es--big es--big-tall rv-img"><div class="imgw">{img_tag(item[1], "(max-width: 900px) 100vw, 48vw", alt=p["name"][lang])}</div></figure>'
            else:
                essay += f'<figure class="es es--big rv-img"><div class="imgw">{img_tag(item[1], "(max-width: 900px) 100vw, 66vw", alt=p["name"][lang])}</div></figure>'
        elif item[0] == "pair":
            a = img_tag(item[1], "(max-width: 640px) 100vw, 46vw", alt=p["name"][lang])
            b = img_tag(item[2], "(max-width: 640px) 100vw, 46vw", alt=p["name"][lang]) if len(item) > 2 and META.get(item[2]) else ""
            if b:
                essay += f'<div class="es es--pair"><figure class="rv-img"><div class="imgw">{a}</div></figure><figure class="rv-img"><div class="imgw">{b}</div></figure></div>'
            else:
                essay += f'<figure class="es es--big rv-img"><div class="imgw">{a}</div></figure>'
        elif item[0] == "body":
            pass
    title = f"{p['name'][lang]} — Giedraitis / Architektai"
    h = head(lang, title, p["lead"][lang][:155], path, alt, og_img="/assets/og/og-projects.jpg")
    h += lang_pair(f"/projektai/{p['slug']}/", f"/en/projects/{p['slug_en']}/")
    h += nav(lang, current=("/projektai/" if lang == "lt" else "/en/projects/"))
    body = f"""
<main id="main" class="pagetop">
  <article>
    <header class="sec sec--first proj-head">
      <div class="wrap">
        <p class="crumb rv"><a href="{'/projektai/' if lang=='lt' else '/en/projects/'}">{esc(t['proj_h'])}</a> / {esc(p['prog_label'][lang])}</p>
        <h1 class="page-h page-h--over rv-mask">{mask(p['name'][lang])}</h1>
        <p class="proj-meta rv">{esc(p['city'][lang])} — {esc(p['prog_label'][lang])} — {esc(p['status'][lang])}</p>
      </div>
      <figure class="proj-hero{' proj-hero--tall' if hero_tall else ''} rv-img"{(' style="' + ('--hf: ' + p['hero_focus'] + ';' if p.get('hero_focus') else '') + ('--ha: ' + p['hero_aspect'] + ';' if p.get('hero_aspect') else '') + ('--hwcap: ' + p['hero_wcap'] + ';' if p.get('hero_wcap') else '') + '"') if (p.get('hero_focus') or p.get('hero_aspect')) else ''}><div class="imgw">{img_tag(hero_id, "(max-width: 900px) 100vw, 58vw" if hero_tall else "(max-width: 900px) 100vw, 111vh", alt=p['name'][lang], eager=True)}</div></figure>
      <div class="wrap proj-intro">
        <p class="proj-lead rv">{esc(p['lead'][lang])}</p>
        <dl class="facts facts--side">{facts}</dl>
      </div>
    </header>
    <div class="essay wrap wrap--wide">{essay}</div>
    {body_html}
    <nav class="projnav wrap" aria-label="{esc(t['next_p'])}">
      <a class="projnav-a" href="{purl(prev_p)}">
        <span class="projnav-l">← {esc(t['prev_p'])}</span><span class="projnav-n">{esc(prev_p['name'][lang])}</span>
      </a>
      <a class="projnav-a projnav-a--r" href="{purl(next_p)}">
        <span class="projnav-fig imgw">{img_tag('th-' + THUMB[next_p['slug']], "220px", alt="")}</span>
        <span><span class="projnav-l">{esc(t['next_p'])} →</span><span class="projnav-n">{esc(next_p['name'][lang])}</span></span>
      </a>
    </nav>
  </article>
</main>"""
    return h + body + footer(lang)

# ---------- STUDIO ----------
def page_studio(lang):
    t = T[lang]
    path = "/studija/" if lang == "lt" else "/en/studio/"
    alt = "/en/studio/" if lang == "lt" else "/studija/"
    manifesto = {
     "lt": ["Esame architektai Justina ir Rimantas. Netikėta, bet ta pati architektūra mus suvedė ir į bendrą šeimą. Nuo pat pradžių kūryba ir mūsų gyvenimas buvo neatsiejami. Architektūra tapo tiltu, jungiančiu idėjas, svajones ir gyvenimo ritmą.",
            "Šioje srityje dirbame jau daugelį metų, tačiau kiekvienas projektas mums — tarsi naujas pokalbis, nauja istorija, naujas pažinimas. Mums tikrai rūpi, kaip žmogus jaučiasi savo erdvėje — nesvarbu, ar tai namai, ar miesto aikštė. Todėl visada stengiamės išgirsti, suprasti ir kartu atrasti geriausius sprendimus.",
            "Dažnai sakoma, kad geras architektas turi turėti savo braižą, pagal kurį jį būtų galima atpažinti. O mes manome, kad kaip unikalus kiekvienas žmogus, miestas ar kompanija, taip ir architektūra turėtų būti savita, gyva ir atspindinti skirtingus pasaulius."],
     "en": ["We are architects Justina and Rimantas. Unexpectedly, the same architecture also brought us together as a family. From the very beginning, creative work and our life have been inseparable. Architecture became a bridge connecting ideas, dreams and the rhythm of life.",
            "We have worked in this field for many years, yet every project feels like a new conversation, a new story, a new acquaintance. We truly care how a person feels in their space — whether it is a home or a city square. So we always try to listen, to understand, and to find the best solutions together.",
            "It is often said that a good architect should have a recognisable signature. We think that, just as every person, city or company is unique, architecture too should be distinct, alive, and reflect different worlds."],
    }
    recog = {
     "lt": [("German Design Award", "„Miesto erdvės“ kategorija už Vienybės aikštę, kartu su „3deluxe“."),
            ("UNESCO paveldo objektai", "Kauno modernizmo pastato — kino teatro „Daina“ — restauracija pagal archyvinę V. Landsbergio-Žemkalnio medžiagą."),
            ("„Armstrong“ pripažinimas", "33 m² „Huracán Coffee“ kioskas „Akropolyje“ — pasak gamintojo, vienas geriausių objektų su jo produkcija."),
            ("Vieša erdvė kalba", "VDA Kauno fakulteto publikacija apie Vienybės aikštės istoriją; pranešimai „Gildus“ klube ir „Nieko riba“ scenoje.")],
     "en": [("German Design Award", "Urban Space category for Unity Square, together with 3deluxe."),
            ("UNESCO heritage buildings", "Restoration of the modernist “Daina” cinema in Kaunas, based on the archival drawings of V. Landsbergis-Žemkalnis."),
            ("Recognised by Armstrong", "The 33 m² Huracán Coffee kiosk in Akropolis — per the manufacturer, one of the best projects with its products."),
            ("Talks & publications", "A Vilnius Academy of Arts publication on the history of Unity Square; talks at the Gildus club and on the Nieko riba stage.")],
    }
    title = ("Studija — Giedraitis / Architektai" if lang == "lt" else "Studio — Giedraitis / Architektai")
    desc = t["studio_p"]
    h = head(lang, title, desc, path, alt, og_img="/assets/og/og-studio.jpg")
    h += lang_pair("/studija/", "/en/studio/")
    h += nav(lang, current=path)
    body = f"""
<main id="main" class="pagetop">
  <section class="sec sec--first">
    <div class="wrap studio-hero">
      <div class="studio-hero-tx">
        <h1 class="page-h rv-mask">{mask(t['studija_title'])}</h1>
        <p class="page-intro rv">{esc(t['studio_p'])}</p>
        <ul class="statfacts statfacts--studio rv">
          <li><span>Justina Giedraitė</span><span>{'Architektė' if lang=='lt' else 'Architect'}</span></li>
          <li><span>Rimantas Giedraitis</span><span>{'Architektas, direktorius' if lang=='lt' else 'Architect, director'}</span></li>
          <li><span>{'Studija' if lang=='lt' else 'Studio'}</span><span>{'Vilniaus g. 27, Kaunas · nuo 2006 m.' if lang=='lt' else 'Vilniaus st. 27, Kaunas · since 2006'}</span></li>
        </ul>
      </div>
      <figure class="studio-hero-fig rv-img"><div class="imgw">{img_tag("stud-portrait", "(max-width: 900px) 100vw, 46vw", alt="Justina ir Rimantas Giedraičiai")}</div></figure>
    </div>
  </section>
  <section class="sec">
    <div class="wrap manif">
      <h2 class="rv">{'Apie mus — mūsų žodžiais' if lang=='lt' else 'About us — in our own words'}</h2>
      <div class="manif-tx">{"".join(f'<p class="rv">{esc(x)}</p>' for x in manifesto[lang])}
      <p class="manif-sign rv">{'— Justina ir Rimantas Giedraičiai (iš studijos prisistatymo)' if lang=='lt' else '— Justina & Rimantas Giedraitis, from the studio’s introduction (translated)'}</p></div>
    </div>
  </section>
  <section class="sec">
    <div class="wrap">
      <h2 class="rv">{'Pripažinimas' if lang=='lt' else 'Recognition'}</h2>
      <ul class="recog">{"".join(f'<li class="rv"><span>{esc(a)}</span><span>{esc(b)}</span></li>' for a, b in recog[lang])}</ul>
    </div>
  </section>
  <section class="sec">
    <div class="wrap studio-office">
      <figure class="rv-img"><div class="imgw">{img_tag("stud-office", "(max-width: 900px) 100vw, 60vw", alt="Studija, Kauno senamiestis")}</div></figure>
      <div class="studio-office-tx">
        <h2 class="rv">{'Studija senamiestyje' if lang=='lt' else 'A studio in the Old Town'}</h2>
        <p class="rv">{'Dirbame Kauno senamiestyje, Vilniaus g. 27 — čia vyksta pirmieji pokalbiai, maketai ir medžiagų pasirinkimai.' if lang=='lt' else 'We work in Kaunas Old Town, at Vilniaus st. 27 — first conversations, models and material choices happen here.'}</p>
        <p class="rv career-l">{esc(t['career'])} <a href="mailto:direktorius@g-architektai.lt">{esc(t['career_cta'])} →</a></p>
      </div>
    </div>
  </section>
  <section class="sec">
    <div class="wrap fbline rv">
      <p>{'Kasdienybė, procesas ir rubrika „Atsako architektai“ — mūsų „Facebook“ ir „Instagram“ paskyrose.' if lang=='lt' else 'Daily practice, process and the “Architects answer” series — on our Facebook and Instagram.'}</p>
      <p class="fbline-links"><a href="https://www.facebook.com/garchitektai/" target="_blank" rel="noopener">Facebook</a><a href="https://www.instagram.com/giedraitis_architektai/" target="_blank" rel="noopener">Instagram</a></p>
    </div>
  </section>
</main>"""
    return h + body + footer(lang)

# ---------- CONTACT ----------
def page_contact(lang):
    t = T[lang]
    path = "/kontaktai/" if lang == "lt" else "/en/contact/"
    alt = "/en/contact/" if lang == "lt" else "/kontaktai/"
    title = ("Kontaktai — Giedraitis / Architektai" if lang == "lt" else "Contact — Giedraitis / Architektai")
    desc = ("Studija Kaune, Vilniaus g. 27. Tel. +370 699 11770, direktorius@g-architektai.lt."
            if lang == "lt" else "Studio in Kaunas, Vilniaus st. 27. Phone +370 699 11770, direktorius@g-architektai.lt.")
    h = head(lang, title, desc, path, alt, og_img="/assets/og/og-home.jpg")
    h += lang_pair("/kontaktai/", "/en/contact/")
    h += nav(lang, current=path)
    osm_link = "https://www.openstreetmap.org/?mlat=54.89724&mlon=23.88554#map=17/54.89724/23.88554"
    body = f"""
<main id="main" class="pagetop">
  <section class="sec sec--first">
    <div class="wrap contact-page">
      <div class="contact-l">
        <h1 class="page-h rv-mask">{mask(t['kontaktai_title'])}</h1>
        <p class="page-intro rv">{esc(t['contact_p'])}</p>
        <div class="contact-data rv">
          <p><a class="big-a" href="tel:+37069911770">+370 699 11770</a></p>
          <p><a class="big-a" href="mailto:direktorius@g-architektai.lt">direktorius@g-architektai.lt</a></p>
          <p class="muted">Vilniaus g. 27, LT-44286 Kaunas</p>
        </div>
        <form class="form rv" id="cform" novalidate>
          <div class="frow"><label for="f-name">{esc(t['form_name'])}</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
          <div class="frow"><label for="f-contact">{esc(t['form_contact'])}</label><input id="f-contact" name="contact" type="text" autocomplete="email" required></div>
          <div class="frow"><label for="f-msg">{esc(t['form_msg'])}</label><textarea id="f-msg" name="msg" rows="4"></textarea></div>
          <button class="btn" type="submit">{esc(t['form_btn'])}</button>
          <p class="form-err" id="ferr" hidden>{'Užpildykite vardą ir kontaktą.' if lang=='lt' else 'Please fill in your name and contact.'}</p>
        </form>
        <div class="form-ok" id="fok" hidden><p class="form-ok-h">{esc(t['form_ok_h'])}</p><p>{esc(t['form_ok_p'])}</p></div>
      </div>
      <div class="contact-r rv">
        <a class="map" href="{osm_link}" target="_blank" rel="noopener" aria-label="{esc(t['map_note'])} — OpenStreetMap">
          <img src="/assets/img/map/map-1200.webp" srcset="/assets/img/map/map-720.webp 720w, /assets/img/map/map-1200.webp 1200w" sizes="(max-width: 900px) 100vw, 40vw" width="1200" height="900" alt="{esc(t['map_note'])}" loading="lazy" decoding="async">
        </a>
        <p class="muted map-cap">{esc(t['map_note'])} · <a href="{osm_link}" target="_blank" rel="noopener">OpenStreetMap</a> © OSM</p>
        <figure class="contact-office rv-img"><div class="imgw">{img_tag("stud-office2", "(max-width: 900px) 100vw, 40vw", alt="Studija, Kauno senamiestis")}</div></figure>
      </div>
    </div>
  </section>
</main>"""
    return h + body + footer(lang)

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)
    print("wrote", path)

def main():
    write("index.html", page_index("lt"))
    write("en/index.html", page_index("en"))
    write("projektai/index.html", page_archive("lt"))
    write("en/projects/index.html", page_archive("en"))
    for i, p in enumerate(PROJECTS):
        prev_p = PROJECTS[(i - 1) % len(PROJECTS)]
        next_p = PROJECTS[(i + 1) % len(PROJECTS)]
        write(f"projektai/{p['slug']}/index.html", page_project("lt", p, prev_p, next_p))
        write(f"en/projects/{p['slug_en']}/index.html", page_project("en", p, prev_p, next_p))
    write("studija/index.html", page_studio("lt"))
    write("en/studio/index.html", page_studio("en"))
    write("kontaktai/index.html", page_contact("lt"))
    write("en/contact/index.html", page_contact("en"))
    # sitemap + robots
    urls = ["/", "/projektai/", "/studija/", "/kontaktai/", "/en/", "/en/projects/", "/en/studio/", "/en/contact/"]
    urls += [f"/projektai/{p['slug']}/" for p in PROJECTS] + [f"/en/projects/{p['slug_en']}/" for p in PROJECTS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
    sm += "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    # favicon
    fav = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#1b1a18"/><path d="M40 10 L28 54" stroke="#f5f3ef" stroke-width="5" fill="none"/></svg>"""
    write("favicon.svg", fav)

if __name__ == "__main__":
    main()
