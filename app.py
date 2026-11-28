
import streamlit as st
from datetime import date, datetime
from zoneinfo import ZoneInfo
import html

# --------------------------------
# CONFIGURACIÓN
# --------------------------------

st.set_page_config(
    page_title="24 días contigo, Gabsy ❤️",
    page_icon="❤️",
    layout="centered"
)

NOMBRE = "Gabsy"
ANIO = 2026

# --------------------------------
# MENSAJES Y SORPRESAS
# --------------------------------

dias = [
    (
        "Mi persona favorita",
        "Gabsy, hoy empieza una pequeña aventura que preparé pensando en ti. Quiero que cada día recuerdes lo importante que eres para mí. ❤️",
        "Tu primer reto: mándame un audio diciendo qué fue lo primero que pensaste cuando empezamos a hablar."
    ),
    (
        "Tu sonrisa",
        "Aunque no pueda verla en persona cada vez que quisiera, imaginar tu sonrisa ya me alegra el día. Tienes una manera muy tuya de hacerme feliz.",
        "Mándame tu emoji más bonito y yo intentaré adivinar qué expresión estás haciendo."
    ),
    (
        "Un gracias enorme",
        "Gracias por llegar a mi vida, por tus palabras, por tu paciencia y por cada ratito que compartimos. No sabes cuánto valoro tenerte.",
        "Hoy te debo una lista de 5 cosas por las que estoy agradecido de tenerte."
    ),
    (
        "Mi lugar favorito",
        "No importa cuántos kilómetros haya entre nosotros: cuando hablamos, siento que estoy un poquito más cerca de ti. Mi lugar favorito también puede ser una conversación contigo.",
        "Vale por una llamada en la que el único plan sea estar juntos, aunque sea a través de una pantalla."
    ),
    (
        "Eres increíble",
        "Admiro tu forma de ser, tus ocurrencias, tu manera de ver las cosas y esos pequeños detalles que te hacen única. Nunca dudes de lo especial que eres.",
        "Dime una cosa de ti que te guste mucho. Yo te diré otra que adoro de ti."
    ),
    (
        "Nuestro pequeño mundo",
        "Me encantan esas conversaciones que empiezan hablando de cualquier cosa y terminan convirtiéndose en uno de mis momentos favoritos.",
        "Hoy tenemos una misión: recordar alguna conversación nuestra que nos haya hecho reír muchísimo."
    ),
    (
        "Mi casualidad favorita",
        "De todas las casualidades que podían pasarme, conocerte fue una de mis favoritas. Qué bonito que nuestros caminos se hayan cruzado.",
        "Hoy te regalo un mensaje sorpresa cuando menos te lo esperes."
    ),
    (
        "Una cita a distancia",
        "No necesitamos estar en el mismo lugar para compartir un momento bonito. A veces basta una pantalla, algo rico para comer y muchas ganas de estar juntos.",
        "Elige una película y la vemos al mismo tiempo, cada uno desde su rinconcito."
    ),
    (
        "Tus abrazos pendientes",
        "Tengo guardados muchos abrazos que todavía no he podido darte. Algún día dejarán de ser imaginarios y podré cumplirlos todos.",
        "Cierra los ojos e imagina un abrazo mío. El día que nos encontremos te cobraré todos juntos. ❤️"
    ),
    (
        "Me haces feliz",
        "Me haces feliz con tus mensajes, tus bromas, tus ocurrencias y hasta con esas pequeñas cosas que quizá tú ni notas.",
        "Reto: mándame una canción que describa cómo te sientes hoy."
    ),
    (
        "Nuestro futuro",
        "Me emociona pensar en todas las cosas que todavía nos quedan por vivir, las risas, las aventuras y esos momentos sencillos que algún día podremos compartir.",
        "Dime tres cosas que te gustaría hacer conmigo cuando podamos estar juntos."
    ),
    (
        "Mi princesa",
        "Quiero que nunca olvides lo valiosa que eres. Mereces cariño bonito, tranquilidad, risas sinceras y alguien que te recuerde lo maravillosa que eres.",
        "Hoy tienes permiso de pedir un caprichito virtual: una canción, una historia o un mensaje especial."
    ),
    (
        "Mi equipo favorito",
        "Me gusta pensar que somos un equipo, que podemos contarnos nuestras cosas, apoyarnos y celebrar hasta los logros más pequeñitos.",
        "Cuéntame algo que hayas conseguido y de lo que te sientas orgullosa. Hoy toca celebrarte."
    ),
    (
        "Un deseo para nosotros",
        "Deseo que nunca nos falten motivos para sonreír, temas de conversación ni ganas de seguir conociéndonos cada día un poquito más.",
        "Pide un deseo para nosotros. Yo también voy a pedir uno."
    ),
    (
        "Esa forma tuya de ser",
        "Hay tantas pequeñas cosas tuyas que me encantan. Tu forma de hablar, tus ocurrencias y esa personalidad que hace que seas simplemente tú.",
        "Hoy te toca recibir tres cumplidos míos. Y no vale responder que exagero. 😂"
    ),
    (
        "Gracias por ser tú",
        "No quiero que cambies tu esencia para agradarle a nadie. Me encanta conocerte tal como eres, con tus virtudes, tus rarezas y todo lo que te hace Gabsy.",
        "Dime una de tus manías más graciosas. Prometo no juzgarte demasiado. 😂"
    ),
    (
        "Aventuras pendientes",
        "Quiero que algún día tengamos historias que ahora solo podemos imaginar. Lugares por conocer, comidas por probar y un montón de recuerdos por crear.",
        "Vamos a inventar nuestra cita ideal para cuando podamos vernos."
    ),
    (
        "Mi tranquilidad",
        "A veces un simple mensaje tuyo puede cambiarme el ánimo. Me gusta saber de ti y sentir que, incluso a la distancia, podemos acompañarnos.",
        "Hoy quiero que me cuentes cómo estuvo tu día, con todos los detalles, incluso los más insignificantes."
    ),
    (
        "Estoy orgulloso de ti",
        "Quiero que sepas que admiro tu esfuerzo y todo lo que haces. Incluso en los días difíciles sigues teniendo un valor enorme. No te olvides de lo capaz que eres.",
        "Hoy quiero escuchar uno de tus sueños y recordarte que puedes luchar por él."
    ),
    (
        "Nuestro idioma secreto",
        "Me encantan esas palabras, bromas y expresiones que tienen sentido porque somos nosotros. Es bonito tener un pequeño mundo que se siente tan nuestro.",
        "Inventemos una palabra secreta que solo nosotros entendamos."
    ),
    (
        "Una lista de sueños",
        "Me gustaría llenar muchas páginas con las cosas que todavía queremos vivir. No importa cuánto falte: me ilusiona imaginar esos momentos contigo.",
        "Hagamos una lista de cinco cosas que queremos hacer juntos algún día."
    ),
    (
        "Mi persona favorita para contarle todo",
        "Me gusta pensar en ti cuando me pasa algo bueno y querer contártelo. También cuando tengo un día complicado y me apetece hablar contigo.",
        "Hoy quiero que me cuentes algo que normalmente no le cuentas a cualquiera."
    ),
    (
        "Ya casi es Navidad",
        "Ojalá pudiera acercarme ahora mismo y desearte una Navidad llena de abrazos. Mientras tanto, te mando todo mi cariño a través de estas palabras.",
        "Hoy toca una llamada navideña, una canción bonita y una promesa: seguir creando momentos juntos."
    ),
    (
        "Mi regalo favorito: tú ❤️",
        "Mi Gabsy, llegamos al último día de este pequeño calendario. Quería regalarte 24 momentos para recordarte que eres alguien muy especial para mí. Puede que la distancia nos impida compartir algunas cosas hoy, pero no puede impedirme quererte, pensarte y soñar con todo lo que nos queda por vivir. Gracias por ser tú, por formar parte de mis días y por hacer que esta aventura tenga sentido. Si pudiera pedir un regalo esta Navidad, sería que la vida nos regale muchos momentos juntos. Te quiero muchísimo, mi niña. ❤️",
        "Esta sorpresa no tiene fecha de caducidad: vale por una cita especial a distancia, organizada por mí, y por todos los abrazos que algún día te voy a dar. Feliz Navidad, Gabsy. 🎄❤️"
    )
]

