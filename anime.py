import streamlit as st
import requests

JIKAN_BASE_URL = "https://api.jikan.moe/v4/anime"

st.set_page_config(
    page_title="Buscador de Anime 🍜",
    page_icon="🍥",
    layout="centered"
)

st.markdown(
    """
    <h1 style='text-align: center; color: #E76F51;'>🍥 Buscador de Anime (MAL)</h1>
    <p style='text-align: center; color: gray;'>Encuentra información, puntajes y sinopsis de tus animes favoritos.</p>
    <hr style='border: 1px solid #ccc;'>
    """,
    unsafe_allow_html=True
)

query = st.text_input("📝 Ingresa el nombre del anime:", placeholder="Ej: Jujutsu Kaisen")

def buscar_anime(query):
    params = {
        "q": query,
        "limit": 5 
    }
    try:
        response = requests.get(JIKAN_BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("data", []), None
    except requests.exceptions.RequestException as e:
        return [], f"Error de conexión con la API: {e}"

if st.button("🔍 Buscar Anime") and query:
    with st.spinner(f"Buscando anime '{query}'..."):
        resultados, error = buscar_anime(query)

    if error:
        st.error(f"❌ Error: {error}")
    elif resultados:
        st.success(f"✅ Se encontraron {len(resultados)} animes para '{query}'.")

        for anime in resultados:
            titulo = anime.get("title")
            url_mal = anime.get("url")
            
            with st.container(border=True):
                col1, col2 = st.columns([1, 3])
                
                with col1:
                    imagen_url = anime.get("images", {}).get("jpg", {}).get("image_url")
                    if imagen_url:
                        st.image(imagen_url, caption="Póster", use_container_width=True) 
                    else:
                        st.markdown("**No hay imagen**")

                with col2:
                    st.markdown(f"### [{titulo}]({url_mal})", unsafe_allow_html=True)
                    
                    col_info1, col_info2, col_info3 = st.columns(3)
                    with col_info1:
                        st.metric("Puntaje MAL", f"⭐ {anime.get('score', 'N/A')}")
                    with col_info2:
                        st.metric("Episodios", anime.get('episodes', 'N/A'))
                    with col_info3:
                        st.metric("Estado", anime.get('status', 'N/A'))
                    
                    st.markdown("**Sinopsis:**")
                    st.write(anime.get("synopsis", "Sinopsis no disponible.")[:300] + "..." if anime.get("synopsis") else "Sinopsis no disponible.")
                    
                    st.caption(f"Aired: {anime.get('aired', {}).get('string', 'N/A')}")

    else:
        st.info(f"ℹ️ No se encontraron animes con el nombre '{query}'.")