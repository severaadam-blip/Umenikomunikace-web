# Generátor podstránek webu (návody, služby, lektor).
# Spuštění z kořene repozitáře:  python3 _zdroj/stranky.py
# Upravte texty níže a skript znovu spusťte. Složka _zdroj se na web nenahrává (.assetsignore).
import json, os, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = 'https://www.umenikomunikace.com/'
APP = 'https://app.umenikomunikace.com/'
DATUM = '2026-12-29'
# Stránky, jejichž text se měnil později než DATUM. Datum se propíše do stránky, JSON-LD a sitemap.xml.
UPRAVENO = {
    'medialni-trenink': '2026-12-30',
    'firemni-skoleni-komunikace': '2026-12-30',
    'navody/darvo': '2026-12-30',
    'navody/podsouvaci-otazky': '2026-12-30',
}
def upraveno(path):
    return UPRAVENO.get(path, DATUM)
PUVODNI = json.load(open(os.path.join(ROOT, '_zdroj', 'puvodni_navody.json'), encoding='utf-8'))

def say(t):
    return f'<p class="say">{t}</p>'

def shrnuti(body):
    return '<div class="sum"><span class="mono">Ve zkratce</span><ul>' + ''.join(f'<li>{b}</li>' for b in body) + '</ul></div>'

# ---------------------------------------------------------------- návody
NAVODY = []

def navod(slug, title, h1, desc, kratce, body, publikovano='2026-11-17', souvisi=(), cviceni=None):
    NAVODY.append(dict(slug=slug, title=title, h1=h1, desc=desc, kratce=kratce, body=body,
                       publikovano=publikovano, souvisi=souvisi, cviceni=cviceni))

navod('podsouvaci-otazky',
  'Sugestivní (podsouvací) otázka: příklady a jak odpovědět | Umění komunikace',
  'Sugestivní otázka: jak na ni odpovědět',
  'Sugestivní neboli podsouvací otázka vám vkládá odpověď do úst. Co to je, příklady a šest technik z mediálního tréninku, jak na ni odpovědět a nepřijmout její premisu.',
  ['Sugestivní (podsouvací) otázka chce, abyste přijali její premisu. „Ano“ i „ne“ ji potvrzuje.',
   'Ptejte se na zdroj, pojmenujte podmiňovací způsob a nepřebírejte slova z otázky.',
   'U otázek typu „Už jste přestal…?“ odmítněte premisu a přemostěte ke skutečnému problému.',
   'Když má tazatel pravdu, realitu uznejte a řekněte, co uděláte příště.'],
  PUVODNI['podsouvaci-otazky'], souvisi=('retez-parafrazi', 'vynucena-odpoved', 'chyby-v-rozhovoru'),
  cviceni='Podsouvací otázky')

navod('retez-parafrazi',
  'Řetěz parafrází: jak zastavit přeformulování odpovědi | Umění komunikace',
  'Řetěz parafrází: jak se nenechat posunout',
  'Moderátor vaši odpověď opakovaně přeformuluje („Chcete tím říct…“) a posouvá ji tam, kam chce. Jak řetěz parafrází poznat a zastavit, s větami z mediálního tréninku.',
  ['Řetěz parafrází je opakované „Chcete tím říct…“, které vaši odpověď posouvá jinam.',
   'Na všechny další otázky k tématu odpovídejte stejně jako na první.',
   'Řetěz ukončete krátkým obratem, například „Já už jsem vám odpověděl.“',
   'Nepřebírejte slova moderátora a znovu nevysvětlujte.'],
  PUVODNI['retez-parafrazi'], souvisi=('podsouvaci-otazky', 'zmena-tematu', 'darvo'),
  cviceni='Řetěz parafrází')

navod('darvo',
  'Co je DARVO: manipulativní technika a jak se bránit | Umění komunikace',
  'Co je DARVO a jak ho poznat',
  'DARVO je manipulativní technika: popřít, zaútočit a obrátit role oběti a viníka. Příklady vět, podle kterých metodu DARVO poznáte, a šest kroků, jak se bránit.',
  ['DARVO znamená Deny, Attack, Reverse Victim and Offender: popřít, zaútočit, obrátit role.',
   'Slouží k úniku od odpovědnosti a k přenesení viny na toho, kdo na problém upozornil.',
   'Obrana: rozpoznat vzorec, vymezit hranice, vést si záznamy a nebýt v tom sám.',
   'V diskusi se nenechte odvést k obhajobě sebe sama a vraťte se k faktům.'],
  PUVODNI['darvo'], souvisi=('argumentacni-fauly', 'retez-parafrazi', 'podsouvaci-otazky'),
  cviceni='Rozpoznej faul (část DARVO)')

FAULY = [
 ('Apel na lid', '„Mléko je dobré na kosti, to ví každý.“', 'To, že něco ví každý, ještě neznamená, že je to pravda.', 'Zeptejte se na zdroj: „Odkud tu informaci máte?“'),
 ('Šikmá plocha', '„Pokud zlegalizujeme marihuanu, budou všichni chtít zlegalizovat i heroin.“', 'Malý krok má údajně vést k řetězové reakci, ale chybí důkaz. Příbuzné apelu na strach.', None),
 ('Falešné dilema', '„Kdo nepřijde na demonstraci, podporuje vládu.“', 'Mluvčí nabízí jen dvě možnosti a ostatní zamlčuje.', None),
 ('Sloučená otázka', '„Přestal už jste bít svou ženu?“', 'Ano i ne obsahují předpoklad, že ji bijete nebo jste bil.', 'Neodpovídejte ano ani ne. Odmítněte premisu.'),
 ('Slaměný panák', '„Lepšolidé se považují za vzdělané a ostatní mají za hlupáky.“', 'Mluvčí vytvoří zkreslenou verzi postojů oponenta a bojuje s vlastním výtvorem.', None),
 ('Útok na osobnost', '„Ty mi nemáš co říkat, abych nepil. Sám piješ jak duha.“', 'Mluvčí ignoruje argument a obrací téma proti oponentovi.', None),
 ('Apel na nevědomost', '„Nikde jsem nečetl, že je ta houba jedovatá, takže je jedlá.“', 'Neznalost mluvčího nepotvrzuje pravdivost tvrzení.', None),
 ('Přesun důkazního břemene', '„Říkám, že je to přirozený cyklus. Dokažte mi, že nemám pravdu.“', 'Mluvčí chce, aby oponent vyvrátil tvrzení, které on sám odmítá dokázat.', '„Důkaz je na tom, kdo tvrzení přináší. Na čem ho zakládáte?“'),
 ('Apel na strach', '„Až budou první mrtví, budeme se ptát, co jsme udělali, aby se to nestalo.“', 'Tvrzení stojí na strachu, který mluvčí sám vyvolává, bez argumentů.', None),
 ('Apel na autoritu', '„Někde jsem četl, že internet je plný fake news.“', 'Citovat odborníka faul není. Faul je „je to pravda, protože to řekl“, nebo odvolání na anonymní zdroj.', None),
 ('Apel na soucit', '„Je už moc starý. Bylo by nelidské, aby ho odsoudili.“', 'Mluvčí zneužívá soucit, aby dosáhl svého.', None),
 ('Apel na lichotky', '„Každý inteligentní člověk se mnou musí souhlasit.“', 'Dává na výběr: buď souhlasíte, nebo nejste inteligentní.', None),
 ('Falešná stopa', '„Proč bych se měl omlouvat, když on je ještě horší?“', 'Místo odpovědi přináší nesouvisející fakta nebo provinění jiných.', None),
 ('Záměna souvislosti a příčiny', '„Ti mladí poslouchají metal a perou se. Metal z nich dělá násilníky.“', 'Když se dva jevy vyskytují spolu, neznamená to, že jeden způsobuje druhý.', None),
 ('Chybné sloučení', '„Když se v divadle někdo postaví, vidí lépe. Když se postaví všichni, vidí všichni lépe.“', 'Vlastnost jednotlivce se nedá bez důkazu přenést na celek.', None),
 ('Vnitřní rozpor', '„Nikdo tam nechodí, protože je tam pořád plno.“', 'Dva výroky si navzájem odporují.', None),
 ('Unáhlený závěr', '„Podívej, jak je oblečená. To je jasné, co je zač.“', 'Mluvčí ignoruje všechna jiná vysvětlení a soudí z předsudku.', None),
 ('Apel na obvyklý postup', '„Většina řidičů jezdí o 15 km/h rychleji. Policie to obvykle toleruje.“', 'To, že se něco běžně dělá, neznamená, že je to správně.', None),
 ('Apel na názor', '„Většina lidí si přeje vystoupit z EU. To je můj názor.“', 'Ověřitelný údaj je vydávaný za názor, aby byl nenapadnutelný.', '„Z jakého zdroje tu informaci máte? Já mám jiné.“'),
 ('Důkaz statistikou', '„V závodě skončil jeden kandidát druhý, jeho soupeř předposlední.“', 'Samotná čísla nejsou argument. Běžci byli jen dva a „předposlední“ soupeř vyhrál.', None),
 ('Vynucený kompromis', '„Chceš za dům 3 miliony, já ti dám korunu. Dohodneme se na půlce?“', 'Radikální výchozí postoj, aby „kompromis“ vyšel výhodně pro mluvčího.', None),
 ('Záchrana ad hoc', '„Fotky ze satelitů mohou být upravené, takže Země je placatá.“', 'Mluvčí odmítá všechny důkazy a trvá na svém.', None),
]
fauly_html = ''.join(
  f'<h3>{i}. {n}</h3><p class="say">{t.strip("„“")}</p><p>{w}</p>' + (f'<p><b>Jak reagovat:</b> {f}</p>' if f else '')
  for i, (n, t, w, f) in enumerate(FAULY, 1))
