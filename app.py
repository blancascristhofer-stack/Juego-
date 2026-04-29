import streamlit as st
import random

st.set_page_config(page_title="Trivia Villanas Disney", page_icon="🦹‍♀️")

st.title("🦹‍♀️ Trivia: Villanas de Disney")
st.write("Responde correctamente las 5 preguntas para ganar 🎯")

# Banco de preguntas
preguntas = [
    {
        "pregunta": "¿Cómo se llama la villana de La Sirenita?",
        "correcta": "Úrsula",
        "opciones": ["Úrsula", "Maléfica", "Cruella", "Yzma"]
    },
    {
        "pregunta": "¿Qué villana puede transformarse en dragón?",
        "correcta": "Maléfica",
        "opciones": ["Maléfica", "Reina Malvada", "Madre Gothel", "Lady Tremaine"]
    },
    {
        "pregunta": "¿Quién quiere hacer un abrigo con dálmatas?",
        "correcta": "Cruella de Vil",
        "opciones": ["Cruella de Vil", "Yzma", "Úrsula", "Madame Mim"]
    },
    {
        "pregunta": "¿Qué villana aparece en Blancanieves?",
        "correcta": "Reina Malvada",
        "opciones": ["Reina Malvada", "Maléfica", "Gothel", "Cruella"]
    },
    {
        "pregunta": "¿Qué villana secuestra a Rapunzel?",
        "correcta": "Madre Gothel",
        "opciones": ["Madre Gothel", "Úrsula", "Yzma", "Maléfica"]
    }
]

# Estado
if "respuestas" not in st.session_state:
    st.session_state.respuestas = [None] * len(preguntas)

# Mostrar preguntas con opciones aleatorias
for i, p in enumerate(preguntas):
    st.subheader(f"Pregunta {i+1}")
    
    opciones = p["opciones"].copy()
    random.shuffle(opciones)

    st.session_state.respuestas[i] = st.radio(
        p["pregunta"],
        opciones,
        key=f"pregunta_{i}"
    )

# Botón para evaluar
if st.button("Ver resultado"):
    puntaje = 0

    for i, p in enumerate(preguntas):
        if st.session_state.respuestas[i] == p["correcta"]:
            puntaje += 1

    st.write(f"Tu puntaje: {puntaje}/5")

    if puntaje == 5:
        st.success("🔥 ¡Perfecto! Conoces a todas las villanas")
        st.balloons()
        st.snow()
    else:
        st.warning("Sigue intentando 😈")
