import streamlit as st
from datetime import date, datetime
from zoneinfo import ZoneInfo
import html
from pathlib import Path


# ==========================================
# CONFIGURACIÓN
# ==========================================

st.set_page_config(
    page_title="24 días contigo, Gabsy ❤️",
    page_icon="🎄",
    layout="wide"
)

ANIO = 2026
MODO_VISTA_PREVIA = False
ZONA_HORARIA = ZoneInfo("America/Lima")


# ==========================================
# LOS 24 MENSAJES Y SORPRESAS
# ==========================================

dias = [
    ("Tres meses y todavía me emocionas",
     "Mi Gabsy, hoy me puse a pensar que ya llevamos tres meses siendo novios. Tal vez para otros sea poquito, pero para mí significan un montón de conversaciones, risas, llamadas y momentos que guardo con mucho cariño. Me hace feliz poder decir que eres mi novia. Y aunque lo nuestro sea a través de una pantalla, lo que siento por ti es muy real. ❤️",
     "Quiero que hoy me cuentes cuál ha sido tu recuerdo favorito de estos tres meses. Yo también te voy a contar el mío."),

    ('🎟️ Vale por 2 KitKat',
     'Este vale es para endulzarte el día, mi Gabsy. Me gustaría poder aparecer con tus chocolatitos y ver esa carita feliz, pero mientras tanto te lo mando con todo mi cariño. ❤️',
     'Canjeable por DOS KitKat. Coordinamos para cuando lo quieres o te los guardo para cuando podamos vernos.'),

    ("Mi momento favorito: cuando me llamas",
     "No sé si te das cuenta de lo mucho que me gusta escuchar tu voz. A veces puedo estar haciendo cualquier cosa y, cuando veo que me llamas, se me alegra el día. Me encanta quedarme hablando contigo, escucharte contarme tus cosas y sentir que por un ratito la distancia pesa menos. Si pudiera, alargaría nuestras llamadas un poquito más cada vez. ❤️",
     "Hoy quiero una llamada sin apuros: podemos hablar de cualquier cosa, reírnos o simplemente acompañarnos."),

    ("Mi compañera de partidas",
     "Me encanta jugar Free Fire contigo. No importa tanto si ganamos o perdemos; lo que más disfruto es tenerte en mi equipo, escuchar tus ocurrencias y reírme contigo en medio de la partida. Hasta una partida normal se vuelve especial cuando estás tú. Eres mi compañera favorita, incluso cuando me dejas vendido. 😂❤️",
     "Hoy tenemos una misión: jugar unas partidas juntos. La victoria es opcional; pasarla bien contigo es obligatorio."),

    ('🎟️ Vale por 2 Takis grandes',
     'Un antojito picosito para mi niña. Me encantaría compartirlos contigo y terminar discutiendo en broma quién se queda con el último. 😂❤️',
     'Canjeable por DOS bolsas grandes de Takis. Coordinamos para cuando los quieres o te los guardo para cuando nos encontremos.'),

    ("Tus palabras se me quedan",
     "Hay cosas que me dices que quizá para ti son sencillas, pero yo me las quedo pensando y vuelvo a recordarlas después. Me gusta cómo me haces sentir querido, cómo me hablas y cómo puedes cambiarme el ánimo con un mensajito. Gracias por darme esos momentos en los que sonrío mirando el celular como tonto. ❤️",
     "Hoy quiero que me digas algo bonito que te nazca, y yo voy a contarte una de esas cosas tuyas que se me quedan en la cabeza."),

    ("Una pantalla, una película y tú",
     "Adoro cuando vemos películas juntos, aunque cada uno esté en su casa. Me gusta comentarlas contigo, escuchar tus reacciones y sentir que estamos compartiendo el mismo momento. No necesito que estemos en el mismo sofá para disfrutar una cita contigo; con tenerte al otro lado de la pantalla ya se vuelve un plan que espero con ganas. 🍿❤️",
     "Vale por una noche de película a distancia: tú eliges qué vemos y yo preparo todo para verla contigo al mismo tiempo."),

    ('🎟️ Vale por tu helado favorito',
     'Hoy toca algo dulce para mi persona favorita. Tú eliges el sabor; yo feliz de consentirte aunque sea a la distancia. 🍦',
     'Canjeable por UN helado de tu sabor favorito. Coordinamos la entrega o te lo guardo para cuando podamos vernos.'),

    ("Cuando me cuentas tu día",
     "Me gusta que me cuentes cómo te fue, incluso esas cosas pequeñas que quizá piensas que no tienen importancia. Quiero conocer tus días, tus alegrías, tus enojos, tus ocurrencias y todo lo que pasa por tu cabecita. Me hace sentir cerca de ti poder acompañarte aunque sea escuchándote desde lejos. ❤️",
     "Hoy quiero escucharte contarme tu día con calma. No tienes que resumir nada conmigo."),

    ("Me haces sentir afortunado",
     "A veces me sorprendo sonriendo por algo que dijiste o esperando el momento de volver a hablar contigo. Me haces sentir ilusión, ternura y unas ganas enormes de seguir construyendo esto contigo. Gracias por elegirme también, por dejarme formar parte de tu vida y por hacer que estos tres meses tengan tantos momentos que quiero repetir.",
     "Te voy a mandar un audio contándote tres cosas que me hacen sentir afortunado de tenerte como novia."),

    ('🎟️ Vale por bebida + snack',
     'Una combinación rica para una tarde de antojo. Ojalá pudiera sentarme a tu lado y compartirlo contigo, pero por ahora te lo mando con un montón de cariño. 💗',
     'Canjeable por UNA bebida y UN snack a tu elección. Coordinamos cuando lo vas a querer.'),

    ("Mi lugar feliz también es una llamada",
     "No siempre necesito que pase algo extraordinario para estar feliz contigo. Muchas veces mi momento favorito es simplemente escucharte, hablar de cualquier tontería o quedarnos un rato juntos en llamada. Me gusta esa confianza que vamos creando y la tranquilidad que siento cuando compartimos nuestro tiempo. Ojalá tengamos muchísimas llamadas más.",
     "Hoy elijo pasar un ratito contigo en llamada. Puede ser una charla larga, una partida o solo compañía."),

    ("Quiero seguir siendo tu equipo",
     "Me gusta pensar que no solo somos novios, también somos compañeros. Quiero estar para celebrar tus logros, escucharte cuando algo te preocupe y animarte cuando dudes de ti. No puedo resolver todo desde lejos, pero sí puedo escucharte, apoyarte y recordarte que no tienes que cargar con todo sola. Estoy de tu lado, mi niña. ❤️",
     "Cuéntame algo que te tenga ilusionada o algo que te esté costando. Quiero escucharte y acompañarte."),

    ('🎟️ Vale por tus gomitas favoritas',
     'Un detallito dulce para ti, porque me encanta consentirte y porque sí: mi Gabsy merece sus antojitos. 🍬',
     'Canjeable por UNA bolsita de tus gomitas favoritas. Tú eliges cuáles; me dices cuando.'),

    ("Me encanta tu forma de ser",
     "Me gusta cómo eres conmigo: tus bromas, tus ocurrencias, tu manera de hablarme y esos detalles que hacen que reconozca enseguida que eres tú. No quiero que sientas que tienes que ser perfecta conmigo. Me gusta conocerte de verdad, también en tus días raros, cansados o sensibles. Quiero seguir descubriendo cada parte de ti.",
     "Hoy te voy a decir tres cosas tuyas que me encantan. Y quiero que tú también me digas tres cosas que te gusten de nosotros."),

    ("No cambiaría lo que estamos construyendo",
     "Sé que una relación virtual tiene sus momentos difíciles. Hay días en los que dan ganas de poder abrazarte, estar a tu lado o hacer algo tan sencillo como caminar juntos. Pero también sé que cada llamada, cada mensaje y cada rato compartido vale muchísimo para mí. No quiero que la distancia sea lo único que nos defina; quiero que nos definan las ganas que tenemos de cuidarnos y elegirnos.",
     "Hablemos de una cosa que podamos hacer para que la distancia se sienta un poquito más pequeña."),

    ('🎟️ Vale por papitas + gaseosa',
     'Para esos antojos que aparecen de repente. Elige tu combinación favorita y deja que hoy te consienta un poquito. 🥤❤️',
     'Canjeable por UNA bolsa de papitas y UNA gaseosa a tu elección. Coordinamos cómo hacértelas llegar.'),

    ("Tu voz es de mis sonidos favoritos",
     "Hay algo en escucharte que me hace sentir más cerquita de ti. Me gusta cuando te ríes, cuando me cuentas algo emocionada y hasta cuando nos quedamos buscando tema para seguir hablando. No importa si la llamada dura mucho o poquito: siempre me alegra haber compartido ese ratito contigo.",
     "Quiero guardar un recuerdo bonito de una de nuestras llamadas: hoy cuéntame cuál te ha gustado más y por qué."),
    
    ("Estoy orgulloso de ti, mi niña",
     "Quiero que sepas que veo tu esfuerzo y que admiro muchas cosas de ti, incluso las que quizá tú no reconoces. No tienes que tener todo resuelto ni estar bien todo el tiempo. Si un día te sientes cansada, puedes hablar conmigo. Me importa cómo estás y quiero verte cumplir esas cosas que sueñas.",
     "Cuéntame un sueño que tengas. Quiero escucharlo y pensar contigo en cómo podrías acercarte a él."),

    ('🎟️ Vale por tu postre favorito',
     'Este vale es para darte un gustito porque me nace consentirte. Escoge ese postre que se te antoje y considéralo un cariñito mío. 🍰',
     'Canjeable por UN postre de tu elección. Coordinamos la entrega o lo guardamos para cuando podamos compartirlo.'),
    
    ("Lo que todavía nos espera",
     "Llevamos tres meses y me emociona pensar que todavía nos quedan tantas primeras veces: nuestra primera salida, nuestro primer abrazo, ver una película estando cerquita y todas esas cosas que ahora imaginamos. No sé exactamente cuándo llegará cada momento, pero sí sé que me hace ilusión vivirlos contigo, paso a paso y sin apurarnos.",
     "Hagamos una lista de cinco cosas que queremos hacer juntos cuando podamos estar en el mismo lugar."),
    
    ("Gracias por elegirme",
     "Gracias por estos tres meses, por hacerme un espacio en tus días y por dejarme conocerte un poquito más cada vez. Gracias por tus mensajes, tus llamadas, las partidas, las películas y por todas esas palabras tuyas que me alegran incluso cuando no estamos hablando. Me gusta ser tu novio, Gabsy. Y quiero seguir cuidando esto tan bonito que estamos formando. ❤️",
     "Hoy quiero que recordemos cómo empezó todo y que nos contemos qué es lo que más nos gusta de nuestra relación hasta ahora."),
    
    ('🎟️ Vale sorpresa: tú eliges',
     'Este es un vale para uno de tus antojos. Quiero que puedas elegir algo que de verdad te haga ilusión; me encantará sorprenderte. 🎁',
     'Canjeable por UN antojo a tu elección. Me dices qué se te antoja y coordinamos cómo hacértelo llegar. ¡Este vale es tuyo, Gabsy! ❤️'),
    
    ("Mi regalo favorito: seguir eligiéndote ❤️",
     "Mi Gabsy, llegamos al último día de este calendario y quería que cada puertita te recordara algo: me haces feliz y me encanta compartir mi vida contigo, incluso a la distancia. Estos tres meses me han regalado llamadas que no quería terminar, partidas de Free Fire que se volvieron recuerdos, películas que disfruté más por verlas contigo y palabras tuyas que guardo en el corazón. No sé qué nos traerá cada día, pero sí sé que quiero seguir conociéndote, riéndome contigo, cuidándonos y construyendo lo nuestro. Gracias por ser mi novia, mi niña. Te quiero muchísimo. ❤️",
     "Esta sorpresa no tiene fecha de caducidad: vale por una cita especial a distancia, organizada por mí, y por todos los abrazos que algún día te voy a dar. Feliz Navidad, Gabsy. 🎄❤️")
]