navod('argumentacni-fauly',
  'Argumentační fauly: 22 nejčastějších s příklady | Umění komunikace',
  'Argumentační fauly: přehled s příklady',
  'Přehled 22 argumentačních faulů s příklady z debat a jak na ně reagovat: apel na lid, slaměný panák, falešné dilema, útok na osobnost, přesun důkazního břemene a další.',
  ['Argumentační faul je tvrzení, které vypadá jako argument, ale pravdivost nedokazuje.',
   'Nejčastější v debatách: apel na lid, slaměný panák, falešné dilema, útok na osobnost, přesun důkazního břemene.',
   'Univerzální obrana: pojmenujte faul a zeptejte se na zdroj nebo důkaz.',
   'Faul použitý jako vlastní odpověď je riskantní: může působit arogantně a obrátit sympatie publika.'],
  '<p class="lead">Argumentační faul je tvrzení, které vypadá jako argument, ale ve skutečnosti nic nedokazuje. Kdo faul pozná, nenechá se jím zatlačit do obrany. Tady je 22 faulů, se kterými se v debatách, poradách i rozhovorech s médii setkáte nejčastěji.</p>'
  + fauly_html +
  '<h2>Smíte faul použít sami?</h2><p>Některé fauly, například odpověď otázkou nebo přesun důkazního břemene, se dají použít jako obrana proti dotěrným dotazům. Je to ale riskantní: snadno působíte arogantně nebo útočně a publikum se může přiklonit k druhé straně. Bezpečnější je faul klidně pojmenovat a vrátit se k faktům.</p>',
  publikovano=DATUM, souvisi=('darvo', 'podsouvaci-otazky', 'zmena-tematu'), cviceni='Rozpoznej faul')

NESVARY = [
 ('Otazník na konci věty', 'Kdo vyletěl jako první do vesmíru?', 'Gagarin?', 'Odpověď vyslovená s otazníkem zní nejistě, i když je správná.', 'Gagarin.'),
 ('Odpověď otázkou', 'Pije ředitel alkohol?', 'To je zajímavá otázka. Vy ano?', 'Působí nadřazeně, nebo jako by mluvčí nevěděl, co odpovědět.', 'Věcná odpověď oznamovací větou s tečkou.'),
 ('Opakování otázky', 'Kolik členů má Senát?', 'Kolik členů má Senát? No…', 'Prozrazuje nejistotu a neznalost.', 'Když to nevíte jistě: „Ověřím to a za pět minut vám zavolám.“'),
 ('Komentování otázky', 'Proč se zdražuje vodné?', 'Je dobře, že se na to ptáte. To je výborná otázka.', 'Kdo komentuje otázku, získává čas a působí nevěrohodně.', 'Vodné se zvedá kvůli opravě čističky.'),
 ('Souvětí s ALE', 'Co budete dělat s tak velkou ztrátou?', 'Loni byla naše ztráta 10 milionů, ale letos jsme v zisku 20 milionů.', 'Novinář si vybere horší půlku. Titulek zní „Ztráta 10 milionů“.', 'Letos jsme v zisku 20 milionů.'),
 ('No comment', 'Odstoupíte?', 'No comment.', 'Divák si domyslí to nejhorší.', 'Rozhodnutí oznámím v pondělí na zastupitelstvu.'),
 ('Vyhýbání se odpovědi', 'Jednáte o prodeji pozemku?', 'To nemohu ani potvrdit, ani vyvrátit.', 'Vyhýbání se přímé odpovědi zní jako potvrzení.', 'O prodeji rozhoduje zastupitelstvo. Žádný návrh na stole nemá.'),
 ('Vysvětlování (protože)', 'Proč jste zakázku zrušili?', 'Zrušili jsme ji, protože, víte, ta situace byla taková, že vlastně…', 'Větvení a dovysvětlování dává najevo, že protějšek nepochopil, a nejde střihnout.', 'Zakázku jsme zrušili. Firma nedodržela termín.'),
 ('Slovní plevel', None, 'Rád bych vyzdvihl vlastně éé praktičnost vozu éé prostornost…', 'Slovní plevel znemožňuje střih a ubírá důvěryhodnost.', 'Rád bych vyzdvihl praktičnost vozu. Má velký úložný prostor.'),
 ('Omlouvání se', None, 'Lidově řečeno, trochu jsme to nestihli.', 'Neomlouvejte se. Patří sem i „lidově řečeno“.', 'Termín jsme posunuli na březen.'),
 ('Sloveso na konci', None, 'Vítěz soutěže, který postoupil do Evropské ligy vítězstvím nad favoritem, dnes s hostujícím týmem vysoko 8:0 prohrál.', 'Posluchač čeká na sloveso a mezitím ztrácí pozornost.', 'Vítěz soutěže dnes prohrál 8:0.'),
 ('Vyplňování ticha', None, '…no a jinak, abych to trochu odlehčil, my jsme vlastně ještě loni uvažovali i o…', 'Kdo vyplňuje ticho, řekne i to, co říct nechtěl. Nic není mimo záznam.', 'Odpovězte a mlčte. Případně: „Máte další dotazy?“'),
]
def nesvar(i, n, q, a, w, f):
    qq = f'<p><b>Otázka:</b> {q}</p>' if q else ''
    return f'<h3>{i}. {n}</h3><div class="box">{qq}<p><b>Špatně:</b> „{a}“</p><p><b>Lépe:</b> {f if f.endswith("“") or f.startswith("Když") or f.startswith("Odpovězte") or f.startswith("Věcná") else "„"+f+"“"}</p></div><p>{w}</p>'
