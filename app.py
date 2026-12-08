from pathlib import Path
import base64
import mimetypes
import html
import streamlit as st

# ============================================================
# PERSONALIZATION — edit these three values before publishing.
# ============================================================
SISTER_NAME = "E’zozakhon"  # Replace with her name
BROTHER_NAME = "Oqilbek"
BIRTHDAY_AGE = 20

BIRTHDAY_LETTER = """Aziz singlim,

20 yoshing muborak bo‘lsin! Hayotingdagi ushbu yangi va go‘zal bosqichni nishonlash men uchun juda quvonchli. Bugun yoningda bo‘lib, seni shaxsan tabriklashni istardim. Ammo uzoqda bo‘lsam ham, istagan vaqtingda ochib, seni qanchalik o‘ylashimni va yaxshi ko‘rishimni his qilishing uchun mana shu kichik sovg‘ani tayyorladim.

Sening kundan kunga ulg‘ayib, o‘z yo‘lini topib borayotganingdan faxrlanaman. Sening qiziquvchanliging, mehribonliging va maqsadlaring sari intilishing meni quvontiradi. Stomatologiya sohasi sabr-toqat, tinimsiz izlanish va katta mas’uliyat talab qiladi. Odamlarning salomatligini asrash va ularga o‘z tabassumidan yanada ko‘proq zavq olishga yordam beradigan kasbni tanlaganingni qadrlayman. Ishonamanki, mehnating va intilishing seni chiroyli natijalarga yetaklaydi.

Menga sening kitoblar, tabiat, mushuklar va mitti patli do‘sting uchun ham qalbingda alohida joy borligi juda yoqadi. O‘qish va kelajak uchun intilishlar orasida o‘zingni baxtli qiladigan narsalarni ham unutma. Sokin tonglar, maroqli kitoblar, musaffo havo va oddiy kunlarni ham go‘zal qiladigan kichik quvonchlar uchun doimo vaqt topishingni tilayman.

Yangi yoshing senga ko‘plab imkoniyatlar, unutilmas xotiralar va quvonchli kunlarni olib kelsin. Har qanday vaziyatda o‘zingga ishon, o‘zingga mehr bilan munosabatda bo‘l va seni qo‘llab-quvvatlaydigan insonlarni qadrlagin. Yigirma yoshda hayotning barcha savollariga javob topgan bo‘lish shart emas. O‘rganishda, izlanishda va o‘sishda davom et. Eng muhimi, o‘z yo‘lingni topish jarayonidan ham zavq olishni unutma.

Shuni doimo yodingda tut: sen yolg‘iz emassan. Oilamiz doimo sen bilan faxrlanadi va barcha ezgu niyatlaring amalga oshishini istaydi. Men ham yoningda bo‘lmasam-da, seni qo‘llab-quvvatlayman, yutuqlaringdan quvonaman va baxtli bo‘lishingni chin qalbimdan tilayman.

Tug‘ilgan kuning muborak bo‘lsin, aziz singlim! Yigirmanchi yoshing hayotingdagi eng go‘zal sahifalardan biriga aylansin. Qalbing doimo mehrga, kunlaring quvonchga, kelajaging esa yorqin imkoniyatlarga to‘la bo‘lsin.


Cheksiz mehr va muhabbat bilan,
Akang"""

DISTANCE_LETTER = """O‘zimning o‘qishim va mas’uliyatlarim bilan uzoqda bo‘lsam-da, sen doimo xayolimdasan. Bugun tug‘ilgan kuningni yoningda o‘tirib nishonlay olmasam ham, internetdagi ushbu kichik sahifa orqali senga uyimizning iliqligi va mehrini his qildirishni istadim.

Kelajaging uchun qilayotgan harakatlaringdan faxrlanaman. Umid qilamanki, shu vaqtgacha qancha bilim va tajriba orttirganingни o‘zing ham qadrlaysan. Qiyin kunlarda shoshilma, hammasini birma-bir hal qilishga harakat qil. Quvonchli kunlarda esa baxtli lahzalardan chin dildan zavqlan. Sen katta maqsadlar sari intilishga ham, dam olishga ham, yangi tajribalar orttirishga ham, o‘zingga tanish va yoqimli narsalardan taskin topishga ham loyiqsan. Katta yutuqlar bilan birga, kichik quvonchlarni ham qadrlashni unutma.

Oramizdagi masofa hech narsani o‘zgartirmaydi: men sening akangman va har doim muvaffaqiyatlaringni qo‘llab-quvvatlayman. Qayerda bo‘lishimizdan qat’i nazar, doimo menga suyanishing mumkin. Umid qilamanki, ushbu kichik syurpriz bugun senga bir narsani yana bir bor eslatadi: **men doimo sen tomondaman, seni qo‘llab-quvvatlayman va baxtli bo‘lishingni chin qalbimdan istayman.**."""

FINAL_NOTE = """O‘zligingni saqlab qolganing, mehribonliging, izlanuvchanliging va oilamizga olib kiradigan kichik quvonchlaring uchun senga rahmat. Yigirmanchi yoshing senga mustahkam sog‘liq, mazmunli yutuqlar, yangi kitoblar, musaffo havo, sevimli jonivorlaring bilan quvonchli lahzalar va o‘zing bilan faxrlanishing uchun ko‘plab sabablar olib kelishini tilayman.

O‘z sur’atingda rivojlanishda davom et. Qalbingga quvonch va hayotingga mazmun bag‘ishlaydigan narsalar uchun doimo vaqt top. Hayot tashvishlari ko‘paygan paytlarda esa bir narsani unutma: hamma narsani mukammal bajarish shart emas. Muhimi, qo‘lingdan kelganicha harakat qilish, o‘rganish va oldinga intilishdir.

20 yoshing muborak bo‘lsin, aziz singlim! Men qayerda bo‘lishimdan qat’i nazar, doimo sening yutuqlaringga quvonaman va seni chin qalbimdan qo‘llab-quvvatlayman.

Cheksiz mehr bilan,
Oqilbek ♡"""

