import requests
import streamlit as st
# Título y aspecto de la página
st.set_page_config(
  page_title="Mi estación meteorológica",
  page_icon="⛅"
)
st.title("⛅ Mi estación meteorológica")
st.write("Datos actuales de nuestra estación.")

# Pega aquí la dirección de TU servidor de Render
URL_API = "https://CAMBIA-ESTO.onrender.com/api/estado"

# Esta función pide los datos al servidor
def obtener_datos():
  try:
    respuesta = requests.get(URL_API, timeout=20)
    respuesta.raise_for_status()
    return respuesta.json()
  except requests.RequestException:
    return None

# Guardamos los datos recibidos
datos = obtener_datos()

# Si hemos recibido datos, los mostramos
if datos:
  st.caption("Última actualización: " + str(datos.get("fecha", "Sin dato")))
  
  col1, col2 = st.columns(2)
with col1:
  st.metric("🌡️ Temperatura", str(datos.get("temperatura_C", "--")) + " °C")
  st.metric("💧 Humedad", str(datos.get("humedad_pct", "--")) + " %")

with col2:
  st.metric("💨 Viento", str(datos.get("viento_kmh", "--")) + " km/h")
  st.metric("🌧️ Lluvia", str(datos.get("lluvia_acumulada_mm", "--")) + " mm")
  
# Creamos un aviso según la temperatura
temperatura = datos.get("temperatura_C")
if temperatura is not None and temperatura > 25:
  st.warning("¡Hace calor! Más de 25 °C.")
elif temperatura is not None and temperatura < 10:
  st.info("¡Hace frío! Menos de 10 °C.")
else:
  st.success("La temperatura es agradable.")
else:
  st.error("No se ha podido conectar con el servidor.")
  st.write("Comprueba la dirección del servidor y vuelve a intentarlo.")


