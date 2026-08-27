import streamlit as st
import pandas as pd

st.set_page_config(page_title="Gestión de Docentes", layout="wide")

st.title("📂 Recursos de Gestión del Docente")
st.subheader("Docentes de Economía y Administración y Finanzas")

NOMBRE_ARCHIVO = 'DOCENTES DE ECONOMÍA Y ADMINISTRACIÓN Y FINANZAS (1).xlsx'

@st.cache_data
def load_data():
    return pd.read_excel(NOMBRE_ARCHIVO)

try:
    df = load_data()
    lista_cursos = sorted(df['CURSO'].dropna().unique().tolist())
    
    curso_seleccionado = st.selectbox("🎓 Seleccione curso:", lista_cursos)
    
    if curso_seleccionado:
        df_filtrado = df[df['CURSO'] == curso_seleccionado]
        
        st.write("---")
        col1, col2 = st.columns([3, 1])
        with col1:
            st.subheader("👨‍🏫 Lista de Docentes")
        with col2:
            st.metric("Total de registros", len(df_filtrado))
            
        csv = df_filtrado.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Descargar lista filtrada (CSV)",
            data=csv,
            file_name=f"Docentes_{curso_seleccionado}.csv",
            mime="text/csv",
        )
        
        st.dataframe(
            df_filtrado[['CAMPUS', 'NRC', 'COD_ASIGNATURA', 'CURSO', 'DOCENTE']],
            use_container_width=True,
            hide_index=True
        )
except Exception as e:
    st.error(f"Error al leer el archivo Excel: {e}")