# --------------------------------
# DISEÑO
# --------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@400;600&display=swap');

.stApp {
    background: linear-gradient(135deg, #fff2ef, #f4dfe2, #fcece4);
    color: #653444;
}

.block-container {
    max-width: 850px;
    padding-top: 35px;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #77364a !important;
}

.hero {
    background: rgba(255,255,255,.75);
    border: 1px solid #e9c4ca;
    border-radius: 25px;
    padding: 30px 15px;
    text-align: center;
    box-shadow: 0 8px 25px #a65c6b20;
}

.hero p {
    color: #865c68;
}

div.stButton > button {
    background: #fffaf8;
    color: #77364a;
    border: 1px solid #e8c5c8;
    border-radius: 16px;
    min-height: 75px;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #f5dce0;
    color: #77364a;
    border-color: #c98796;
}

div.stButton > button:disabled {
    background: #eadfe0;
    color: #a99a9d;
    border: 1px solid #e3d5d7;
    opacity: 0.75;
}

.sorpresa {
    background: #fffaf8;
    border: 1px solid #e8c5c8;
    border-radius: 22px;
    padding: 25px;
    margin-top: 20px;
    text-align: center;
    box-shadow: 0 8px 25px #a65c6b20;
}

.sorpresa p {
    font-size: 18px;
    line-height: 1.7;
    color: #744653;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------
# FECHA DE PERÚ
# --------------------------------

hoy = datetime.now(ZoneInfo("America/Lima")).date()

# --------------------------------
# BIENVENIDA NAVIDEÑA DE GABSY
# --------------------------------

st.markdown("""
<div class="hero">
    <p>✨ UN REGALO HECHO CON AMOR ✨</p>
    <h1>24 días contigo ❤️</h1>
    <h3>Para mi Gabsy</h3>
    <p>Aunque haya kilómetros, siempre hay formas de estar cerquita.</p>
    <p>🎄 24 sorpresas preparadas especialmente para ti 🎄</p>
</div>
""", unsafe_allow_html=True)

st.write("")


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@400;600&display=swap');

.stApp {
    background:
        radial-gradient(circle at 10% 10%, #fff8f5, transparent 30%),
        linear-gradient(135deg, #f8dfe8, #f4e5f1, #fff0e9);
    color: #77364a;
}

.block-container {
    max-width: 1050px;
    padding-top: 22px;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #8c2947 !important;
}

.cartel {
    background: linear-gradient(145deg, #ffe4d5, #f8c8c9, #ffe9d8);
    border: 5px solid #bd8058;
    outline: 2px solid #f9d99b;
    border-radius: 25px;
    padding: 25px 12px;
    text-align: center;
    box-shadow: 0 8px 20px #8e425533;
    margin-bottom: 22px;
}

.cartel h1 {
    font-size: clamp(32px, 6vw, 54px);
    margin: 5px;
}

.cartel p {
    font-size: 16px;
    color: #78384b;
}

.decoracion {
    text-align: center;
    font-size: 38px;
    padding: 8px 0;
}

.letrero {
    background: linear-gradient(90deg, #f6c5b2, #ffe4d3);
    border: 2px solid #c98b67;
    border-radius: 12px;
    padding: 10px 5px;
    text-align: center;
    margin: 10px 0;
    color: #84384a;
    font-family: 'Playfair Display', serif;
    font-size: 15px;
    box-shadow: 0 4px 9px #a65c6b25;
}

div.stButton > button {
    background: linear-gradient(145deg, #ffdce5, #f6b8ca);
    color: #872d4b;
    border: 2px solid #d88da5;
    border-radius: 13px;
    min-height: 78px;
    width: 100%;
    font-size: 19px;
    font-weight: bold;
    box-shadow: 0 4px 5px #a65c6b30;
    transition: 0.2s;
}

div.stButton > button:hover:not(:disabled) {
    background: linear-gradient(145deg, #ffeaf0, #f3a9c0);
    border-color: #a94b6a;
    transform: translateY(-2px);
}

div.stButton > button:disabled {
    background: #e8dce2;
    color: #9f8993;
    border: 2px solid #d6c2cc;
    opacity: 0.9;
}

.sorpresa {
    background: linear-gradient(145deg, #fffaf8, #ffeaf0);
    border: 3px solid #e6b3c2;
    border-radius: 22px;
    padding: 25px;
    margin-top: 25px;
    text-align: center;
    box-shadow: 0 8px 25px #a65c6b25;
}

.sorpresa p {
    font-size: 18px;
    line-height: 1.7;
    color: #744653;
}

@media (max-width: 600px) {
    .block-container {
        padding-left: 10px;
        padding-right: 10px;
    }
}
</style>
""", unsafe_allow_html=True)

# --------------------------------
# CALENDARIO
# --------------------------------

if "dia_abierto" not in st.session_state:
    st.session_state.dia_abierto = None

# Si cambia el día, se cierra la sorpresa anterior.
if st.session_state.get("fecha_seleccionada") != hoy:
    st.session_state.dia_abierto = None
    st.session_state.fecha_seleccionada = hoy

if hoy < date(ANIO, 12, 1):
    st.info("🎁 La primera sorpresa estará disponible el 1 de diciembre. ¡Ya falta poquito, Gabsy!")

elif hoy > date(ANIO, 12, 24):
    st.info("❤️ ¡El calendario ha terminado! Esperamos que hayas disfrutado estas 24 sorpresas, Gabsy.")

else:
    for fila in range(6):
        columnas = st.columns(4)

        for columna in range(4):
            numero = fila * 4 + columna + 1

            with columnas[columna]:
                es_hoy = hoy == date(ANIO, 12, numero)

                if es_hoy:
                    texto = f"🎁 Día {numero}"
                else:
                    texto = f"🔒 Día {numero}"

                if st.button(
                    texto,
                    key=f"puerta_{numero}",
                    disabled=not es_hoy
                ):
                    st.session_state.dia_abierto = numero

# --------------------------------
# MOSTRAR SORPRESA
# --------------------------------

if st.session_state.dia_abierto and hoy.month == 12 and hoy.year == ANIO:
    numero = st.session_state.dia_abierto

    if hoy.day == numero:
        titulo, mensaje, sorpresa = dias[numero - 1]

        st.markdown(f"""
        <div class="sorpresa">
            <h2>💌 Día {numero}</h2>
            <h2>{html.escape(titulo)}</h2>
            <p>{html.escape(mensaje)}</p>
            <h3>✨ Tu sorpresa ✨</h3>
            <p>{html.escape(sorpresa)}</p>
        </div>
        """, unsafe_allow_html=True)

# --------------------------------
# PIE DE PÁGINA
# --------------------------------

st.write("")
st.markdown("""
<p style="text-align:center; color:#986b76;">
Hecho especialmente para Gabsy. ❤️<br>
Con muchísimo amor. 🎄
</p>
""", unsafe_allow_html=True)
