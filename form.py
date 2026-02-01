import streamlit as st

st.title("Formulario de Registro Estudiatil 1P-2026")

nombre = st.text_input("Nombre completo")
edad = st.number_input(f"Edad", min_value=0, max_value=80)
carrera = st.selectbox("Carrera", ["Ingeniería en Computación","Diseño Web", "Técnico en Informática"])
comentario = st.text_area("Comentario adicional (Opcional)")

if st.button("Enviar"):
    st.write("Datos registrados: ")
    st.write(f"**Nombre Completo**: {nombre}")
    st.write(f"**Edad**: {edad}")
    st.write(f"**Carrera seleccionada**: {carrera}")
    st.write(f"**Comentario**: {comentario}")
    st.success("formulario enviado con éxito")