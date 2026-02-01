import streamlit as st
import pandas as pd
import os
from datetime import datetime

ARCHIVO_DATOS = "asignaturas_registradas.csv"

def cargar_datos():
    if os.path.exists(ARCHIVO_DATOS):
        return pd.read_csv(ARCHIVO_DATOS)
    else:
        return pd.DataFrame(columns=[
            "Asignatura", "Código", "Fecha", "Inicio", "Fin", "Aula", "Maestro", "Campus"
        ])

# Inicializamos valores por defecto en session_state
if "nombre" not in st.session_state:
    st.session_state.nombre = ""
if "codigo" not in st.session_state:
    st.session_state.codigo = ""
if "maestro" not in st.session_state:
    st.session_state.maestro = ""
if "aula" not in st.session_state:
    st.session_state.aula = ""

st.title("📚 Sistema de Registro de Asignaturas")

with st.form("formulario_registro"):
    st.subheader("Ingrese los datos de la asignatura")

    col1, col2 = st.columns(2)

    with col1:
        nombre = st.text_input("Nombre de la asignatura*", value=st.session_state.nombre, key="nombre")
        codigo = st.text_input("Código de asignatura*", value=st.session_state.codigo, key="codigo")
        fecha = st.date_input("Fecha de registro", datetime.now())
        campus = st.selectbox("Campus", ["Tegucigalpa", "San Pedro Sula", "Choluteca", "Virtual"])
        
    with col2:
        maestro = st.text_input("Nombre del Maestro*", value=st.session_state.maestro, key="maestro")
        aula = st.text_input("Aula/Laboratorio*", value=st.session_state.aula, key="aula")
        hora_inicio = st.time_input("Hora de inicio")
        hora_fin = st.time_input("Hora final")

    enviado = st.form_submit_button("Registrar Asignatura")

    if enviado:
        if not nombre or not codigo or not maestro or not aula:
            st.error("❌ Por favor, complete todos los campos marcados con asterisco (*)")
        elif hora_inicio >= hora_fin:
            st.error("❌ La hora de inicio no puede ser mayor o igual a la hora final")
        else:
            nueva_data = {
                "Asignatura": nombre,
                "Código": codigo,
                "Fecha": fecha.strftime("%Y-%m-%d"),
                "Inicio": hora_inicio.strftime("%H:%M"),
                "Fin": hora_fin.strftime("%H:%M"),
                "Aula": aula,
                "Maestro": maestro,
                "Campus": campus
            }

            df_actual = cargar_datos()
            df_nuevo = pd.concat([df_actual, pd.DataFrame([nueva_data])], ignore_index=True)
            df_nuevo.to_csv(ARCHIVO_DATOS, index=False)

            st.success(f"✅ Asignatura '{nombre}' registrada con éxito")

            # 🔥 Limpiar formulario
            st.session_state.nombre = ""
            st.session_state.codigo = ""
            st.session_state.maestro = ""
            st.session_state.aula = ""
            st.rerun()  # Recarga la app para mostrar los campos vacíos

st.divider()
st.subheader("📋 Reporte de Asignaturas Matriculadas")

df_reporte = cargar_datos()

if not df_reporte.empty:
    st.dataframe(df_reporte, use_container_width=True)

    csv = df_reporte.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Descargar Reporte en CSV",
        data=csv,
        file_name='reporte_matricula.csv',
        mime='text/csv',
    )
else:
    st.info("Aún no hay asignaturas registradas.")