navod('chyby-v-rozhovoru',
  'Chyby v rozhovoru s novinářem: 12 nešvarů a jak je opravit | Umění komunikace',
  'Zabiják otazník: 12 chyb v rozhovoru s novinářem',
  'Otazník na konci věty, souvětí s ALE, „no comment“ nebo vyplňování ticha. Dvanáct nejčastějších chyb v rozhovoru s médii, ukázky špatné a lepší odpovědi.',
  ['Odpovídejte oznamovací větou s tečkou. Otazník na konci zní nejistě.',
   'Dobrou zprávu řekněte samostatně. Ze souvětí s ALE si novinář vybere horší půlku.',
   'Nikdy neříkejte „no comment“ a nevyhýbejte se přímé odpovědi.',
   'Po odpovědi vydržte mlčet. Kdo vyplňuje ticho, řekne i to, co nechtěl.'],
  '<p class="lead">Dobře připravený obsah může pokazit jediná drobnost ve formě. Tyhle chyby z odpovědi udělají nejistou, nepoužitelnou pro střih, nebo novináři rovnou nabídnou titulek, který jste nechtěli. Každá je s ukázkou špatné a lepší odpovědi.</p>'
  + ''.join(nesvar(i, *x) for i, x in enumerate(NESVARY, 1)) +
  '<h2>Desatero v kostce</h2><ul><li>Krátké věty zakončené tečkou.</li><li>Neodpovídejte otázkou, neopakujte otázku a nekomentujte ji.</li><li>Pozor na ALE: dobrou zprávu řekněte samostatně.</li><li>Žádný slovní plevel: vlastně, jakoby, éé.</li><li>Nevysvětlujte přes „protože“.</li><li>Neomlouvejte se a nikdy neříkejte „no comment“.</li><li>Konkrétní čísla a fakta.</li><li>Odpověď do 20 sekund, aby se vešla do střihu.</li><li>Po odpovědi mlčte.</li><li>Pozor na drobnosti: žoviálnost, sloveso na konci, chybné tvary slov (kvůli × díky).</li></ul>',
  publikovano=DATUM, souvisi=('kratke-odpovedi', 'podsouvaci-otazky', 'zahajeni-projevu'), cviceni='Odhal nešvar')

navod('zmena-tematu',
  'Jak změnit téma v rozhovoru a vrátit se ke svému sdělení | Umění komunikace',
  'Jak změnit téma v rozhovoru',
  'Tři techniky, jak v debatě nebo rozhovoru s novinářem převést řeč na své téma: posunout téma, vypíchnout důležitější a vynutit si otázku. S hotovými větami.',
  ['Začněte souhlasem s tím, co tvrdí oponent nebo moderátor. Pak změňte téma.',
   'Tři techniky: posunout téma, vypíchnout důležitější, vynutit si otázku.',
   'Nerozvádějte téma, o kterém mluvit nechcete. Odpověď držte do 20 sekund.',
   'U vynucené otázky vydržte mlčet, dokud se druhá strana nezeptá.'],
  '<p class="lead">V rozhovoru nebo debatě často přijde otázka na téma, o kterém mluvit nechcete, nebo které není to hlavní. Odmítnout ji působí jako vytáčka. Lepší je začít souhlasem a řeč plynule převést tam, kde chcete být.</p>'
  '<div class="box"><p><b>Zásada:</b> svou reakci vždy začněte tím, že vyjádříte souhlas s tvrzením oponenta, a teprve pak změňte téma.</p></div>'
  '<h2>1. Posuňte téma</h2><p>Souhlas a hned rozšíření o to, co chcete říct vy.</p>'
  + say('To je pravda, co říkáte, ale já musím zdůraznit, že…') + say('Ano, ale nejen to. My jsme dokonce…') + say('Přesně tak, jak říkáte, ale dovolte mi poznamenat, že…') +
  '<h2>2. Vypíchněte důležitější</h2><p>Uznejte otázku a postavte vedle ní věc, která je podstatnější.</p>'
  + say('S tím nelze než souhlasit, ovšem základní fakt je ten, že…') + say('Ano, ale to nejdůležitější na tomto projektu je…') + say('Ano. Za zásadní moment ale považuji…') +
  '<h2>3. Vynuťte si otázku</h2><p>Řekněte větu, která vzbudí zvědavost, a mlčte. Druhá strana se skoro vždy zeptá sama, a vy pak mluvíte o svém tématu na její otázku.</p>'
  + say('Víte ale, co je daleko důležitější?') + say('Je tady ovšem jeden problém, o kterém se prakticky neví.') + say('Na to jsme reagovali zcela originálním způsobem.') +
  '<p>Klíčové je vydržet ticho. Kdo do tří sekund začne mluvit sám, efekt zničí.</p>'
  '<h2>Čemu se vyhnout</h2><ul><li>Rozvádět téma, o kterém mluvit nechcete. Každá věta navíc je materiál pro další otázku.</li><li>Začít odporem („To není pravda…“). Působí obranně.</li><li>Dlouhý přechod. Odpověď držte zhruba do 45 slov, tedy do 20 sekund.</li></ul>',
  publikovano=DATUM, souvisi=('retez-parafrazi', 'podsouvaci-otazky', 'kratke-odpovedi'), cviceni='Změna tématu')

navod('vynucena-odpoved',
  'Vynucená odpověď: když otázka chce jen váš souhlas | Umění komunikace',
  'Vynucená odpověď: když otázka chce jen souhlas',
  'Otázky typu „Uvítal byste vyšší důchody?“ nebo „Tak jak se vám tady líbí?“ vnucují kladnou odpověď. Jak na ně odpovědět vlastními slovy a nenechat se nachytat.',
  ['Vynucená otázka obsahuje cíl, se kterým nejde nesouhlasit, nebo hodnocení, které máte potvrdit.',
   'Neodpovídejte přikývnutím ani holým „ne“.',
   'Nepřebírejte hodnocení z otázky. Mluvte vlastními slovy o konkrétním faktu.'],
  '<p class="lead">Některé otázky v sobě nesou obecně žádoucí výsledek: méně korupce, nižší ceny, vyšší příjmy. Samotný cíl se odmítá těžko, a právě proto vás otázka tlačí ke souhlasu, který se pak dá použít proti vám.</p>'
  '<h2>Jak vynucená otázka zní</h2><ul>'
  + ''.join(f'<li class="say">{q}</li>' for q in ['Tak jak se vám tady líbí?', 'To řekl moc hezky, že?', 'Vláda hospodaří s rozpočtem velmi dobře, nebo ne?', 'Jste pro zásadní změny ve vedení společnosti?', 'Uvítal byste, kdyby vám zvýšili důchod o 30 procent?']) +
  '</ul><p>Patří sem i věty, které otázkou nejsou, ale souhlas vyžadují, třeba „Pan ředitel má bezesporu pravdu.“</p>'
  '<h2>Jak odpovědět</h2><ol><li><b>Nekývejte.</b> Začít „Ano, určitě…“ znamená podepsat celé hodnocení z otázky.</li><li><b>Neodpovídejte holým „ne“.</b> Vypadá to, že jste proti samotnému cíli.</li><li><b>Nepřebírejte hodnocení.</b> Slova jako „velmi dobře“ nebo „moc hezky“ nechte tazateli.</li><li><b>Řekněte konkrétní fakt vlastními slovy.</b> Číslo, termín nebo krok, za kterým si stojíte.</li></ol>'
  '<div class="box"><p><b>Příklad:</b> <span class="say">Uvítal byste, kdyby vám zvýšili důchod o 30 procent?</span></p><p>Místo „Kdo by to neuvítal“ řekněte, co je podle vás reálné a proč, třeba s konkrétním číslem nebo podmínkou.</p></div>',
  publikovano=DATUM, souvisi=('podsouvaci-otazky', 'chyby-v-rozhovoru', 'zmena-tematu'), cviceni='Vynucená odpověď')