# ==========================================
# FECHA ACTUAL DE PERÚ
# ==========================================

hoy = datetime.now(ZONA_HORARIA).date()


# ==========================================
# ESTILO: ROMÁNTICO, ILUSTRADO Y NAVIDEÑO
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@400;600;700&display=swap');

.stApp {
    /*
       Cielo azul noche arriba, transición violeta/rosa
       y nieve acumulada en la parte inferior.
    */
    background-color: #f9edf2;
    background-image:
        /* Estrellas pequeñas */
        radial-gradient(2px 2px at 5% 4%, #fff 98%, transparent),
        radial-gradient(2px 2px at 14% 12%, #ffe9a8 98%, transparent),
        radial-gradient(3px 3px at 25% 6%, #fff 98%, transparent),
        radial-gradient(2px 2px at 37% 17%, #fff 98%, transparent),
        radial-gradient(2px 2px at 49% 8%, #ffe9a8 98%, transparent),
        radial-gradient(3px 3px at 61% 13%, #fff 98%, transparent),
        radial-gradient(2px 2px at 73% 5%, #fff 98%, transparent),
        radial-gradient(2px 2px at 84% 16%, #ffe9a8 98%, transparent),
        radial-gradient(3px 3px at 95% 7%, #fff 98%, transparent),
        radial-gradient(1.5px 1.5px at 9% 22%, #fff 98%, transparent),
        radial-gradient(1.5px 1.5px at 31% 25%, #fff 98%, transparent),
        radial-gradient(2px 2px at 56% 24%, #fff 98%, transparent),
        radial-gradient(1.5px 1.5px at 78% 27%, #fff 98%, transparent),
        radial-gradient(2px 2px at 92% 23%, #fff 98%, transparent),

        /* Brillos suaves del cielo */
        radial-gradient(ellipse at 50% 0%, rgba(105,133,190,.42), transparent 48%),

        /* Lomas de nieve al pie de la página */
        radial-gradient(ellipse at 4% 100%, #fff 0 10%, transparent 10.5%),
        radial-gradient(ellipse at 27% 103%, #fff 0 13%, transparent 13.5%),
        radial-gradient(ellipse at 54% 103%, #fff 0 12%, transparent 12.5%),
        radial-gradient(ellipse at 78% 103%, #fff 0 14%, transparent 14.5%),
        radial-gradient(ellipse at 100% 100%, #fff 0 11%, transparent 11.5%),

        /* Degradado: noche, crepúsculo y paisaje nevado */
        linear-gradient(
            180deg,
            #101a3d 0%,
            #1c2d59 17%,
            #46547c 29%,
            #9b829e 39%,
            #e8c8d7 53%,
            #f7e8ed 72%,
            #fffafd 91%,
            #eaf3fa 100%
        );
    background-repeat: no-repeat;
    background-size: 100% 100%;
    background-attachment: fixed;
    color: #71394d;
    font-family: 'DM Sans', sans-serif;
}

/* Nieve animada en toda la página: no bloquea los botones */
.stApp::before,
.stApp::after {
    content: "";
    position: fixed;
    inset: -180px 0 0 0;
    pointer-events: none;
    z-index: 9999;
    background-repeat: repeat;
    will-change: background-position;
}

.stApp::before {
    opacity: .72;
    background-image:
        radial-gradient(3px 3px at 22px 34px, rgba(255,255,255,.95) 98%, transparent),
        radial-gradient(2px 2px at 118px 86px, rgba(255,255,255,.88) 98%, transparent),
        radial-gradient(4px 4px at 168px 145px, rgba(255,255,255,.82) 98%, transparent);
    background-size: 210px 210px;
    animation: gabsy-snow-fall 13s linear infinite;
}

.stApp::after {
    opacity: .48;
    background-image:
        radial-gradient(2px 2px at 42px 62px, rgba(255,255,255,.95) 98%, transparent),
        radial-gradient(3px 3px at 154px 22px, rgba(255,255,255,.82) 98%, transparent),
        radial-gradient(2px 2px at 224px 132px, rgba(255,255,255,.9) 98%, transparent);
    background-size: 280px 250px;
    animation: gabsy-snow-fall 19s linear infinite;
}

@keyframes gabsy-snow-fall {
    from { background-position: 0 -180px; }
    to   { background-position: 45px 650px; }
}

/* Pequeño brillo de las estrellas del cielo */
.cartel-gabsy {
    position: relative;
}
.cartel-gabsy::before {
    content: "✦   ·      ✧        ·   ✦";
    position: absolute;
    left: 0;
    right: 0;
    top: -34px;
    color: #fff3c4;
    font-size: 15px;
    letter-spacing: 12px;
    text-shadow: 0 0 7px #fff, 0 0 14px #f6d98b;
    pointer-events: none;
}

@media (prefers-reduced-motion: reduce) {
    .stApp::before, .stApp::after { animation: none; }
}

.block-container {
    max-width: 1450px;
    padding-top: 1.2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #873d59 !important;
}

/* Cartel superior con apariencia de madera */
.cartel-gabsy {
    position: relative;
    margin: 4px auto 18px auto;
    max-width: 850px;
    padding: 22px 18px 18px;
    text-align: center;
    border: 5px solid #9b5d3c;
    border-radius: 18px;
    outline: 2px solid #f6d49a;
    background:
        repeating-linear-gradient(2deg, rgba(112,57,32,.07) 0 2px, transparent 2px 13px),
        linear-gradient(110deg, #e6b88f, #f6d6b4 45%, #dca77e);
    box-shadow: 0 9px 18px rgba(92,48,45,.22), inset 0 0 18px rgba(255,255,255,.45);
}

.cartel-gabsy h1 {
    margin: 0;
    font-size: clamp(30px, 5vw, 52px);
    color: #9d1746 !important;
    text-shadow: 0 2px 0 #f9d8d9;
}

.cartel-gabsy p {
    margin: 5px 0 0;
    color: #78404a;
    font-family: 'Playfair Display', serif;
    font-style: italic;
}

/* Panel central de madera */
.st-key-panel_calendario {
    padding: 14px 13px 17px;
    border: 5px solid #965a3b;
    border-radius: 22px;
    background:
        repeating-linear-gradient(0deg, rgba(108,54,31,.10) 0 2px, transparent 2px 17px),
        linear-gradient(145deg, #d9a27b, #f0c49c 48%, #c98e65);
    box-shadow: inset 0 0 0 3px rgba(255,232,203,.6),
                0 8px 18px rgba(92,48,45,.22);
}

/* Letrero pequeño sobre las puertas */
.subtitulo-calendario {
    text-align: center;
    color: #8e2448;
    font-family: 'Playfair Display', serif;
    font-size: 16px;
    font-style: italic;
    margin: 0 0 12px;
    text-shadow: 0 1px #ffe9d4;
}

/* Puertas arqueadas, con acabado rosa esmaltado */
div.stButton > button {
    position: relative;
    width: 100%;
    min-height: 91px;
    white-space: pre-wrap;
    overflow: hidden;
    color: #963d5b !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 19px !important;
    font-weight: 700 !important;
    line-height: 1.18 !important;
    padding: 9px 5px 8px !important;

    background:
        linear-gradient(90deg, transparent 47%, rgba(255,255,255,.22) 48% 51%, transparent 52%),
        repeating-linear-gradient(90deg, rgba(255,255,255,.06) 0 3px, transparent 3px 10px),
        linear-gradient(145deg, #ffe8ef, #f6b6ca 58%, #e994b1);

    border: 3px solid #d98ca8 !important;
    border-radius: 48% 48% 11px 11px / 27% 27% 11px 11px !important;

    box-shadow:
        inset 0 0 0 3px rgba(255,245,247,.85),
        inset 0 -8px 12px rgba(166,68,103,.10),
        0 5px 0 #b96e89,
        0 8px 12px rgba(91,40,59,.22);
    transition: transform .18s ease, filter .18s ease;
}

/* Pomo de corazón dorado */
div.stButton > button::after {
    content: "♥";
    position: absolute;
    right: 8px;
    top: 50%;
    transform: translateY(-50%);
    color: #d6a13c;
    font-size: 15px;
    text-shadow: 0 1px 2px #fff3c4, 0 0 5px #e9bd63;
    pointer-events: none;
}

div.stButton > button:hover:not(:disabled) {
    transform: translateY(-3px);
    filter: brightness(1.05);
    box-shadow:
        inset 0 0 0 3px rgba(255,245,247,.9),
        0 7px 0 #b96e89,
        0 11px 15px rgba(91,40,59,.25);
}

/* Puertas bloqueadas: conservan su aspecto */
div.stButton > button:disabled {
    opacity: .96 !important;
    color: #a75a75 !important;
    cursor: not-allowed !important;
}

/* Puerta del día */
div.stButton > button[kind="primary"] {
    background:
        linear-gradient(90deg, transparent 47%, rgba(255,255,255,.24) 48% 51%, transparent 52%),
        linear-gradient(145deg, #fff1c9, #f6cf79 60%, #e8ad51) !important;
    border-color: #c58a3d !important;
    color: #744322 !important;
    box-shadow: 0 0 15px #f5cf72, 0 5px 0 #b9853d !important;
    animation: gabsy-door-glow 1.8s ease-in-out infinite alternate;
}

@keyframes gabsy-door-glow {
    from {
        box-shadow: 0 0 7px 2px rgba(255, 215, 120, .65),
                    0 0 15px 4px rgba(255, 130, 180, .45),
                    0 5px 0 #b9853d !important;
        filter: brightness(1);
    }
    to {
        box-shadow: 0 0 13px 4px rgba(255, 231, 157, .98),
                    0 0 27px 9px rgba(255, 112, 174, .75),
                    0 5px 0 #b9853d !important;
        filter: brightness(1.08);
    }
}

/* La puerta 24 tendrá un resplandor especial cuando sea su día. */
.st-key-puerta_24 div.stButton > button[kind="primary"] {
    animation: gabsy-final-door-glow 1.35s ease-in-out infinite alternate;
}

@keyframes gabsy-final-door-glow {
    from {
        box-shadow: 0 0 12px 3px #f7d77b,
                    0 0 24px 7px rgba(255, 105, 166, .65),
                    0 5px 0 #b9853d !important;
    }
    to {
        box-shadow: 0 0 20px 7px #fff0ae,
                    0 0 38px 13px rgba(255, 85, 157, .9),
                    0 5px 0 #b9853d !important;
    }
}

.escena-lateral {
    border: 2px solid #e7b5c4;
    border-radius: 20px;
    background:
        radial-gradient(circle at 50% 10%, rgba(255,255,255,.95), transparent 34%),
        linear-gradient(180deg, #fcebf1, #f4cbd9 70%, #fff0e8);
    box-shadow: 0 7px 16px rgba(105,51,70,.16), inset 0 0 18px rgba(255,255,255,.7);
    padding: 5px;
    overflow: hidden;
}
.escena-lateral svg {
    display: block;
    width: 100%;
    height: auto;
}

.letrero-lateral {
    margin: 10px 0;
    padding: 11px 7px;
    text-align: center;
    color: #7d3c4e;
    font-family: 'Playfair Display', serif;
    font-style: italic;
    font-weight: 700;
    border: 2px solid #a96747;
    border-radius: 8px 16px 8px 16px;
    background: linear-gradient(145deg, #f7d1b1, #d99b72);
    box-shadow: 0 4px 0 #a96b4b, 0 6px 10px rgba(80,42,32,.15);
}

.instruccion {
    text-align: center;
    color: #8f4961;
    font-family: 'Playfair Display', serif;
    font-style: italic;
    padding: 4px 3px 12px;
}

.sorpresa {
    background: linear-gradient(145deg, #fffaf7, #ffeaf0);
    border: 3px solid #e3afbf;
    border-radius: 24px;
    padding: 25px;
    margin-top: 25px;
    text-align: center;
    box-shadow: 0 9px 25px #a65c6b25;
}

.sorpresa .sobre { font-size: 42px; }
.sorpresa p {
    color: #744653;
    font-size: 17px;
    line-height: 1.8;
}

.pie {
    text-align: center;
    color: #986b76;
    padding-top: 22px;
    line-height: 1.8;
    font-family: 'Playfair Display', serif;
    font-style: italic;
}

@media (max-width: 800px) {
    .block-container {
        padding-left: 8px;
        padding-right: 8px;
    }
    div.stButton > button {
        min-height: 75px;
        font-size: 15px !important;
        padding: 6px 3px !important;
    }
    div.stButton > button::after {
        right: 4px;
        font-size: 12px;
    }
}


/* ==========================================
   AJUSTES RESPONSIVOS: TABLET Y CELULAR
   Se agregan sin alterar el diseño de escritorio.
   ========================================== */

/* Evita desbordamientos y mejora el espacio general */
html, body, .stApp, [data-testid="stAppViewContainer"] {
    max-width: 100%;
    overflow-x: hidden;
}

.block-container {
    width: 100%;
    box-sizing: border-box;
}

/* Tablet: reduce márgenes y mantiene las cuatro puertas */
@media (min-width: 601px) and (max-width: 1100px) {
    .block-container {
        padding-left: 16px !important;
        padding-right: 16px !important;
        max-width: 100% !important;
    }

    .st-key-panel_calendario {
        padding: 11px 9px 14px !important;
    }

    div.stButton > button {
        min-height: 82px;
        font-size: clamp(14px, 1.8vw, 18px) !important;
        padding: 7px 4px !important;
    }

    .escena-lateral {
        padding: 3px;
    }

    .letrero-lateral {
        font-size: 13px;
        padding: 8px 4px;
    }

    .sorpresa {
        padding: 20px 16px;
    }
}

/* Celular: oculta solo los adornos laterales y da todo el ancho
   al calendario; las puertas pasan a dos columnas para ser legibles. */
@media (max-width: 600px) {
    .block-container {
        padding: 0.65rem 10px 1.5rem !important;
        max-width: 100% !important;
    }

    .cartel-gabsy {
        margin: 3px auto 13px !important;
        padding: 16px 10px 13px !important;
        border-width: 4px !important;
    }

    .cartel-gabsy h1 {
        font-size: clamp(25px, 7vw, 34px) !important;
        line-height: 1.12 !important;
    }

    .cartel-gabsy p {
        font-size: 13px !important;
        line-height: 1.45 !important;
    }

    /* En el teléfono se conservan los dibujos en el código,
       pero se ocultan para dar espacio al calendario. */
    div[data-testid="stHorizontalBlock"]:has(.escena-lateral) > div:first-child,
    div[data-testid="stHorizontalBlock"]:has(.escena-lateral) > div:last-child {
        display: none !important;
    }

    div[data-testid="stHorizontalBlock"]:has(.escena-lateral) > div:nth-child(2) {
        width: 100% !important;
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }

    .st-key-panel_calendario {
        padding: 10px 8px 12px !important;
        border-width: 4px !important;
        border-radius: 17px !important;
    }

    .subtitulo-calendario {
        font-size: 14px !important;
        line-height: 1.35 !important;
    }

    /* Cada fila de cuatro columnas se reorganiza en dos columnas */
    div[data-testid="stHorizontalBlock"]:has([class*="st-key-puerta_"]) {
        flex-wrap: wrap !important;
        gap: 8px 6px !important;
    }

    div[data-testid="stHorizontalBlock"]:has([class*="st-key-puerta_"]) > div {
        flex: 1 1 calc(50% - 6px) !important;
        width: calc(50% - 6px) !important;
        min-width: calc(50% - 6px) !important;
    }

    div.stButton > button {
        min-height: 76px !important;
        font-size: 16px !important;
        line-height: 1.15 !important;
        padding: 7px 16px 7px 4px !important;
        border-width: 2px !important;
    }

    div.stButton > button::after {
        right: 5px !important;
        font-size: 11px !important;
    }

    .sorpresa {
        margin-top: 17px !important;
        padding: 18px 13px !important;
        border-radius: 18px !important;
    }

    .sorpresa .sobre {
        font-size: 34px !important;
    }

    .sorpresa h2 {
        font-size: 21px !important;
        line-height: 1.25 !important;
        overflow-wrap: anywhere;
    }

    .sorpresa h3 {
        font-size: 18px !important;
    }

    .sorpresa p {
        font-size: 15px !important;
        line-height: 1.65 !important;
        overflow-wrap: anywhere;
    }

    [data-testid="stVideo"] {
        width: 100% !important;
    }

    .pie {
        font-size: 13px !important;
        padding-top: 16px !important;
    }
}

/* Reduce animaciones si el dispositivo lo solicita */
@media (prefers-reduced-motion: reduce) {
    .stApp::before, .stApp::after,
    div.stButton > button[kind="primary"] {
        animation: none !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CARTEL PRINCIPAL
# ==========================================

st.markdown("""
<div class="cartel-gabsy">
    <h1>🎀 24 días contigo, Gabsy ❤️</h1>
    <p>Aunque haya kilómetros, siempre hay formas de estar cerquita.</p>
    <p>— Los días contigo son mi regalo favorito, mi niña. —</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# MÚSICA DEL CALENDARIO
# Coloca el MP4 en la misma carpeta que app.py
# y ponle exactamente el nombre musica_gabsy.mp4
# ==========================================

archivo_musica = Path(__file__).parent / "musica_gabsy.mp4"

st.markdown(
    '<div style="text-align:center; color:#fff4df; '
    'font-family:Georgia,serif; font-style:italic; '
    'text-shadow:0 1px 8px #34234f; margin:8px 0 4px;">'
    '🎶 Nuestra canción para acompañar cada puertita 🎶</div>',
    unsafe_allow_html=True
)

if archivo_musica.is_file():
    st.video(str(archivo_musica))
    st.caption("Pulsa reproducir para escuchar nuestra canción. Puedes pausarla cuando quieras. ❤️")
else:
    st.info(
        "Para añadir la música, coloca el archivo MP4 en la misma carpeta que app.py "
        "y llámalo exactamente musica_gabsy.mp4. Después súbelo también a tu repositorio "
        "de GitHub junto con app.py."
    )


# ==========================================
# ESTADO DE LA PUERTA ABIERTA
# ==========================================

if "dia_abierto" not in st.session_state:
    st.session_state.dia_abierto = None

if st.session_state.get("fecha_seleccionada") != hoy:
    st.session_state.dia_abierto = None
    st.session_state.fecha_seleccionada = hoy


# ==========================================
# ESCENARIO: DECORACIÓN + CALENDARIO
# ==========================================

izquierda, centro, derecha = st.columns([1.15, 4.3, 1.15], gap="small")

# ==========================================
# ILUSTRACIONES LATERALES DIBUJADAS CON SVG
# (No son imágenes externas: se generan desde el propio código)
# ==========================================

ARBOL_Y_MUNECO = """
<div class="escena-lateral">
<svg viewBox="0 0 260 610" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Árbol de Navidad y muñeco de nieve">
<defs>
  <linearGradient id="pine" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#356b54"/><stop offset=".55" stop-color="#174b3d"/><stop offset="1" stop-color="#0e382f"/>
  </linearGradient>
  <linearGradient id="snow" x1="0" y1="0" x2="0" y2="1">
    <stop stop-color="#fffdfd"/><stop offset="1" stop-color="#dcecf0"/>
  </linearGradient>
  <linearGradient id="pink" x1="0" y1="0" x2="1" y2="1">
    <stop stop-color="#ffb6cf"/><stop offset="1" stop-color="#d94e83"/>
  </linearGradient>
  <radialGradient id="glow"><stop stop-color="#fff7bd" stop-opacity=".95"/><stop offset="1" stop-color="#ffd45c" stop-opacity="0"/></radialGradient>
  <filter id="soft"><feGaussianBlur stdDeviation="4"/></filter>
</defs>
<!-- nieve del suelo y copos -->
<ellipse cx="130" cy="585" rx="118" ry="16" fill="#fff" opacity=".75"/>
<g fill="#fff" opacity=".85">
 <circle cx="24" cy="48" r="3"/><circle cx="224" cy="75" r="2.5"/><circle cx="34" cy="190" r="2"/><circle cx="232" cy="250" r="3"/><circle cx="18" cy="330" r="2.5"/><circle cx="232" cy="410" r="2"/><circle cx="38" cy="515" r="3"/>
</g>
<!-- estrella -->
<circle cx="130" cy="33" r="30" fill="url(#glow)" filter="url(#soft)"/>
<path d="M130 4 L138 23 L159 25 L143 39 L148 60 L130 49 L112 60 L117 39 L101 25 L122 23Z" fill="#ffd66d" stroke="#b77a37" stroke-width="2"/>
<path d="M130 12 L135 27 L151 28 L139 38 L143 52 L130 44 L117 52 L121 38 L109 28 L125 27Z" fill="#fff1ae"/>
<!-- árbol, tres niveles frondosos -->
<path d="M130 48 L36 230 Q82 216 130 232 Q180 216 224 230Z" fill="url(#pine)" stroke="#174637" stroke-width="4"/>
<path d="M130 125 L22 355 Q80 335 130 356 Q185 335 238 355Z" fill="url(#pine)" stroke="#174637" stroke-width="4"/>
<path d="M130 235 L12 492 Q75 468 130 493 Q190 468 248 492Z" fill="url(#pine)" stroke="#174637" stroke-width="4"/>
<!-- nieve en ramas -->
<g fill="none" stroke="url(#snow)" stroke-width="12" stroke-linecap="round">
 <path d="M68 166 Q95 177 121 164 Q145 181 177 163"/>
 <path d="M48 285 Q84 300 112 283 Q147 303 190 282"/>
 <path d="M30 420 Q72 435 106 415 Q153 438 218 413"/>
</g>
<!-- guirnalda dorada -->
<path d="M56 196 Q90 216 127 194 Q166 220 204 194 M38 328 Q83 353 128 326 Q176 354 220 326 M25 458 Q79 485 128 455 Q183 486 235 454" fill="none" stroke="#f5c65c" stroke-width="3"/>
<!-- luces con halos -->
<g>
 <g fill="url(#glow)"><circle cx="76" cy="200" r="17"/><circle cx="164" cy="204" r="17"/><circle cx="62" cy="337" r="17"/><circle cx="184" cy="339" r="17"/><circle cx="49" cy="466" r="18"/><circle cx="206" cy="466" r="18"/></g>
 <g fill="#fff3a1" stroke="#d89b39" stroke-width="1.5"><circle cx="76" cy="200" r="5"/><circle cx="164" cy="204" r="5"/><circle cx="62" cy="337" r="5"/><circle cx="184" cy="339" r="5"/><circle cx="49" cy="466" r="5"/><circle cx="206" cy="466" r="5"/></g>
</g>
<!-- esferas y corazones -->
<g stroke="#fff0e6" stroke-width="2">
 <circle cx="94" cy="142" r="10" fill="#e95c91"/><circle cx="177" cy="263" r="11" fill="#f2bd54"/>
 <circle cx="82" cy="300" r="9" fill="#f3a6c3"/><circle cx="200" cy="389" r="10" fill="#e95c91"/>
 <circle cx="88" cy="430" r="10" fill="#f4c35d"/>
</g>
<g fill="#ed4f87" stroke="#ffd4e2" stroke-width="2">
 <path d="M132 267 C112 248 91 271 132 301 C173 271 152 248 132 267Z"/>
 <path d="M159 375 C142 359 126 378 159 402 C192 378 176 359 159 375Z"/>
</g>
<!-- tronco -->
<rect x="113" y="480" width="34" height="57" rx="5" fill="#80513b"/>
<!-- muñeco de nieve, cuerpo -->
<ellipse cx="126" cy="526" rx="62" ry="59" fill="url(#snow)" stroke="#d8b6c2" stroke-width="3"/>
<circle cx="126" cy="445" r="48" fill="url(#snow)" stroke="#d8b6c2" stroke-width="3"/>
<!-- gorro tejido -->
<path d="M80 425 Q83 384 126 381 Q169 384 174 425Z" fill="#d94d82" stroke="#a72e61" stroke-width="3"/>
<path d="M78 423 Q126 410 176 423 L176 438 Q125 450 77 438Z" fill="#f28bb0" stroke="#b83c6d" stroke-width="3"/>
<path d="M92 398 L158 398 M87 408 L164 408" stroke="#ffc2d6" stroke-width="4" opacity=".8"/>
<circle cx="126" cy="380" r="11" fill="#f8a9c5" stroke="#b83c6d" stroke-width="2"/>
<!-- cara -->
<path d="M105 444 Q112 435 119 444 M139 444 Q146 435 153 444" fill="none" stroke="#49333a" stroke-width="4" stroke-linecap="round"/>
<circle cx="102" cy="456" r="8" fill="#f5a2b7" opacity=".8"/><circle cx="151" cy="456" r="8" fill="#f5a2b7" opacity=".8"/>
<path d="M126 449 L153 458 L126 465Z" fill="#f28b35" stroke="#cf6525" stroke-width="2"/>
<path d="M116 471 Q128 482 141 470" fill="none" stroke="#8c4656" stroke-width="3" stroke-linecap="round"/>
<!-- bufanda -->
<path d="M82 485 Q125 506 171 484 L176 501 Q128 526 78 501Z" fill="#d94d82" stroke="#a72e61" stroke-width="3"/>
<path d="M91 499 L82 547 L103 551 L116 505Z" fill="#e978a0" stroke="#a72e61" stroke-width="3"/>
<path d="M92 508 L105 511 M88 520 L101 523 M85 533 L98 536" stroke="#ffd5e2" stroke-width="3"/>
<!-- corazón que sostiene -->
<path d="M130 510 C108 489 91 514 130 548 C169 514 152 489 130 510Z" fill="url(#pink)" stroke="#b83c6d" stroke-width="3"/>
<path d="M116 516 Q128 510 140 520" fill="none" stroke="#ffe3ec" stroke-width="3" stroke-linecap="round"/>
</svg>
</div>
"""

CASITA_Y_LETREROS = """
<div class="escena-lateral">
<svg viewBox="0 0 250 610" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cabaña nevada, letreros y farol">
<defs>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#e9b17d"/><stop offset="1" stop-color="#a96c4b"/></linearGradient>
 <linearGradient id="roof" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff"/><stop offset="1" stop-color="#d8e4ec"/></linearGradient>
 <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#f4c59e"/><stop offset="1" stop-color="#bd805a"/></linearGradient>
 <radialGradient id="lamp"><stop stop-color="#fff4ae" stop-opacity=".9"/><stop offset="1" stop-color="#ffd55c" stop-opacity="0"/></radialGradient>
 <filter id="blur"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<ellipse cx="125" cy="585" rx="112" ry="15" fill="#fff" opacity=".8"/>
<g fill="#fff" opacity=".9"><circle cx="30" cy="38" r="3"/><circle cx="211" cy="68" r="2"/><circle cx="18" cy="170" r="2.5"/><circle cx="224" cy="215" r="3"/><circle cx="20" cy="480" r="2"/></g>
<!-- cabaña -->
<rect x="47" y="83" width="156" height="112" rx="8" fill="url(#wall)" stroke="#71452f" stroke-width="4"/>
<path d="M29 91 L123 17 L220 91 L206 101 L123 39 L43 101Z" fill="url(#roof)" stroke="#9fb4c1" stroke-width="3"/>
<path d="M29 91 Q73 77 123 91 Q174 76 220 91" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>
<rect x="108" y="133" width="31" height="62" rx="5" fill="#68402d" stroke="#42291f" stroke-width="3"/>
<g fill="#ffe18a" stroke="#6f452e" stroke-width="3">
 <rect x="65" y="111" width="31" height="31" rx="3"/><rect x="156" y="111" width="31" height="31" rx="3"/>
</g>
<g stroke="#87532f" stroke-width="2"><path d="M80 111 V142 M65 126 H96 M171 111 V142 M156 126 H187"/></g>
<rect x="115" y="15" width="16" height="28" fill="#87543b"/>
<path d="M111 17 Q123 7 135 17" fill="none" stroke="#fff" stroke-width="5"/>
<!-- nieve acumulada al pie -->
<path d="M27 198 Q74 183 118 198 Q164 184 222 198" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/>
<!-- poste y carteles -->
<rect x="116" y="207" width="20" height="320" rx="6" fill="#8a5538" stroke="#6d402c" stroke-width="3"/>
<g fill="url(#wood)" stroke="#8b5336" stroke-width="3">
 <path d="M19 220 L229 210 L220 258 L29 267 L12 244Z"/>
 <path d="M29 279 L231 286 L219 329 L20 326 L8 304Z"/>
 <path d="M13 344 L227 337 L235 383 L24 392 L5 365Z"/>
 <path d="M24 408 L228 410 L218 455 L18 455 L8 432Z"/>
 <path d="M30 472 L226 465 L230 510 L35 518 L13 494Z"/>
</g>
<g fill="#713f38" font-family="Georgia,serif" font-style="italic" font-weight="bold" font-size="15" text-anchor="middle">
 <text x="124" y="248">Cartas de amor ♡</text>
 <text x="120" y="311">Retos divertidos ♡</text>
 <text x="120" y="373">Mensajes especiales ♡</text>
 <text x="120" y="440">Nuestros sueños ♡</text>
 <text x="120" y="500">Y mucho más... ♡</text>
</g>
<!-- farol cálido -->
<circle cx="183" cy="552" r="50" fill="url(#lamp)" filter="url(#blur)"/>
<path d="M164 527 L203 527 L211 546 L211 585 L157 585 L157 546Z" fill="#8b593d" stroke="#633d2e" stroke-width="4"/>
<path d="M170 537 L197 537 L201 548 L201 576 L167 576 L167 548Z" fill="#ffe39a" stroke="#c38b42" stroke-width="3"/>
<path d="M158 527 Q183 504 209 527Z" fill="#9a6344" stroke="#633d2e" stroke-width="3"/>
<path d="M183 504 L183 492" stroke="#71452f" stroke-width="5"/>
<path d="M177 492 Q183 481 189 492" fill="none" stroke="#71452f" stroke-width="4"/>
<!-- sobre con corazón -->
<path d="M20 542 L112 550 L105 603 L12 594Z" fill="#f2a8bd" stroke="#b95c7a" stroke-width="3"/>
<path d="M20 542 L61 575 L112 550 M12 594 L61 575 L105 603" fill="none" stroke="#d47b98" stroke-width="2"/>
<path d="M62 566 C49 553 39 568 62 588 C85 568 75 553 62 566Z" fill="#d83f72" stroke="#fff0f3" stroke-width="2"/>
</svg>
</div>
"""

izquierda, centro, derecha = st.columns([1.15, 4.3, 1.15], gap="small")

with izquierda:
    st.markdown(ARBOL_Y_MUNECO, unsafe_allow_html=True)
    st.markdown(
        '<div class="letrero-lateral">Un abrazo pendiente ❤️</div>',
        unsafe_allow_html=True
    )

with centro:
    with st.container(key="panel_calendario"):
        st.markdown(
            '<div class="subtitulo-calendario">✨ Cada puertita guarda un detalle para ti ✨</div>',
            unsafe_allow_html=True
        )

        for fila in range(6):
            columnas = st.columns(4, gap="small")

            for columna in range(4):
                numero = fila * 4 + columna + 1
                fecha_puerta = date(ANIO, 12, numero)
                es_hoy = hoy == fecha_puerta

                with columnas[columna]:
                    if es_hoy:
                        texto = f"💗\nDÍA {numero}\n💛"
                        tipo = "primary"
                    else:
                        texto = f"🔒\nDÍA {numero}"
                        tipo = "secondary"

                    if st.button(
                        texto,
                        key=f"puerta_{numero}",
                        disabled=not es_hoy,
                        type=tipo,
                        use_container_width=True
                    ):
                        st.session_state.dia_abierto = numero

with derecha:
    st.markdown(CASITA_Y_LETREROS, unsafe_allow_html=True)
    st.markdown(
        '<div class="letrero-lateral">Nuestro rinconcito 💌</div>',
        unsafe_allow_html=True
    )


# ==========================================
# MENSAJE DE ESTADO
# ==========================================

if hoy < date(ANIO, 12, 1):
    st.info("🎄 La primera puertita se abrirá el 1 de diciembre. ¡Ya falta poquito, Gabsy! ❤️")
elif hoy > date(ANIO, 12, 24):
    st.success("❤️ ¡Las 24 sorpresas han llegado a su final! Feliz Navidad, Gabsy. 🎄")
else:
    st.caption(
        f"Hoy es {hoy.day} de diciembre. "
        "La puerta de hoy es la única que puedes abrir. ❤️"
    )


# ==========================================
# CONTENIDO DE LA PUERTA ABIERTA
# ==========================================

numero = st.session_state.get("dia_abierto")

DIAS_CON_VALE = {2, 5, 8, 11, 14, 17, 20, 23}
# ==========================================
# VISTA PREVIA DE LAS 24 SORPRESAS
# ==========================================

if MODO_VISTA_PREVIA:
    dia_elegido = st.selectbox(
        "🎁 Elige qué sorpresa quieres revisar:",
        options=range(1, 25),
        format_func=lambda n: f"Día {n}: {dias[n-1][0]}"
    )
    numero = dia_elegido
else:
    numero = st.session_state.get("dia_abierto")


# Mostrar la sorpresa elegida o la puerta abierta
if numero is not None and (
    MODO_VISTA_PREVIA or hoy == date(ANIO, 12, numero)
):
    titulo, mensaje, sorpresa = dias[numero - 1]

    st.markdown(f"""
    <div class="sorpresa">
        <div class="sobre">💌</div>
        <h2>Una sorpresita para ti</h2>
        <h2>Día {numero}: {html.escape(titulo)}</h2>
        <p>{html.escape(mensaje)}</p>
        <hr style="border:0; border-top:1px solid #e8c5ce; margin:22px 0;">
        <h3>✨ Tu sorpresa ✨</h3>
        <p>{html.escape(sorpresa)}</p>
        <p>Con muchísimo cariño, para mi Gabsy. ❤️</p>
    </div>
    """, unsafe_allow_html=True)

if numero is not None and hoy == date(ANIO, 12, numero):
    titulo, mensaje, sorpresa = dias[numero - 1]
    es_vale = numero in DIAS_CON_VALE
    encabezado = "🎟️ ¡Tu vale está listo!" if es_vale else "💌 Una sorpresita para ti"
    subtitulo = "Cómo canjearlo" if es_vale else "✨ Tu sorpresa ✨"
    icono = "🎟️" if es_vale else "💌"

    st.markdown(f"""
    <div class="sorpresa">
        <div class="sobre">{icono}</div>
        <h2>{encabezado}</h2>
        <h2>Día {numero}: {html.escape(titulo)}</h2>
        <p>{html.escape(mensaje)}</p>
        <hr style="border:0; border-top:1px solid #e8c5ce; margin:22px 0;">
        <h3>{subtitulo}</h3>
        <p>{html.escape(sorpresa)}</p>
        <p>Con muchísimo cariño, para mi Gabsy. ❤️</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# PIE DE PÁGINA
# ==========================================

st.markdown("""
<div class="pie">
    Hecho especialmente para Gabsy. ❤️<br>
    Aunque estemos lejos, cada día te mando un pedacito de mi cariño. 🎄
</div>
""", unsafe_allow_html=True)
