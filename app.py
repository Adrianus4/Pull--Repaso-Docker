import streamlit as st
import random

st.set_page_config(page_title="Amigo Secreto 🎁", page_icon="🎉")

st.title("🎁 Juego de Amigo Secreto")
st.write("Ingresa los nombres de los participantes (uno por línea)")

# Input de nombres
names_input = st.text_area("Participantes:", height=200)

# Botón para generar sorteo
if st.button("🎲 Generar Amigo Secreto"):

    # Procesar nombres
    names = [name.strip() for name in names_input.split("\n") if name.strip()]

    # Validaciones
    if len(names) < 2:
        st.warning("⚠️ Debes ingresar al menos 2 participantes.")
    elif len(names) != len(set(names)):
        st.warning("⚠️ Hay nombres duplicados.")
    else:
        # Mezclar lista
        shuffled = names[:]
        random.shuffle(shuffled)

        # Validar que nadie se asigne a sí mismo
        valid = False
        while not valid:
            valid = True
            random.shuffle(shuffled)
            for i in range(len(names)):
                if names[i] == shuffled[i]:
                    valid = False
                    break

        # Mostrar resultados
        st.success("🎉 ¡Sorteo realizado!")

        for giver, receiver in zip(names, shuffled):
            st.write(f"👉 **{giver}** → 🎁 {receiver}")