FRAZE = ['Určitě znáte ten pocit, když…', 'Možná máme každý jiný pohled na věc, ale v jednom se pravděpodobně shodneme…', 'Věřím, že mnozí z nás se někdy ocitli v situaci…', 'Začnu otázkou, kterou si možná kladete i vy…', 'Možná i vám se někdy stalo, že…', 'Nakonec nám všem jde o totéž: aby věci fungovaly lépe…', 'Možná se lišíme v názorech, ale cíl máme přece stejný.']
TRIK = [('Já si myslím…', 'Myslím, že se shodneme…'), ('Chci vám vysvětlit…', 'Pojďme se společně podívat…'), ('Vy byste měli…', 'Mohli bychom společně…'), ('Můj názor je…', 'Jak to vidíte vy?'), ('Já jsem přesvědčen…', 'Možná všichni cítíme…')]
navod('zahajeni-projevu',
  'Jak zahájit projev, prezentaci nebo přednášku: první věty | Umění komunikace',
  'Jak zahájit projev, prezentaci nebo přednášku',
  'Prvních pár vět rozhoduje, jestli vás lidé budou poslouchat. Úvodní věty, které získají posluchače na vaši stranu, rétorický trik „méně já, více my“ a čemu se vyhnout.',
  ['Na začátku rozhoduje empatie: navažte na zkušenost posluchačů.',
   'Méně „já“, více společného pohledu: „Pojďme se společně podívat…“ místo „Chci vám vysvětlit…“.',
   'Pozor na časté „my všichni“ a „to je přece evidentní“: může působit manipulativně.',
   'Záleží i na výrazu a intonaci. Zahájení si nahrajte a podívejte se na sebe.'],
  '<p class="lead">Prvních pár vět rozhoduje, jestli vás lidé budou poslouchat. Platí to pro prezentaci, poradu, přednášku i úvod do debaty. Záleží přitom nejen na slovech, ale i na výrazu a intonaci.</p>'
  '<h2>Začněte empatií</h2><p>Posluchače nejrychleji získáte, když navážete na něco, co sami znají. Vyzkoušejte si tyhle úvodní věty nahlas a nechte si ty, které vám sedí:</p><ul>'
  + ''.join(f'<li class="say">{f}</li>' for f in FRAZE) +
  '</ul><h2>Rétorický trik: méně „já“, více společného pohledu</h2><table class="tb"><thead><tr><th>Není vhodné</th><th>Použijte raději</th></tr></thead><tbody>'
  + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in TRIK) +
  '</tbody></table>'
  '<h2>Pozor na „my všichni“</h2><p>Časté „my všichni“ může působit manipulativně a někdy funguje jako argumentační faul: odkazuje na něco, co je „přece evidentní“. Autentické ztotožnění vznikne spíš uznáním společné zkušenosti než předstíráním, že všichni smýšlejí stejně.</p>'
  '<h2>V diskusi s oponentem</h2><p>Vždy se empaticky ztotožněte s dotazem. Neodbývejte otázku, odpovídejte korektně a oponenta do diskuse zapojte.</p>'
  '<h2>Vyzkoušejte si to</h2><p>Napište si první dvě tři věty svého zahájení a pak je řekněte do kamery. Teprve na záznamu poznáte, jestli byste tomu člověku věřili i vy.</p>',
  publikovano=DATUM, souvisi=('kratke-odpovedi', 'chyby-v-rozhovoru', 'zmena-tematu'), cviceni='Zahájení projevu')

navod('kratke-odpovedi',
  'Jak mluvit krátce a ve větách: odpověď do 20 sekund | Umění komunikace',
  'Jak mluvit krátce: odpověď do 20 sekund',
  'Dlouhé souvětí se ve vysílání nedá střihnout a posluchač se v něm ztratí. Jak mluvit v krátkých větách s tečkou, jaké tempo a délka odpovědi fungují a jak to trénovat.',
  ['Odpověď pro média by se měla vejít do 20 sekund, zhruba 45 slov.',
   'Mluvte ve větách zakončených tečkou, ideálně do 12 slov na větu.',
   'Vynechte slovní plevel a spojky, které větví myšlenku: ale, protože, přičemž.',
   'Přiměřené tempo je zhruba 100 až 170 slov za minutu.'],
  '<p class="lead">Dlouhé rozvětvené souvětí se ve vysílání nedá střihnout a posluchač se v něm ztratí. Kdo mluví v krátkých větách, působí jistě a jeho sdělení přežije i střih. Tohle jsou měřítka, se kterými pracujeme v kurzu.</p>'
  '<h2>Měřítka dobré odpovědi</h2><table class="tb"><thead><tr><th>Co sledovat</th><th>Cíl</th></tr></thead><tbody>'
  '<tr><td>Délka odpovědi</td><td>do 20 sekund (zhruba 45 slov)</td></tr><tr><td>Průměrná délka věty</td><td>do 12 slov</td></tr><tr><td>Nejdelší věta</td><td>do 16 slov</td></tr><tr><td>Slovní plevel (vlastně, jakoby, éé)</td><td>0</td></tr><tr><td>Spojky ale, protože, přičemž</td><td>nejvýš jedna</td></tr><tr><td>Tempo</td><td>100 až 170 slov za minutu</td></tr></tbody></table>'
  '<h2>Proč krátké věty fungují</h2><ul><li><b>Dají se střihnout.</b> Redakce z rozhovoru použije jednu dvě věty. Když každá dává smysl sama o sobě, použije tu vaši.</li><li><b>Zní jistě.</b> Věta zakončená tečkou je tvrzení. Dlouhé souvětí zní jako hledání.</li><li><b>Neprozradí víc, než chcete.</b> Kdo větví a dovysvětluje, řekne často i to, co říct nechtěl.</li></ul>'
  '<h2>Ukázka</h2><div class="box"><p><b>Souvětí:</b> „Zakázku jsme zrušili, protože, víte, ta situace byla taková, že vlastně, jak bych to řekl, se to protáhlo, protože…“</p><p><b>Ve větách:</b> „Zakázku jsme zrušili. Firma nedodržela termín.“</p></div>'
  '<h2>Jak to trénovat</h2><ol><li>Vylosujte si téma a minutu o něm mluvte bez přípravy. Nahrajte se.</li><li>Přepis řeči upravte do krátkých vět zakončených tečkou. Vyškrtejte slovní vatu a vše, co nebylo k věci.</li><li>Téma namluvte znovu, rovnou ve větách, a porovnejte obě nahrávky.</li></ol>',
  publikovano=DATUM, souvisi=('chyby-v-rozhovoru', 'zahajeni-projevu', 'zmena-tematu'), cviceni='Improvizace a Smysluplné věty')

