
import streamlit as st
from datetime import date
import html

# --------------------------------
# CONFIGURACIÓN
# --------------------------------

st.set_page_config(
    page_title="24 días contigo ❤️",
    page_icon="❤️",
    layout="centered"
)

NOMBRE = "Gabriela"
ANIO = 2026

# --------------------------------
# MENSAJES Y SORPRESAS
# --------------------------------

dias = [
    ("Mi persona favorita", "Gabriela, qué bonito es tenerte en mi vida. ❤️", "Te regalo un abrazo infinito."),
    ("Tu sonrisa", "Tu sonrisa tiene esa magia que puede mejorar cualquier día.", "Hoy quiero verte sonreír."),
    ("Un gracias", "Gracias por cada momento, cada palabra y cada detalle.", "Hoy te debo una cita especial."),
    ("Mi lugar favorito", "Mi lugar favorito siempre será donde estés tú.", "Vale por muchos besitos."),
    ("Eres increíble", "Admiro muchísimo la persona que eres.", "Hoy quiero escuchar uno de tus sueños."),
    ("Nuestros recuerdos", "Cada recuerdo contigo es un tesoro que guardo en mi corazón.", "Recordemos nuestra aventura favorita."),
    ("Mi suerte", "De todas las casualidades de mi vida, conocerte fue mi favorita.", "Vale por un abrazo sorpresa."),
    ("Contigo", "No necesito días perfectos si puedo compartirlos contigo.", "Hoy elegimos una película juntos."),
    ("Tus abrazos", "Tus abrazos son uno de mis lugares seguros.", "Te debo el abrazo más largo del mundo."),
    ("Me haces feliz", "Incluso los días normales se vuelven especiales contigo.", "Hoy toca una canción para nosotros."),
    ("Nuestro futuro", "Me emociona imaginar todas las aventuras que nos esperan.", "Planeemos una cita futura."),
    ("Eres especial", "No olvides nunca lo maravillosa que eres.", "Hoy eliges nuestro postre."),
    ("Mi equipo", "Me encanta saber que estamos juntos en este camino.", "Una tarde juntos, sin prisas."),
    ("Un deseo", "Deseo que nunca nos falten motivos para reír.", "Pide un deseo para nosotros."),
    ("Tu mirada", "Hay miradas tuyas que dicen todo sin necesidad de palabras.", "Hoy te mando un beso enorme."),
    ("Gracias por ser tú", "No cambiaría tu esencia por nada del mundo.", "Te diré tres cosas que adoro de ti."),
    ("Aventuras", "Quiero seguir creando recuerdos bonitos a tu lado.", "Elige nuestra próxima aventura."),
    ("Mi tranquilidad", "Hablar contigo puede convertirse en mi momento favorito del día.", "Hoy tenemos una conversación especial."),
    ("Te admiro", "Me siento muy feliz de poder celebrar tus logros.", "Hoy hacemos algo que te encante."),
    ("Nuestro idioma", "Me encantan esas pequeñas cosas que solamente nosotros entendemos.", "Inventemos una tradición navideña."),
    ("Un futuro bonito", "Ojalá nos queden muchísimos capítulos por escribir.", "Hagamos una lista de sueños juntos."),
    ("Mi persona", "Eres esa persona a quien quiero contarle hasta lo más pequeño.", "Hoy tienes derecho a elegir el plan."),
    ("Casi Navidad", "Espero que esta Navidad te devuelva toda la felicidad que mereces.", "Prepara tu mejor abrazo navideño."),
    ("Mi regalo favorito", "Gabriela, mi mejor regalo es tenerte en mi vida. Te quiero muchísimo. ❤️", "¡Vale por una cita sorpresa organizada con todo mi amor! 🎄")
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

.door {
    background: #fffaf8;
    border: 1px solid #e8c5c8;
    border-radius: 17px;
    padding: 12px;
    text-align: center;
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
# BIENVENIDA
# --------------------------------

st.markdown(f"""
<div class="hero">
    <p>✨ UN REGALO HECHO CON AMOR ✨</p>
    <h1>24 días contigo ❤️</h1>
    <h3>Para Gabriela</h3>
    <p>Un pequeño detalle para recordarte lo especial que eres para mí.</p>
    <p>🎄 Cada día es una nueva sorpresa 🎄</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.markdown(
    "<p style='text-align:center'>❤️ Abre una puerta cada día ❤️</p>",
    unsafe_allow_html=True
)

# --------------------------------
# CALENDARIO
# --------------------------------

hoy = date.today()

if "dia_abierto" not in st.session_state:
    st.session_state.dia_abierto = None

for fila in range(6):
    columnas = st.columns(4)

    for columna in range(4):
        numero = fila * 4 + columna + 1

        with columnas[columna]:
            fecha_dia = date(ANIO, 12, numero)
            disponible = hoy >= fecha_dia

            if disponible:
                texto = f"🎁 {numero}"
            else:
                texto = f"🔒 {numero}"

            if st.button(
                texto,
                key=f"puerta_{numero}",
                disabled=not disponible
            ):
                st.session_state.dia_abierto = numero

# --------------------------------
# MOSTRAR SORPRESA
# --------------------------------

if st.session_state.dia_abierto:

    numero = st.session_state.dia_abierto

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
Hecho especialmente para ti, Gabriela. ❤️<br>
Con muchísimo amor. 🎄
</p>
""", unsafe_allow_html=True)