WISHES = [
    ("Salomatlik", "Tanang sog‘lom va baquvvat, fikrlaring tiniq, kunlaring esa tashvishlardan ko‘ra ko‘proq xotirjamlikka boy bo‘lsin."),
    ("Ta’lim", "Mehnating chuqur bilim va tushunchaga aylansin. Har bir qiyin mavzu muntazam mashq va izlanishlar orqali senga tobora osonlashib borsin."),
    ("O‘zinga ishonch ", "Hatto kichikdek tuyulgan kunlarda ham o‘z yutuqlaringni ko‘ra bil. Har bir qadam, qanchalik kichik bo‘lmasin, seni oldinga yetaklaydi."),
    ("Xotirjamlik", "To‘xtab, chuqur nafas olish, fikrlaringni jamlash va o‘zingni qayta anglashga yordam beradigan sokin lahzalar hayotingda doimo topilsin."),
    ("Kitoblar", "So‘nggi sahifasini yopganingdan keyin ham qalbingda va xotirangda uzoq vaqt yashaydigan go‘zal hikoyalarni kashf et."),
    ("Tabiat", "Musaffo havo va yam-yashil tabiat qalbingga yengillik, fikrlaringga esa xotirjamlik bag‘ishlaydigan go‘shalar hayotingda doimo bo‘lsin."),
    ("Do‘stlik", "Yutuqlaringdan chin dildan quvonadigan, seni shoshirmasdan tinglaydigan va oddiy kunlaringni ham quvonchga aylantiradigan do‘stlaring ko‘p bo‘lsin."),
    ("Sevimli jonivorlaring", "Mushuging va patli do‘sting kunlaringga kutilmagan, mittigina, ammo unutilmas quvonchlar olib kiraversin."),
    ("Jasorat", "O‘zingni hali to‘liq tayyor his qilmagan paytlaringda ham yangi narsalarni sinab ko‘rishga jur’at top. Ba’zan eng go‘zal imkoniyatlar aynan ilk qadamdan boshlanadi."),
    ("Yangi imkoniyatlar", "Kutilmagan, ammo aynan kerakli vaqtda hayotingga kirib keladigan imkoniyatlar seni topsin. Ularni kashf etish va ulardan foydalanish uchun o‘zingda jasorat hamda ishonch topa olgin."),
    ("Sabr-toqat", "Biror ishda mahoratga erishish vaqt talab qilishini unutma. Sekin bo‘lsa ham, oldinga intilish — baribir o‘sish demakdir."),
    ("Stomatologiya", "Ta’liming seni bilimli, mahoratli va mehribon mutaxassis qilib tarbiyalasin. Sen nafaqat insonlarning salomatligiga yordam beradigan, balki ularga ishonch va xotirjamlik bag‘ishlaydigan stomatolog bo‘lib yetishgin."),
    ("Oila", "Kunlarimiz va hayot yo‘llarimiz turli joylarda kechsa ham, oilamizning mehrini va yaqinligini doimo his qilib yurgin."),
    ("Sarguzashtlar", "Yangi joylarni ko‘rish, kutilmagan narsalarni o‘rganish va yillar o‘tsa ham zavq bilan hikoya qiladigan xotiralar to‘plash nasib etsin."),
    ("Faqat o‘zinga ishon", "Savol berishdan, xato qilishdan, saboq olishdan va yana urinib ko‘rishdan qo‘rqma. O‘rganish jarayonining har bir bosqichi seni yanada kuchli qiladi."),
    ("Kulgu va quvonch", "Yangi yoshing samimiy kulgular, jonivorlaringning kulgili qiliqlari va keyinchalik ham yuzingga tabassum olib keladigan unutilmas xotiralarga boy bo‘lsin."),
    ("O‘zing uchun vaqt", "Sevimli mashg‘ulotlaring, dam olish va seni o‘zingga yaqinlashtiradigan narsalar uchun doimo vaqt ajrat. Hayot faqat vazifalar va maqsadlardan iborat emas — unda zavqlanish uchun ham joy bo‘lsin."),
    ("Mehribonlik", "Atrofingdagi insonlarga ko‘rsatadigan sabr-toqating va mehringni o‘zingga ham ko‘rsat. O‘zingga nisbatan ham mehribon, tushunuvchan va kechirimli bo‘l."),
    ("Yutuqlar", "Yil yakunida ortga nazar tashlab, qancha bilim olganingni, qanday qiyinchiliklarni yengganingni va qanchalik o‘sganingni faxr bilan ko‘ra olgin."),
    ("Go‘zal syurprizlar", "Yigirmanchi yoshing mehr-muhabbat, quvonchli xabarlar, yoqimli kutilmagan sovg‘alar va oldindan rejalashtira olmagan, ammo qalbingda abadiy qoladigan go‘zal lahzalarni olib kelsin."),
]

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

st.set_page_config(page_title="A Birthday Story for My Sister", page_icon="🌿", layout="wide", initial_sidebar_state="collapsed")