# Věta s odkazem na mediální trénink pod každým návodem.
TRENINK = {
    'podsouvaci-otazky': 'Sugestivní otázky vám na <a href="/medialni-trenink">mediálním tréninku</a> položíme na kameru a odpověď pak společně rozebereme.',
    'retez-parafrazi': 'Zastavit řetěz parafrází se učí nejlépe v živém rozhovoru. Nacvičíte si to na <a href="/medialni-trenink">mediálním tréninku s bývalým moderátorem</a>.',
    'chyby-v-rozhovoru': 'Které z těchto chyb děláte vy, ukáže záznam. Natočíme ho na <a href="/medialni-trenink">mediálním tréninku</a>.',
    'kratke-odpovedi': 'S lektorem a se záznamem můžete krátké odpovědi trénovat na <a href="/medialni-trenink">mediálním tréninku na kameru</a>.',
    'zmena-tematu': 'Vrátit se ke svému sdělení pod tlakem otázek si vyzkoušíte na <a href="/medialni-trenink">mediálním tréninku</a>.',
    'vynucena-odpoved': 'Odpovědi na vynucené otázky nacvičujeme i na <a href="/medialni-trenink">mediálním tréninku</a>, na kameru a se zpětnou vazbou.',
    'zahajeni-projevu': 'Zahájení projevu před kamerou můžete vypilovat s lektorem na <a href="/medialni-trenink">individuální mediální lekci</a>.',
    'argumentacni-fauly': 'Čeká vás debata? Reakce na argumentační fauly nacvičíte při <a href="/medialni-trenink">přípravě na debatu s lektorem</a>.',
    'darvo': 'Jak zůstat u faktů, když protějšek v debatě zaútočí, trénujeme na <a href="/medialni-trenink">mediálním tréninku</a>.',
}

PORADI = ['podsouvaci-otazky', 'retez-parafrazi', 'chyby-v-rozhovoru', 'kratke-odpovedi', 'zmena-tematu', 'vynucena-odpoved', 'zahajeni-projevu', 'argumentacni-fauly', 'darvo']
NAV = {n['slug']: n for n in NAVODY}

# ---------------------------------------------------------------- šablona
# Adresy na webu jsou bez .html (servíruje je tak Cloudflare), soubory v repozitáři .html mají.
def soubor(path):
    return os.path.join(ROOT, path, 'index.html') if path.endswith('/') or not path else os.path.join(ROOT, path + '.html')

def stranka(path, title, desc, h1, crumbs, body, ld, og_type='article', cta=True):
    url = W + path
    cr = ' / '.join(f'<a href="{u}">{t}</a>' if u else t for t, u in crumbs)
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": t, "item": (W + u.lstrip('/')) if u else url} for i, (t, u) in enumerate(crumbs, 1)]}
    graph = ld + [bc]
    cta_html = ('<section class="cta"><h2>Vyzkoušejte si to naostro</h2><p>V bezplatné aplikaci si techniky procvičíte jako ve vysílání: moderátor, stopky a okamžitá zpětná vazba. A když chcete trénink na kameru s lektorem, ozvěte se.</p>'
                f'<a class="btn" href="{APP}">Otevřít aplikaci zdarma</a><a class="btn o" href="/#kontakt">Kurz s lektorem</a></section>') if cta else ''
    doc = f'''<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{H.escape(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#111113">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/interdisplay-800.woff" as="font" type="font/woff" crossorigin>
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="cs_CZ">
<meta property="og:site_name" content="Umění komunikace">
<meta property="og:title" content="{H.escape(h1)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{W}og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/navody/navody.css">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="in"><a href="/"><img src="/logo/umeni-komunikace-logo-tmave.svg" alt="Umění komunikace" width="177" height="34"></a><nav aria-label="Navigace"><a href="/navody/">Návody</a><a href="/medialni-trenink">Mediální trénink</a><a href="{APP}">Aplikace</a><a href="/#kontakt">Kontakt</a></nav></div></header>
<main>
<div class="crumb">{cr}</div>
<article>
<h1>{h1}</h1>
{body}
</article>
{cta_html}
</main>
<footer>© Umění komunikace · kurzy efektivní komunikace a mediální trénink · Kongresové centrum Praha, vchod 5 · <a href="/">Hlavní stránka</a> · <a href="/lektor">Lektor</a> · <a href="/navody/">Návody</a> · <a href="/zasady-ochrany-udaju">Ochrana údajů</a></footer>
</body>
</html>
'''
    p = soubor(path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(doc)

AUTOR = {"@id": W + "#person"}
VYDAVATEL = {"@id": W + "#sluzba"}

for n in NAVODY:
    path = f'navody/{n["slug"]}'
    url = W + path
    rel = ''.join(f'<li><a href="/navody/{s}">{NAV[s]["h1"]}</a></li>' for s in n['souvisi'])
    cv = f'<p class="meta">Procvičit si to můžete v <a href="{APP}">aplikaci</a> ve cvičení {n["cviceni"]}.</p>' if n['cviceni'] else ''
    cv = f'<p>{TRENINK[n["slug"]]}</p>' + cv
    d = upraveno(path)
    body = (f'<p class="meta">Autor: <a href="/lektor">Martin Severa</a>, lektor mediální a krizové komunikace · aktualizováno {int(d[8:])}. {int(d[5:7])}. {d[:4]}</p>'
            + shrnuti(n['kratce']) + n['body'] + cv + f'<h2>Související návody</h2><ul>{rel}</ul>')
    ld = [{"@type": "Article", "@id": url + "#clanek", "headline": n['h1'], "description": n['desc'], "url": url,
           "inLanguage": "cs", "datePublished": n['publikovano'], "dateModified": d, "author": AUTOR, "publisher": VYDAVATEL,
           "image": W + "og-image.png", "isPartOf": {"@id": W + "#website"}, "mainEntityOfPage": url,
           "abstract": ' '.join(n['kratce'])}]
    stranka(path, n['title'], n['desc'], n['h1'], [('Umění komunikace', '/'), ('Návody', '/navody/'), (n['h1'], None)], body, ld)

items = ''.join(f'<a href="/navody/{s}"><b>{NAV[s]["h1"]}</b><span>{NAV[s]["desc"]}</span></a>' for s in PORADI)
stranka('navody/', 'Návody: mediální trénink a efektivní komunikace | Umění komunikace',
  'Praktické návody z kurzů efektivní komunikace a mediálního tréninku: podsouvací otázky, řetěz parafrází, chyby v rozhovoru, změna tématu, argumentační fauly, DARVO a další.',
  'Návody', [('Umění komunikace', '/'), ('Návody', None)],
  f'<p class="lead">Krátké praktické návody z našich kurzů efektivní komunikace a mediálního tréninku. Každý si můžete hned procvičit v bezplatné <a href="{APP}">aplikaci</a>.</p><div class="list">{items}</div>',
  [{"@type": "CollectionPage", "@id": W + "navody/#stranka", "name": "Návody", "url": W + "navody/", "inLanguage": "cs", "isPartOf": {"@id": W + "#website"},
    "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": W + f"navody/{s}", "name": NAV[s]['h1']} for i, s in enumerate(PORADI, 1)]}}],
  og_type='website', cta=False)

# ---------------------------------------------------------------- služby a lektor
def faq_html(faq):
    return '<h2>Časté dotazy</h2>' + ''.join(f'<details class="fq"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
def faq_ld(url, faq):
    return {"@type": "FAQPage", "@id": url + "#dotazy", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

MISTO = 'Většinou v Praze v našem studiu v Kongresovém centru Praha (vchod 5), které je vybavené kamerou, světly a mikrofony. Přijedeme ale kamkoliv za vámi, případně se potkáme online.'

FAQ_MT = [
 ('Co je mediální trénink?', 'Příprava na vystupování v médiích: rozhovory, debaty a panelové diskuse. Trénujete odpovědi na kameru, včetně nepříjemných a podsouvacích otázek, a ze záznamu dostanete konkrétní zpětnou vazbu k obsahu i formě projevu.'),
 ('Jaký je rozdíl mezi mediálním tréninkem, media trainingem a mediálním školením?', 'V zásadě žádný. Media training je anglický název pro mediální trénink, často se píše i media trénink. Mediálním školením nebo mediálním kurzem se obvykle myslí totéž, jen častěji pro skupinu. U nás si můžete vybrat individuální mediální lekce i workshop pro tým.'),
 ('Pro koho je mediální trénink?', 'Pro manažery, tiskové mluvčí firem a institucí, zastupitele a politiky, odborníky, kteří vystupují v médiích, a pro každého, koho čeká rozhovor, debata nebo panelová diskuse.'),
 ('Je trénink vhodný, i když nevystupuji v médiích?', 'Ano. Stejné komunikační techniky využijete v panelové diskusi, při prezentaci, na jednání i při veřejném vystupování. Pracujeme na situacích, které vás opravdu čekají.'),
 ('Kolik mediálních lekcí potřebuji?', 'Individuální kurz doporučujeme jako 3 lekce po 2 hodinách s týdenním odstupem. Před konkrétním vystoupením pomůže i jednorázová příprava.'),
 ('Pomůžete mi rychle před rozhovorem?', 'Ano. I s předstihem několika dní projdeme základní principy, natočíme cvičné odpovědi a dostanete jasný návod, čeho se držet a čemu se vyhnout.'),
 ('Kde trénink probíhá?', MISTO),
 ('Kolik mediální trénink stojí?', 'Cena závisí na rozsahu a počtu účastníků. Pošlete nezávaznou poptávku přes formulář a připravíme nabídku na míru.'),
]

# Reference jsou doslovné výňatky z referencí na hlavní stránce (index.html, #reference). Vynechaný text značí […].
def citace(t, jmeno, role):
    return f'<figure class="ct"><blockquote>{t}</blockquote><figcaption><b>{jmeno}</b>, {role}</figcaption></figure>'
def foto(soub, alt, w, h):
    return f'<img class="ft" src="/images/{soub}" alt="{alt}" width="{w}" height="{h}" loading="lazy">'

REF_MT = (
  citace('Děkuji za profesionální přípravu k mému vystoupení v TV debatě s Václavem Moravcem. Vaše kurzy byly pro mne velkým přínosem.', 'MUDr. Zdeněk Mrozek', 'viceprezident České lékařské komory')
  + citace('Kurz mediálního vystupování a komunikace s Martinem Severou byl pro mě především velmi praktický. Pracovali jsme s reálnými otázkami z politických debat a rozhovorů, včetně těch nepříjemných nebo záměrně podsouvajících. […] Oceňuji konkrétní techniky a formulace, díky kterým dokážu lépe vystavět odpověď, udržet vlastní téma a nenechat se otázkou zatlačit jinam.', 'Hana Novotná', 'zastupitelka Praha 8')
  + citace('Cením si okamžité reakce na mou akutní potřebu, kdy mě Martin po zjištění, že mě v řádu 2 dní čeká moje první panelová diskuze, provedl základními principy a dal mi užitečný návod, čeho se držet a čeho se vyvarovat. Přidaná hodnota je nesporně v možnosti se následně vidět na natočených sekvencích. V návazných lekcích jsme se věnovali vybraným komunikačním technikám - pro mě super, že probíhalo na mých reálných situacích.', 'Nicola Koldová', 'Škoda Auto')
  + citace('Profesionálně připravený kurz nabídl vyvážený poměr teorie a praktických cvičení s kamerou, doplněný okamžitou zpětnou vazbou.', 'Dušan Pavlů', 'ředitel marketingu OVB Allfinanz')
  + citace('Ještě jednou si Vám dovoluji poděkovat za Váš trénink v mých začátcích. Byť jsem po každé lekci byl zničen a připadal si jako prvňáček, stále z této přípravy těžím.', 'Jaromír Dědeček', 'radní Královéhradeckého kraje'))
REF_FS = (
  citace('Školení o efektivní a krizové komunikaci bylo pro nás velkým přínosem. Díky spoustě praktických příkladů a konkrétních situací, jsme si uvědomili, jaké máme komunikační návyky a jak by se daly zlepšit a využít v praxi.', 'Ilona Semrádová', 'starostka Pece pod Sněžkou')
  + citace('Na rozdíl od jiných kurzů, kde je většinou více teorie než praxe, zde jsem dostala okamžitou zpětnou vazbu a mohla jsem hned upravovat svůj projev.', 'Zuzana Vandam', 'radní města Uherské Hradiště')
  + citace('Kurz byl pro mě užitečný a nejvíce jsem na něm oceňovala možnost natočení vlastní komunikace na audio/video s následným zhodnocením a komentářem, tato interaktivita byla, myslím si, velmi přínosná.', 'MUDr. Lenka Überallová', 'doktorka nemocnice v Uherském Hradišti'))

url = W + 'medialni-trenink'
stranka('medialni-trenink', 'Mediální trénink a školení: rozhovory, debaty, panely | Umění komunikace',
  'Mediální trénink (media training) s bývalým TV moderátorem. Příprava na rozhovor, debatu, panelovou diskusi i veřejné vystupování. Praha, u vás i online.',
  'Mediální trénink', [('Umění komunikace', '/'), ('Mediální trénink', None)],
  shrnuti(['Příprava na rozhovor, televizní debatu, panelovou diskusi nebo krizovou situaci.', 'Komunikační techniky trénujete na vlastních situacích, se záznamem a konkrétní zpětnou vazbou.', 'Využijete je i mimo kameru: na veřejnosti, při prezentaci nebo na jednání.', 'Individuální mediální lekce, rychlá příprava před vystoupením, nebo mediální školení pro tým.', 'Vede ho bývalý moderátor televizního zpravodajství a lektor krizové komunikace.', 'Většinou v Praze ve vlastním studiu, nebo u vás a online.'])
  + '<p class="lead">Mediální trénink je příprava na chvíli, kdy vás poslouchají druzí a záleží na každé větě: v rozhovoru, v debatě, na pódiu i na jednání. Naučíte se mluvit krátce a důvěryhodně, udržet své hlavní sdělení a nenechat se zatlačit nepříjemnou nebo podsouvací otázkou.</p>'
  '<p>Možná hledáte media training, mediální kurz nebo školení komunikace s médii. Jde o totéž: nácvik vystupování v médiích i na veřejnosti na reálných otázkách, s lektorem, který roky seděl na druhé straně jako moderátor.</p>'
  + foto('foto-04.webp', 'Mediální trénink ve studiu: účastník odpovídá na kameru, lektor sleduje záznam', 1600, 1200) +
  '<h2>Na co vás připravíme</h2>'
  '<h3>Rozhovor s novinářem</h3><p>Připravíte si hlavní sdělení a naučíte se ho říct <a href="/navody/kratke-odpovedi">do 20 sekund</a>, aby přežilo střih. Odnaučíte se <a href="/navody/chyby-v-rozhovoru">chyby, které novinářům nabízejí titulek</a>: otazník na konci věty, souvětí s ALE nebo „no comment“.</p>'
  '<h3>Televizní a politická debata</h3><p>Nacvičíte si, jak <a href="/navody/zmena-tematu">převést řeč na vlastní téma</a>, jak poznat <a href="/navody/argumentacni-fauly">argumentační fauly</a> a manipulativní techniky včetně <a href="/navody/darvo">DARVO</a> a jak na ně v klidu reagovat.</p>'
  '<h3>Nepříjemné a podsouvací otázky</h3><p>Vyzkoušíte si odpovědi na <a href="/navody/podsouvaci-otazky">sugestivní a podsouvací otázky</a>, na <a href="/navody/vynucena-odpoved">otázky, které chtějí jen váš souhlas</a>, i to, jak zastavit <a href="/navody/retez-parafrazi">řetěz parafrází</a> („Chcete tím říct…“).</p>'
  '<h3>Krizová komunikace s médii</h3><p>Když se něco pokazí, rozhodují první věty. Trénujeme, jak problém uznat bez výmluv, opřít se o fakta a říct, co uděláte dál.</p>'
  '<h3>Vystupování před kamerou</h3><p>Řeč těla, výraz, tempo a intonace. Na záznamu uvidíte to, co vidí divák, a odpověď si hned natočíte znovu.</p>'
  '<h2>Nejen před kamerou</h2><p>Stejné komunikační techniky fungují všude, kde mluvíte před lidmi nebo pod tlakem. Kameru při tréninku používáme hlavně jako zrcadlo: na záznamu uvidíte, co zlepšit.</p>'
  '<h3>Panelová diskuse a konference</h3><p>Připravíte si hlavní myšlenky, naučíte se vstoupit do diskuse, udržet své téma a odpovědět i na otázku, kterou jste nečekali. Pomůžeme i ve chvíli, kdy vás první panelová diskuse čeká za pár dní.</p>'
  '<h3>Veřejné vystupování a prezentace</h3><p>Natrénujete <a href="/navody/zahajeni-projevu">zahájení projevu</a>, srozumitelnou stavbu myšlenek a mluvený projev bez slovního plevelu. Hodí se pro přednášku, prezentaci i proslov.</p>'
  '<h3>Jednání a obtížné rozhovory</h3><p>Nacvičíte si jednání s klienty, investory i podřízenými, reakce na nepříjemné otázky a to, jak předcházet nedorozumění.</p>'
  '<h3>Zastupitelstvo a setkání s občany</h3><p>Obhájíte svůj postoj, udržíte věcnou argumentaci a nenecháte se vyprovokovat.</p>'
  '<h2>Jak trénink probíhá</h2><ol><li><b>Vyjádříte se na kameru.</b> Odpovídáte na otázky jako ve vysílání, včetně těch nepříjemných.</li><li><b>Uvidíte sami sebe.</b> Záznam společně rozebereme: obsah, formu, tempo, řeč těla.</li><li><b>Společně zlepšujeme.</b> Najdeme formulace, které vám sedí, a odpověď natočíme znovu.</li></ol>'
  '<h2>Mediální lekce, rychlá příprava, nebo školení pro tým</h2><ul>'
  '<li><b>Individuální mediální lekce:</b> doporučujeme 3 lekce po 2 hodinách s týdenním odstupem. Pracujeme na vašich tématech a situacích.</li>'
  '<li><b>Rychlá příprava před vystoupením:</b> když vás rozhovor nebo debata čeká za pár dní.</li>'
  '<li><b>Mediální školení pro tým:</b> <a href="/firemni-skoleni-komunikace">workshop na 3 až 5 hodin</a> pro vedení, mluvčí nebo zastupitele. Na kameru se vyjádří každý účastník.</li></ul>'
  + foto('foto-09.webp', 'Nácvik rozhovoru před kamerou ve studiu s lektorem mediálního tréninku', 1600, 1200) +
  '<h2>Pro koho je mediální trénink</h2><ul>'
  '<li><b>Manažeři a podnikatelé,</b> kteří mluví za firmu.</li>'
  '<li><b>Tiskoví mluvčí a PR</b> firem a institucí.</li>'
  '<li><b>Starostové, zastupitelé a politici</b> před rozhovorem nebo debatou.</li>'
  '<li><b>Lékaři a další odborníci,</b> které média oslovují ke komentáři.</li></ul>'
  '<h2>Co říkají klienti</h2>' + REF_MT + '<p><a href="/#reference">Všechny reference</a></p>'
  '<h2>Kdo trénink vede</h2><p><a href="/lektor">Martin Severa</a>, bývalý moderátor televizních zpravodajských relací, vedoucí oddělení mediálních studií na Mezinárodní konzervatoři Praha a externí lektor efektivní a krizové komunikace na Newton University.</p>'
  + faq_html(FAQ_MT),
  [{"@type": "Service", "@id": url + "#sluzba", "name": "Mediální trénink", "alternateName": ["Media training", "Mediální školení", "Mediální kurz"], "serviceType": "Mediální trénink", "url": url,
    "description": "Příprava na vystupování v médiích: rozhovory, debaty, panelové diskuse a krizové situace. Trénink odpovědí na kameru se zpětnou vazbou.",
    "provider": VYDAVATEL, "areaServed": [{"@type": "City", "name": "Praha"}, {"@type": "Country", "name": "Česko"}], "availableLanguage": "cs",
    "audience": {"@type": "Audience", "audienceType": "manažeři, mluvčí, zastupitelé, odborníci vystupující v médiích"}},
   faq_ld(url, FAQ_MT)], og_type='website')

FAQ_FS = [
 ('Jak dlouho firemní workshop trvá?', 'Hromadný workshop trvá 3 až 5 hodin podle počtu účastníků.'),
 ('Přizpůsobíte obsah naší firmě?', 'Ano. Obsah kurzu přizpůsobujeme konkrétním potřebám skupiny, například prezentacím, jednání s klienty nebo vystupování v médiích.'),
 ('Kde workshop probíhá?', MISTO),
 ('Kolik firemní školení stojí?', 'Cena závisí na délce a počtu účastníků. Pošlete nezávaznou poptávku přes formulář a připravíme nabídku na míru.'),
]
url = W + 'firemni-skoleni-komunikace'
stranka('firemni-skoleni-komunikace', 'Firemní školení komunikace a prezentačních dovedností | Umění komunikace',
  'Interaktivní workshop efektivní komunikace pro firmy a týmy: prezentace, jednání, argumentace a vystupování v médiích. Každý účastník na kameru se zpětnou vazbou. 3 až 5 hodin.',
  'Firemní školení komunikace', [('Umění komunikace', '/'), ('Firemní školení komunikace', None)],
  shrnuti(['Interaktivní workshop pro firmy a týmy, 3 až 5 hodin podle počtu účastníků.', 'Každý účastník se vyjádří na kameru a dostane jasnou zpětnou vazbu.', 'Obsah přizpůsobíme potřebám vaší skupiny.', 'U nás ve studiu v Praze, u vás ve firmě, nebo online.'])
  + '<p class="lead">Hromadné kurzy probíhají formou přednášky, ve které nechybí interaktivita. Každý účastník má možnost vyjádřit se na kameru, aby dostal jasnou zpětnou vazbu. Na základě nahrávky pak společně zlepšujeme obsah i formu projevu.</p>'
  '<h2>Pro koho</h2><ul><li><b>Manažeři:</b> prezentace, jednání s klienty, investory i podřízenými.</li><li><b>Obchodní týmy:</b> pracovní schůzky, dialogy, prezentace.</li><li><b>Mluvčí a vedení:</b> rozhovory s médii, krizové situace.</li><li><b>Kdokoliv ve firmě,</b> kdo chce mluvit srozumitelně a bez slovního plevelu.</li></ul>'
  '<h2>Co se účastníci naučí</h2><ul><li>Vyjadřovat se důvěryhodně a ve <a href="/navody/kratke-odpovedi">krátkých větách</a></li><li>Prosadit své téma v diskusi a <a href="/navody/zmena-tematu">vrátit se ke svému sdělení</a></li><li>Zbavit se slovní vaty a <a href="/navody/chyby-v-rozhovoru">typických chyb v odpovědi</a></li><li>Čelit nepříjemným a <a href="/navody/podsouvaci-otazky">podsouvacím otázkám</a></li><li>Rozpoznat <a href="/navody/argumentacni-fauly">argumentační fauly</a> a manipulativní techniky</li><li><a href="/navody/zahajeni-projevu">Zahájit prezentaci</a> tak, aby lidé poslouchali</li></ul>'
  '<h2>Průběh workshopu</h2><ol><li>Zlepšení kvality projevu.</li><li>Interaktivní trénink s cílem aplikovat komunikační techniky do praxe.</li><li>Přizpůsobení obsahu kurzu podle konkrétních potřeb skupiny.</li></ol>'
  '<p>Po workshopu mohou účastníci trénovat dál v <a href="' + APP + '">bezplatné aplikaci</a>. Pro jednotlivce nabízíme také <a href="/medialni-trenink">individuální mediální trénink</a>.</p>'
  '<h2>Co říkají účastníci</h2>' + REF_FS + '<p><a href="/#reference">Všechny reference</a></p>'
  + faq_html(FAQ_FS),
  [{"@type": "Service", "@id": url + "#sluzba", "name": "Firemní školení komunikace", "serviceType": "Firemní školení efektivní komunikace", "url": url,
    "description": "Interaktivní workshop efektivní komunikace pro firmy a týmy, 3 až 5 hodin, natáčení každého účastníka na kameru se zpětnou vazbou.",
    "provider": VYDAVATEL, "areaServed": [{"@type": "City", "name": "Praha"}, {"@type": "Country", "name": "Česko"}], "availableLanguage": "cs",
    "audience": {"@type": "BusinessAudience", "audienceType": "firmy a týmy"}},
   faq_ld(url, FAQ_FS)], og_type='website')

url = W + 'lektor'
stranka('lektor', 'Martin Severa: lektor mediální a krizové komunikace | Umění komunikace',
  'Martin Severa, bývalý moderátor televizního zpravodajství, vedoucí oddělení mediálních studií na Mezinárodní konzervatoři Praha a lektor krizové komunikace na Newton University.',
  'Martin Severa', [('Umění komunikace', '/'), ('Lektor', None)],
  '<p class="lead">Lektor efektivní, mediální a krizové komunikace. Dříve moderátor televizních zpravodajských relací, dnes pedagog a autor tří knih.</p>'
  '<img class="por" src="/images/martin-severa.webp" alt="Martin Severa" width="472" height="591">'
  '<h2>Profil</h2><ul><li>Absolvent Filozofické fakulty a Fakulty tělesné výchovy a sportu Univerzity Karlovy.</li><li>Dlouhodobě působí jako pedagog.</li><li>Dříve moderátor televizních zpravodajských relací.</li><li>Vedoucí oddělení mediálních studií na Mezinárodní konzervatoři Praha.</li><li>Externí lektor efektivní a krizové komunikace na Newton University v Praze.</li><li>Své působení v médiích zúročil ve třech knihách.</li></ul>'
  '<h2>Na co se zaměřuje</h2><p>Lekce jsou určené především pro manažery, podnikatele a účastníky mediálních diskusí. Zaměřují se na důvěryhodné vyjadřování, práci s nepříjemnými a podsouvacími otázkami, rozpoznávání manipulativních technik a argumentačních faulů a na projev před kamerou.</p>'
  '<ul><li><a href="/medialni-trenink">Mediální trénink</a></li><li><a href="/firemni-skoleni-komunikace">Firemní školení komunikace</a></li><li><a href="/navody/">Návody</a></li><li><a href="/#reference">Reference od klientů</a></li><li><a href="https://www.linkedin.com/in/martin-severa-043647387/">LinkedIn</a></li></ul>',
  [{"@type": "ProfilePage", "@id": url + "#stranka", "url": url, "inLanguage": "cs", "dateModified": DATUM, "mainEntity": AUTOR, "isPartOf": {"@id": W + "#website"}}],
  og_type='profile')

print('Hotovo:', len(NAVODY), 'návodů + rozcestník, 2 služby, lektor')

# ---------------------------------------------------------------- sitemap.xml a llms-full.txt
import re
STRANKY = ['', 'medialni-trenink', 'firemni-skoleni-komunikace', 'lektor', 'navody/'] + [f'navody/{s}' for s in PORADI] + ['zasady-ochrany-udaju']
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{W}{u}</loc><lastmod>{upraveno(u)}</lastmod></url>\n' for u in STRANKY) + '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)

def text(path):
    s = open(soubor(path), encoding='utf-8').read()
    s = s[s.find('<article>'):s.find('</article>')]
    s = re.sub(r'<h1>(.*?)</h1>', r'\n# \1\n', s)
    s = re.sub(r'<h2>(.*?)</h2>', r'\n## \1\n', s)
    s = re.sub(r'<h3>(.*?)</h3>', r'\n### \1\n', s)
    s = re.sub(r'<li[^>]*>', '\n- ', s)
    s = re.sub(r'<(p|div|tr|summary)[^>]*>', '\n', s)
    s = re.sub(r'</t[dh]>', ' | ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = H.unescape(s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n\n', s)
    return s.strip()

full = ('# Umění komunikace: úplný text návodů a služeb\n\n> Kurzy efektivní komunikace, mediální trénink a krizová komunikace v češtině. '
        'Lektor Martin Severa. Studio: Kongresové centrum Praha, vchod 5, 5. května 1640/65, Praha 4. Web https://www.umenikomunikace.com/, '
        'bezplatná aplikace https://app.umenikomunikace.com/. Stručný přehled je v https://www.umenikomunikace.com/llms.txt.\n')
for u in ['medialni-trenink', 'firemni-skoleni-komunikace', 'lektor'] + [f'navody/{s}' for s in PORADI]:
    full += f'\n\n---\nZdroj: {W}{u}\n' + text(u)
open(os.path.join(ROOT, 'llms-full.txt'), 'w', encoding='utf-8').write(full + '\n')
print('sitemap.xml a llms-full.txt hotové')