st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap');
:root{--sage:#65795b;--olive:#7c855b;--cream:#fffaf0;--paper:#fffdf7;--blush:#e8b8be;--rose:#b96e78;--sky:#cddfe6;--ink:#4f4a3f;--muted:#827a6a;--line:#e7dbc7;--brown:#8a684f;--gold:#c6a166;}
.stApp{background:radial-gradient(ellipse at 7% 5%,rgba(208,224,199,.62),transparent 30%),radial-gradient(ellipse at 93% 12%,rgba(245,211,216,.54),transparent 34%),radial-gradient(ellipse at 45% 100%,rgba(232,215,179,.28),transparent 35%),linear-gradient(135deg,#f7f2e7 0%,#fffaf2 52%,#f5eee2 100%);color:var(--ink);font-family:'DM Sans',sans-serif;}
.stApp:before{content:'';position:fixed;inset:0;pointer-events:none;z-index:0;opacity:.15;background-image:repeating-linear-gradient(0deg,rgba(130,103,72,.035) 0,rgba(130,103,72,.035) 1px,transparent 1px,transparent 5px);}
.block-container{max-width:1140px;padding-top:1rem;padding-bottom:2.6rem;position:relative;z-index:1;}
#MainMenu,footer,header{visibility:hidden;}
h1,h2,h3{font-family:'Playfair Display',Georgia,serif!important;color:var(--sage)!important;letter-spacing:-.025em;}
h1{font-size:clamp(2.05rem,4.9vw,3.8rem)!important;line-height:1.08!important;} h2{font-size:clamp(1.45rem,2.8vw,2.2rem)!important;line-height:1.16!important;} h3{font-size:1.23rem!important;}
p,li{line-height:1.75;color:var(--ink);}
.eyebrow{font-size:.7rem;text-transform:uppercase;letter-spacing:.19em;color:var(--rose);font-weight:600;margin-bottom:.55rem;}
.brand{display:flex;justify-content:space-between;align-items:center;gap:10px;margin:.1rem 0 1.15rem;padding:.45rem .25rem .8rem;color:var(--sage);font-size:.82rem;letter-spacing:.04em;border-bottom:1px solid rgba(153,137,103,.24);}
.brand-mark{font-family:'Playfair Display',serif;font-size:1.07rem;}
.progress-wrap{display:flex;justify-content:center;align-items:center;gap:8px;margin:.15rem 0 .75rem;flex-wrap:wrap;}
.progress-dot{width:9px;height:9px;border-radius:50%;background:#ded7c8;display:inline-block;transition:transform .3s ease,background .3s ease;}
.progress-dot.done{background:#8a9b7b;}.progress-dot.current{background:#be7c83;box-shadow:0 0 0 4px rgba(190,124,131,.15);transform:scale(1.12);}
.chapter-caption{text-align:center;color:var(--muted);font-size:.73rem;letter-spacing:.105em;text-transform:uppercase;margin-bottom:1.25rem;}
.chapter-caption:before,.chapter-caption:after{content:'❧';color:#b8a17c;padding:0 .55rem;}
.hero{background:linear-gradient(140deg,rgba(255,253,247,.97),rgba(246,239,222,.94));border:1px solid rgba(160,151,120,.33);border-radius:28px;padding:clamp(1.35rem,4vw,3rem);box-shadow:0 20px 50px rgba(94,83,59,.10);position:relative;overflow:hidden;isolation:isolate;}
.hero:before{content:'❀';position:absolute;left:2%;bottom:3%;font-size:clamp(2rem,5vw,4rem);color:#dba6a7;opacity:.42;z-index:-1;animation:petal-sway 7s ease-in-out infinite;}
.hero:after{content:'✿';position:absolute;right:4%;top:5%;color:#caa36f;font-size:2rem;opacity:.55;animation:twinkle 3.4s ease-in-out infinite;}
.hero-sub{font-family:'Playfair Display',Georgia,serif;font-style:italic;color:#7f8370;font-size:clamp(1.08rem,2.2vw,1.3rem);}
.panel{background:linear-gradient(145deg,rgba(255,253,247,.94),rgba(250,246,235,.9));border:1px solid var(--line);border-radius:21px;padding:1.2rem 1.35rem;box-shadow:0 9px 26px rgba(94,83,59,.055);height:100%;position:relative;overflow:hidden;}
.panel:after{content:'❦';position:absolute;bottom:4px;right:12px;color:#c8ac9a;opacity:.38;font-size:1rem;}
.paper{background:linear-gradient(140deg,#fffdf7 0%,#fffaf0 62%,#f8eedb 100%);border:1px solid #e2d1b3;border-radius:13px;padding:clamp(1.2rem,4vw,2.35rem);box-shadow:0 12px 29px rgba(91,71,44,.09),inset 0 0 0 4px rgba(255,255,255,.35);position:relative;overflow:hidden;}
.paper:before{content:'❦';display:block;text-align:center;color:#bd8c84;font-size:1.45rem;margin-bottom:.65rem;}
.paper:after{content:'✿';position:absolute;bottom:8px;right:12px;color:#d8b3aa;opacity:.5;font-size:1.35rem;pointer-events:none;}
.scene-frame{border-radius:22px;overflow:hidden;border:1px solid rgba(160,151,120,.31);box-shadow:0 13px 30px rgba(94,83,59,.11);background:linear-gradient(145deg,#f5efdf,#fcf6e9);padding:5px;position:relative;margin:.35rem 0 1rem;}
.scene-frame img{width:100%;height:auto;display:block;border-radius:17px;}
.scene-caption{font-size:.75rem;color:var(--muted);text-align:center;padding:.35rem .4rem .15rem;letter-spacing:.025em;}
.character-stage{position:relative;display:flex;justify-content:center;align-items:center;min-height:100px;margin:.2rem auto .65rem;overflow:visible;background:radial-gradient(ellipse at 50% 80%,rgba(224,203,165,.20),transparent 65%);}
.character-stage img{display:block;width:100%;max-width:430px;height:auto;object-fit:contain;filter:drop-shadow(0 12px 16px rgba(92,72,46,.12));transform-origin:50% 80%;animation:character-breathe 5.5s ease-in-out infinite;}
.character-stage.parrot-pose img{max-width:310px;animation:parrot-float 5s ease-in-out infinite;}
.character-stage.cat-pose img{max-width:360px;animation:cat-settle 6.5s ease-in-out infinite;}
.character-stage.pair-pose img{max-width:460px;animation:character-breathe 6s ease-in-out infinite;}
.botanical-row{color:#9baf8d;text-align:center;letter-spacing:.32em;font-size:1.08rem;margin:.5rem 0;}
.feature{background:linear-gradient(150deg,#fffdf8,#f7f1e5);border:1px solid #e4d8c5;border-radius:20px;padding:1rem;height:100%;box-shadow:0 7px 18px rgba(99,83,56,.05);position:relative;overflow:hidden;}
.feature:after{content:'❧';position:absolute;right:7px;bottom:3px;font-size:1.2rem;color:#b6c5a9;opacity:.6;}
.feature-emoji{font-size:1.75rem;line-height:1.2;}
.world-message{background:linear-gradient(145deg,#fffdf7,#f4eddb);border:1px solid #e4d4b9;border-radius:20px;padding:1.3rem 1.4rem;box-shadow:0 10px 25px rgba(91,71,44,.07);position:relative;animation:appear .45s ease-out both;}
.speech-bubble{background:#fffaf0;border:1px solid #e0cbb4;border-radius:18px 18px 18px 5px;padding:.9rem 1.05rem;color:#615848;box-shadow:0 6px 14px rgba(91,71,44,.05);position:relative;}
.wish-card{border:1px solid #dfcfb5;border-radius:16px 16px 15px 15px;padding:.75rem .7rem;background:linear-gradient(150deg,#fffdf7,#f5ebdc);text-align:center;min-height:93px;box-shadow:0 5px 12px rgba(94,83,59,.045);position:relative;overflow:hidden;transition:transform .2s ease,box-shadow .2s ease;}
.wish-card:before{content:'';position:absolute;inset:0 0 auto;height:6px;background:linear-gradient(90deg,#b7c7a9,#dfb0b5,#d8be8c);opacity:.85;}
.wish-card.open{background:linear-gradient(150deg,#f6f4e8,#e4eddc);border-color:#b8c4a9;box-shadow:inset 0 0 0 2px rgba(154,174,136,.14);}
.wish-card.tone-sage{background:linear-gradient(150deg,#fffdf7,#e8eedf);}
.wish-card.tone-blush{background:linear-gradient(150deg,#fffaf7,#f7e4e4);}
.wish-card.tone-cream{background:linear-gradient(150deg,#fffdf7,#f5ebd9);}
.wish-card.tone-sky{background:linear-gradient(150deg,#fffdf7,#e5eef0);}
.hero-botanical{position:absolute;z-index:0;bottom:-28px;width:clamp(95px,16vw,175px);opacity:.32;pointer-events:none;filter:saturate(.85);animation:petal-sway 8s ease-in-out infinite;}
.hero-botanical.left{left:-22px;}
.hero-botanical.right{right:-22px;transform:scaleX(-1);animation-delay:1.8s;}
.hero > :not(.petal-field):not(.hero-botanical){position:relative;z-index:1;}
.wish-seal{font-size:1.22rem;color:var(--rose);margin:.08rem 0 .16rem;}
.wish-num{font-family:'Playfair Display',Georgia,serif;color:var(--rose);font-size:1.08rem;}
.wish-title{font-size:.82rem;color:#65795b;font-weight:600;margin-top:.13rem;}
.wish-status{font-size:.68rem;color:#827a6a;}
.note{background:linear-gradient(140deg,#f9f1dc,#fff8ea);border:1px solid #e9d8b7;border-left:4px solid #c2a16f;border-radius:0 16px 16px 0;padding:1.2rem 1.3rem;box-shadow:0 6px 18px rgba(91,71,44,.04);}
.petals{color:#ba8b84;letter-spacing:.4em;animation:petal-sway 4.5s ease-in-out infinite;}
.petal-field{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:0;}
.petal-field span{position:absolute;color:#d99ca8;font-size:1rem;opacity:0;animation:petal-drift 9s linear infinite;}
.petal-field span:nth-child(1){left:11%;top:70%;animation-delay:0s}.petal-field span:nth-child(2){left:25%;top:85%;animation-delay:2.5s;font-size:.8rem}.petal-field span:nth-child(3){left:77%;top:73%;animation-delay:1.4s}.petal-field span:nth-child(4){left:88%;top:86%;animation-delay:4.1s;font-size:1.2rem}.petal-field span:nth-child(5){left:63%;top:80%;animation-delay:5.2s;font-size:.75rem}
.stButton>button{border-radius:999px;border:1px solid #9aa88d;background:linear-gradient(135deg,#6f8564,#556f51);color:#fffdf5;font-weight:600;padding:.55rem 1rem;min-height:2.75rem;transition:transform .2s ease,box-shadow .2s ease,background .2s ease;box-shadow:0 3px 9px rgba(86,111,81,.06);}
.stButton>button:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(86,111,81,.18);border-color:#768c6b;color:#fffdf5;}
.stButton>button:focus{outline:3px solid #d5aeb4;outline-offset:2px;}
.stProgress>div>div>div>div{background:linear-gradient(90deg,#879b75,#bd8d86);}
div[data-testid="stExpander"]{background:rgba(255,253,247,.78);border:1px solid var(--line);border-radius:16px;}
.stCaption,small{color:var(--muted)!important;}
hr{border-color:#e9decc;}
@keyframes twinkle{0%,100%{opacity:.35;transform:scale(.85)}50%{opacity:.95;transform:scale(1.12)}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes appear{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:translateY(0)}}
@keyframes character-breathe{0%,100%{transform:translateY(0) rotate(0deg)}50%{transform:translateY(-5px) rotate(.35deg)}}
@keyframes parrot-float{0%,100%{transform:translateY(0) rotate(0deg)}35%{transform:translateY(-6px) rotate(-.8deg)}70%{transform:translateY(-2px) rotate(.5deg)}}
@keyframes cat-settle{0%,100%{transform:translateY(0) rotate(0deg)}50%{transform:translateY(-3px) rotate(-.25deg)}}
@keyframes petal-sway{0%,100%{transform:translateY(0) rotate(-1deg)}50%{transform:translateY(-4px) rotate(2deg)}}
@keyframes petal-drift{0%{opacity:0;transform:translateY(18px) rotate(0deg)}18%{opacity:.6}82%{opacity:.45}100%{opacity:0;transform:translateY(-115px) rotate(65deg)}}
.story-enter{animation:appear .48s ease-out both;}
/* Let envelope cards naturally wrap into two columns on narrow phone screens. */
div[data-testid="stHorizontalBlock"]{gap:.85rem;}
@media(max-width:640px){div[data-testid="stHorizontalBlock"]{flex-wrap:wrap!important;}div[data-testid="stHorizontalBlock"]>div[data-testid="stColumn"]{flex:1 1 calc(50% - .5rem)!important;min-width:calc(50% - .5rem)!important;}.block-container{padding-left:.85rem;padding-right:.85rem}.hero{border-radius:22px;padding:1.25rem}.panel{padding:1rem}.brand{font-size:.7rem;align-items:flex-start}.brand-mark{font-size:.91rem}.chapter-caption{font-size:.66rem}.chapter-caption:before,.chapter-caption:after{padding:0 .15rem}.scene-frame{border-radius:17px;padding:4px}.scene-frame img{border-radius:13px}.wish-card{min-height:84px;padding:.65rem .35rem}.stButton>button{font-size:.88rem;white-space:normal;line-height:1.25;padding:.55rem .7rem}.character-stage{min-height:80px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
""", unsafe_allow_html=True)

if "chapter" not in st.session_state: st.session_state.chapter = 0
if "opened_wishes" not in st.session_state: st.session_state.opened_wishes = set()
if "selected_wish" not in st.session_state: st.session_state.selected_wish = None
if "world_open" not in st.session_state: st.session_state.world_open = None
if "future_wish_open" not in st.session_state: st.session_state.future_wish_open = False
if "distance_open" not in st.session_state: st.session_state.distance_open = False
if "final_note_open" not in st.session_state: st.session_state.final_note_open = False
if "celebrated" not in st.session_state: st.session_state.celebrated = False

CHAPTERS = ["The Little Surprise", "Twenty Years of You", "Your Little World", "Your Dentistry Journey", "Twenty Wishes", "Across the Distance", "The Final Surprise"]


def safe(value):
    return html.escape(str(value))


def asset_path(name):
    return ASSETS / name


def image_data_uri(path: Path) -> str:
    """Embed a local raster asset for reliable rendering in the app's HTML frames.

    Editable SVG source files are kept in assets; if a same-named PNG render exists,
    it is used as the embedded image to stay broadly compatible with HTML sanitizers.
    """
    display_path = path.with_suffix(".png") if path.suffix.lower() == ".svg" and path.with_suffix(".png").exists() else path
    mime = mimetypes.guess_type(display_path.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(display_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


BOTANICAL_URI = image_data_uri(asset_path("botanical_corner.svg")) if asset_path("botanical_corner.svg").exists() else ""


def hero_botanicals():
    """Two subtle local botanical corner illustrations for the opening and final pages."""
    if not BOTANICAL_URI:
        return ""
    return f"<img class='hero-botanical left' src='{BOTANICAL_URI}' alt='' aria-hidden='true'/><img class='hero-botanical right' src='{BOTANICAL_URI}' alt='' aria-hidden='true'/>"


def show_asset(name, caption=None, width=None, mode=None, alt=None):
    """Render a local illustration in a reusable frame or an animated transparent-character stage."""
    path = asset_path(name)
    if not path.exists():
        st.caption(caption or f"Illustration not found: {name}")
        return
    uri = image_data_uri(path)
    alt_text = safe(alt or caption or path.stem.replace("_", " ").title())
    character_names = {"animal_companions.webp", "parrot_letter.svg", "cat_books.svg"}
    display_mode = mode or ("character" if name in character_names else "scene")
    max_width = f"max-width:{int(width)}px;" if isinstance(width, (int, float)) else ""
    if display_mode == "character":
        pose = "pair-pose" if name == "animal_companions.webp" else ("parrot-pose" if name == "parrot_letter.svg" else "cat-pose")
        st.html(
            f"<div class='character-stage {pose}' style='{max_width}'><img src='{uri}' alt='{alt_text}' loading='lazy'/></div>"
        )
    else:
        caption_html = f"<figcaption class='scene-caption'>{safe(caption)}</figcaption>" if caption else ""
        st.html(
            f"<figure class='scene-frame' style='{max_width}'><img src='{uri}' alt='{alt_text}' loading='lazy'/>{caption_html}</figure>"
        )



def go_to(index):
    st.session_state.chapter = max(0, min(len(CHAPTERS) - 1, index))
    st.rerun()


def page_header():
    st.markdown(f"<div class='brand'><span class='brand-mark'>❧ A Birthday Story for My Sister ❧</span><span>made with love · {BIRTHDAY_AGE} years</span></div>", unsafe_allow_html=True)
    dots = "".join(f"<span class='progress-dot {'current' if i == st.session_state.chapter else ('done' if i < st.session_state.chapter else '')}'></span>" for i in range(len(CHAPTERS)))
    st.markdown(f"<div class='progress-wrap' aria-label='Chapter progress'>{dots}</div><div class='chapter-caption'>Chapter {st.session_state.chapter + 1} of {len(CHAPTERS)} · {safe(CHAPTERS[st.session_state.chapter])}</div>", unsafe_allow_html=True)


def page_nav():
    st.markdown("<hr>", unsafe_allow_html=True)
    left, spacer, right = st.columns([1, 1.2, 1])
    with left:
        if st.session_state.chapter > 0 and st.button("← Previous chapter", use_container_width=True, key="previous_chapter"):
            go_to(st.session_state.chapter - 1)
    with right:
        if st.session_state.chapter < len(CHAPTERS) - 1:
            label = "Turn the page →" if st.session_state.chapter != 0 else "Open your little surprise →"
            if st.button(label, use_container_width=True, key="next_chapter"):
                go_to(st.session_state.chapter + 1)
        else:
            if st.button("↺ Return to the beginning", use_container_width=True, key="restart"):
                go_to(0)


def render_wishes():
    st.markdown("<p class='eyebrow'>Chapter Five · twenty little notes</p><h1>Twenty Wishes for Your Twentieth Birthday</h1><p>Each envelope holds one small wish for the year ahead. Open them in any order, and save the others for another day.</p>", unsafe_allow_html=True)
    opened = len(st.session_state.opened_wishes)
    st.markdown(f"<div class='note'><strong>✉ {opened} of 20 wishes discovered</strong><p style='margin:.25rem 0 0'>There is no need to open all of them at once.</p></div>", unsafe_allow_html=True)
    st.progress(opened / 20)
    st.write("")
    for start_idx in range(0, len(WISHES), 4):
        cols = st.columns(4)
        for col, idx in zip(cols, range(start_idx, min(start_idx + 4, len(WISHES)))):
            title, message = WISHES[idx]
            with col:
                is_open = idx in st.session_state.opened_wishes
                tone = ["sage", "blush", "cream", "sky"][idx % 4]
                st.markdown(
                    f"<div class='wish-card {'open' if is_open else ''} tone-{tone} story-enter'>"
                    f"<div class='wish-seal'>{'✿' if is_open else '✉'}</div>"
                    f"<div class='wish-num'>{idx+1:02d}</div>"
                    f"<div class='wish-title'>{safe(title)}</div>"
                    f"<div class='wish-status'>{'Opened with love' if is_open else 'A sealed little wish'}</div></div>",
                    unsafe_allow_html=True,
                )
                if st.button("Read again ♡" if is_open else "Open envelope", key=f"wish_{idx}", use_container_width=True):
                    st.session_state.opened_wishes.add(idx)
                    st.session_state.selected_wish = idx
                    st.rerun()
    selected = st.session_state.selected_wish
    if selected is not None and 0 <= selected < len(WISHES):
        title, message = WISHES[selected]
        st.markdown(
            f"<div class='paper story-enter'><div class='botanical-row'>❀ · ❧ · ❀</div>"
            f"<p class='eyebrow' style='text-align:center'>Wish {selected+1} · {safe(title)}</p>"
            f"<h2 style='text-align:center'>{safe(title)} ♡</h2>"
            f"<p style='text-align:center;font-size:1.05rem'>{safe(message)}</p></div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown("<div class='note'>Choose any envelope above to discover its wish. The rest will wait patiently for whenever you feel like opening them.</div>", unsafe_allow_html=True)


def world_chapter():
    st.markdown("<p class='eyebrow'>Chapter Three · little things you love</p><h1>Your Little World</h1><p>A small corner for the things that make you happy — a little green, a good story, and your furry and feathered companions.</p><div class='botanical-row'>❧ ❀ ❧</div>", unsafe_allow_html=True)
    cards = [
        ("The Garden", "🌿", "garden_scene.png", "A garden reminder", "Tilagim shuki, hayot seni vaqti-vaqti bilan to‘xtab, atrofdagi go‘zallikni his qilishga undaydigan kichik lahzalar bilan siylasin: yaproqlar orasidan tushayotgan quyosh nuri, yomg‘irdan keyingi gullar yoki fikrlaringni tinchlantiradigan sokin sayrlar.", "garden", "Kichik narsalar ham asta sekinlik bilan o‘sadi."),
        ("The Library", "📚", "library_scene.png", "A wish between pages", "Umid qilamanki, tanlagan har bir kitobing senga yangi g‘oya, taskin beruvchi bir olam yoki aynan kerakli paytda qalbingga yetib boradigan unutilmas bir jumlani tuhfa etadi.", "library", "Mushukcha sen uchun eng qulay kitob o‘qish joyini band qilib qo‘ydi."),
        ("Animal Corner", "🐦", "animal_companions.webp", "Your little companions", "Mushugingning sokin hamrohligi va to‘tiqushingning quvnoq fe’l-atvori kunlaringga kulgu, iliqlik va kutilmagan yoqimli lahzalar olib kiraversin. Ular har bir kuningni yanada go‘zal va unutilmas qilsin.", "animals", "Patli do‘stimiz POLLY DAN senga mittigina tug‘ilgan kun tabrigi!"),
    ]
    cols = st.columns(3)
    for col, (title, emoji, image, sub, message, key, bubble) in zip(cols, cards):
        with col:
            st.markdown(f"<div class='feature'><div class='feature-emoji'>{emoji}</div><h3>{title}</h3><p style='font-size:.9rem'>{sub}</p><div class='botanical-row' style='margin:.15rem'>❧</div></div>", unsafe_allow_html=True)
            if key == "animals":
                show_asset(image, mode="character", alt="Grey cockatiel with yellow crest and orange cheeks beside a fluffy cat")
            else:
                show_asset(image, alt=f"Illustration for {title}")
            if st.button(f"Explore {title} ↗", key=f"world_{key}", use_container_width=True):
                st.session_state.world_open = None if st.session_state.world_open == key else key
                st.rerun()
    if st.session_state.world_open:
        chosen = next((item for item in cards if item[5] == st.session_state.world_open), None)
        if chosen:
            if chosen[5] == "animals":
                show_asset("parrot_letter.svg", mode="character", alt="Cockatiel carrying a little birthday letter")
            elif chosen[5] == "library":
                show_asset("cat_books.svg", mode="character", alt="Fluffy cat resting on a stack of books")
            st.markdown(f"<div class='world-message'><p class='eyebrow'>{chosen[0]} · a little thought</p><h2>{chosen[3]} ♡</h2><p>{chosen[4]}</p><div class='speech-bubble'>✧ {chosen[6]}</div></div>", unsafe_allow_html=True)


# ---------- Header ----------
page_header()

# ---------- Chapter 1 ----------
if st.session_state.chapter == 0:
    left, right = st.columns([1.02, .98], gap="large")
    with left:
        st.markdown(f"""<section class='hero story-enter'><div class='petal-field' aria-hidden='true'><span>✿</span><span>❀</span><span>✿</span><span>❀</span><span>✽</span></div>{hero_botanicals()}<p class='eyebrow'>A little surprise, just for you</p><h1>Someone very special turns {BIRTHDAY_AGE} today…</h1><p class='hero-sub'>Happy birthday, {safe(SISTER_NAME)} ♡</p><p>A tiny digital journey made with love, a little code, and all the good wishes I’m sending from wherever I am today.</p><div class='petals'>❀ ✧ ❀</div></section>""", unsafe_allow_html=True)
        st.write("")
        st.markdown("<div class='panel'><p class='eyebrow'>A note before you begin</p><h3>A little world made for you</h3><p>Bu hikoyani bobma-bob kashf etish yanada maroqli. Seni ochilishini kutayotgan yashirin tilaklar, tashrif buyurishga arziydigan tanish va sevimli go‘shalar hamda eng oxirida seni kutayotgan alohida bir syurpriz kutmoqda.</p><div class='botanical-row'>❀ · ❧ · ❀</div></div>", unsafe_allow_html=True)
    with right:
        show_asset("animal_companions.webp")
        show_asset("birthday_cake.png", caption="Twenty candles, one very loved sister. ♡")

# ---------- Chapter 2 ----------
elif st.session_state.chapter == 1:
    st.markdown("<p class='eyebrow'>Chapter Two · a letter for you</p><h1>Twenty Years of Being You</h1>", unsafe_allow_html=True)
    left, right = st.columns([1.15, .85], gap="large")
    with left:
        letter_html = "<br><br>".join(safe(x).replace("\n", "<br>") for x in BIRTHDAY_LETTER.split("\n\n"))
        st.markdown(f"<div class='paper story-enter'><div class='botanical-row'>❧ ❀ ❧</div><div style='font-family:Playfair Display,Georgia,serif;line-height:1.85'>{letter_html}</div></div>", unsafe_allow_html=True)
    with right:
        show_asset("parrot_letter.svg", mode="character", alt="Cockatiel with a sealed birthday letter")
        st.markdown("<div class='panel'><p class='eyebrow'>A little reminder</p><h2>Sen o‘z sur’atingda ulg‘ayishing va rivojlanishing mumkin.</h2><p>Yigirma yosh — bu yakuniy manzil emas, balki yangi boshlanish. Hali barcha savollarga javob topishing shart emas. O‘rganishda, savol berishda davom et va qalbingga quvonch bag‘ishlaydigan narsalar uchun doimo vaqt ajrat.</p></div>", unsafe_allow_html=True)

# ---------- Chapter 3 ----------
elif st.session_state.chapter == 2:
    world_chapter()

# ---------- Chapter 4 ----------
elif st.session_state.chapter == 3:
    st.markdown("<p class='eyebrow'>Chapter Four · a wish for your future</p><h1>Your Journey in Dentistry</h1>", unsafe_allow_html=True)
    left, right = st.columns([1, 1], gap="large")
    with left:
        show_asset("dentistry_scene.png")
        st.markdown("<div class='panel'><p class='eyebrow'>A little thought</p><p>Stomatologiya sohasi sabr-toqat, aniqlik, muntazam mashq va qat’iyatni talab qiladi. Sen nafaqat bilim olishni, balki insonlarga mehr va g‘amxo‘rlik bilan yondashishni ham o‘rganyapsan. Umid qilamanki, har bir kichik qadam ham seni maqsadingga yaqinlashtirishini yodda tutasan. Muvaffaqiyat izchil harakat qilish, savollar berish, xatolardan saboq olish va o‘zingga o‘sish uchun vaqt berish orqali keladi. O‘zingga ishon, aziz singlim. Har bir yangi kun — yanada yaxshiroq bo‘lish uchun yangi imkoniyat.</p></div>", unsafe_allow_html=True)
    with right:
        show_asset("cat_books.svg", mode="character", alt="A gentle cat resting on books")
        st.markdown("<div class='paper'><div style='font-size:2rem'>🦷 ❧</div><h2>A wish for your future</h2><p>Umid qilamanki, ta’liming seni nafaqat o‘z kasbini puxta biladigan, balki har bir bemorni tinglaydigan, ularga xotirjamlik va ishonch bag‘ishlaydigan, mehr bilan g‘amxo‘rlik qiladigan stomatolog bo‘lib yetishishingga yordam beradi. Zero, haqiqiy shifokorlik faqat muammoni hal qilish emas, balki qarshisidagi insonni tushunish, uning his-tuyg‘ularini inobatga olish va o‘zini xavfsiz his qilishiga yordam berishdir.</p></div>", unsafe_allow_html=True)
        if st.button("Open a special future wish ♡", use_container_width=True):
            st.session_state.future_wish_open = not st.session_state.future_wish_open
        if st.session_state.future_wish_open:
            st.markdown("<div class='note story-enter'>Har bir dars bilan mahorating, har bir qiyinchilik bilan o‘zingga bo‘lgan ishonching ortib borsin. Qilayotgan ishingda esa mehribonlik va insonlarga g‘amxo‘rlik qilish doimo eng muhim qadriyatlaringdan biri bo‘lib qolsin. Mukammal bo‘lishing shart emas — haqiqiy mahoratga erishish uchun o‘rganishda, izlanishda va o‘z ustingda ishlashda davom etishing kifoya.</div>", unsafe_allow_html=True)

# ---------- Chapter 5 ----------
elif st.session_state.chapter == 4:
    render_wishes()

# ---------- Chapter 6 ----------
elif st.session_state.chapter == 5:
    st.markdown("<p class='eyebrow'>Chapter Six · a message across the distance</p><h1>A Little Closer, Even from Far Away</h1>", unsafe_allow_html=True)
    left, right = st.columns([.95, 1.05], gap="large")
    with left:
        show_asset("distance_scene.png", caption="A little window across the distance")
        show_asset("parrot_letter.svg", mode="character", alt="Your cockatiel bringing a small letter")
    with right:
        st.markdown("<div class='paper'><p>My sister,</p><p>Bugun o‘qishim sababli sendan uzoqda bo‘lsam-da, sen doimo xayolimdasan. Tug‘ilgan kuningni yoningda turib nishonlashni juda istardim. Ammo sen istagan vaqtingda ochib, akang seni qanchalik qo‘llab-quvvatlashini va sen bilan faxrlanishini yana bir bor his qilishing uchun o‘zingga xos, samimiy bir sovg‘a yaratishni xohladim.</p><p>Sening qilayotgan harakatlaring, kelajak uchun tuzayotgan rejalaring va kundan kunga rivojlanib borayotganingdan faxrlanaman. Kunlarimiz qanchalik band bo‘lmasin yoki oramizdagi masofa qanchalik uzoq bo‘lmasin, men doimo sen bilanman. Seni qo‘llab-quvvatlashga, dardingni tinglashga va bosib o‘tayotgan har bir qadaming hamda erishayotgan yutuqlaringdan birgalikda quvonishga tayyorman.Bugungi kuning mehr, samimiy kulgu va qalbingga iliqlik bag‘ishlaydigan lahzalarga boy bo‘lsin. Atrofingda seni chin dildan yaxshi ko‘radigan va qadrlaydigan insonlar borligini his qilib, o‘zingni baxtli va ardoqli insondek sezgin.</p><p style='font-family:Playfair Display,Georgia,serif;font-style:italic;color:#65795b'>You are loved, today and always. ♡</p></div>", unsafe_allow_html=True)
        if st.button("Keep this little letter ♡", use_container_width=True):
            st.session_state.distance_open = not st.session_state.distance_open
        if st.session_state.distance_open:
            distance_html = "<br><br>".join(safe(p).replace("\n", "<br>") for p in DISTANCE_LETTER.split("\n\n"))
            st.markdown(f"<div class='note story-enter'>{distance_html}</div>", unsafe_allow_html=True)

# ---------- Chapter 7 ----------
elif st.session_state.chapter == 6:
    if not st.session_state.celebrated:
        st.balloons()
        st.session_state.celebrated = True
    left, right = st.columns([1.02, .98], gap="large")
    with left:
        st.markdown(f"<section class='hero story-enter'><div class='petal-field' aria-hidden='true'><span>✿</span><span>❀</span><span>✿</span><span>❀</span><span>✽</span></div>{hero_botanicals()}<p class='eyebrow'>Chapter Seven · the final surprise</p><h1>Happy 20th Birthday, {safe(SISTER_NAME)}! ♡</h1><p class='hero-sub'>Here’s to a year that feels like you.</p><p>May this new chapter bring good health, meaningful progress, beautiful discoveries, time in nature, books you love, and many happy moments with your little companions.</p><div class='petals'>✿ ✧ ❀ ✧ ✿</div><p>Keep dreaming, keep learning, and keep making room for the things that bring you joy. I’m proud of you.</p><p style='font-family:Playfair Display,Georgia,serif;font-size:1.35rem;color:#65795b'>With love,<br>{safe(BROTHER_NAME)} ♡</p></section>", unsafe_allow_html=True)
        if st.button("🎁 Open your final note", use_container_width=True):
            st.session_state.final_note_open = not st.session_state.final_note_open
    with right:
        show_asset("birthday_cake.png", caption="Twenty candles, one very loved sister. ♡")
        show_asset("animal_companions.webp", mode="character", alt="Cockatiel and cat celebrating together")
        st.markdown("<div class='panel'><p class='eyebrow'>A last little wish</p><p>Kelgusi o‘n ikki oy hayotingda katta yutuqlar va unutilmas voqealar bilan birga, qalbingga taskin beradigan kichik quvonchlarga ham boy bo‘lsin. O‘z oldingga qo‘ygan maqsadlaring sari intilar ekansan, yaratayotgan hayotingdan faxrlanishni va bosib o‘tgan yo‘lingning qadriga yetishni hech qachon unutma.</p><div class='botanical-row'>✿ · ❧ · ✿</div></div>", unsafe_allow_html=True)
    if st.session_state.final_note_open:
        final_html = "<br><br>".join(safe(x).replace("\n", "<br>") for x in FINAL_NOTE.split("\n\n"))
        st.markdown(f"<div class='paper story-enter'><div class='botanical-row'>❀ · ❧ · ❀</div><div style='font-family:Playfair Display,Georgia,serif;line-height:1.85'>{final_html}</div></div>", unsafe_allow_html=True)
    with st.expander("Explore the chapters again"):
        st.write("Choose any part of your little birthday story to revisit.")
        for start in range(0, len(CHAPTERS), 3):
            cols = st.columns(3)
            for col, idx in zip(cols, range(start, min(start + 3, len(CHAPTERS)))):
                with col:
                    if st.button(f"{idx+1}. {CHAPTERS[idx]}", key=f"revisit_{idx}", use_container_width=True):
                        go_to(idx)

page_nav()
st.markdown("<hr><p style='text-align:center;color:#998e7c;font-size:.78rem'>Made with care, books, blossoms, and a brother’s birthday wishes · ❧</p>", unsafe_allow_html=True)

# Optional music: if you add a licensed MP3 at assets/birthday_music.mp3, a player appears.

# Ixtiyoriy fon musiqasi: MP3 va M4A formatlari
music_options = [
    (ASSETS / "birthday_music.mp3", "audio/mpeg"),
    (ASSETS / "birthday_music.m4a", "audio/mp4"),
]

music_file = next(
    ((path, audio_format)
     for path, audio_format in music_options
     if path.is_file()),
    None,
)

if music_file:
    music_path, music_format = music_file

    with st.expander("♫ Hikoya uchun musiqa"):
        st.audio(
            str(music_path),
            format=music_format,
            loop=True,
        )

