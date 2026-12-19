import streamlit as st
import numpy as np
import pandas as pd
from scipy.stats import poisson

# Configuración de la página
st.set_page_config(
    page_title="Pronósticos Deportivos Pro",
    layout="wide",
)

# Datos de todas las ligas solicitadas
data = {
    "LaLiga": [
        {"id": 1, "local": "Deportivo La Coruña", "visitante": "Real Madrid", "fecha": "2026-12-19", "local_g_fav": 1.1, "local_g_rec": 1.6, "visitante_g_fav": 2.4, "visitante_g_rec": 0.8, "local_cor": 4.5, "visitante_cor": 6.8, "local_tar": 2.2, "visitante_tar": 1.7},
        {"id": 2, "local": "Barcelona", "visitante": "Atlético Madrid", "fecha": "2026-12-20", "local_g_fav": 2.3, "local_g_rec": 0.8, "visitante_g_fav": 1.6, "visitante_g_rec": 1.0, "local_cor": 6.2, "visitante_cor": 5.4, "local_tar": 1.8, "visitante_tar": 2.4},
    ],
    "Premier League": [
        {"id": 3, "local": "Arsenal", "visitante": "Chelsea", "fecha": "2026-12-19", "local_g_fav": 2.1, "local_g_rec": 0.9, "visitante_g_fav": 1.7, "visitante_g_rec": 1.3, "local_cor": 7.1, "visitante_cor": 5.4, "local_tar": 1.5, "visitante_tar": 2.2},
        {"id": 4, "local": "Liverpool", "visitante": "Manchester City", "fecha": "2026-12-20", "local_g_fav": 2.5, "local_g_rec": 1.0, "visitante_g_fav": 2.3, "visitante_g_rec": 1.1, "local_cor": 7.5, "visitante_cor": 6.2, "local_tar": 1.6, "visitante_tar": 1.9},
    ],
    "Serie A": [
        {"id": 7, "local": "Inter de Milán", "visitante": "AC Milan", "fecha": "2026-12-20", "local_g_fav": 2.2, "local_g_rec": 0.8, "visitante_g_fav": 1.8, "visitante_g_rec": 1.1, "local_cor": 6.4, "visitante_cor": 5.8, "local_tar": 2.0, "visitante_tar": 2.3},
        {"id": 8, "local": "Juventus", "visitante": "Napoli", "fecha": "2026-12-20", "local_g_fav": 1.7, "local_g_rec": 0.6, "visitante_g_fav": 1.9, "visitante_g_rec": 1.0, "local_cor": 5.9, "visitante_cor": 6.1, "local_tar": 1.9, "visitante_tar": 2.1},
    ],
    "Bundesliga": [
        {"id": 9, "local": "Bayern Múnich", "visitante": "Borussia Dortmund", "fecha": "2026-12-19", "local_g_fav": 2.8, "local_g_rec": 0.9, "visitante_g_fav": 2.1, "visitante_g_rec": 1.3, "local_cor": 8.1, "visitante_cor": 6.5, "local_tar": 1.4, "visitante_tar": 1.9},
        {"id": 10, "local": "Bayer Leverkusen", "visitante": "RB Leipzig", "fecha": "2026-12-20", "local_g_fav": 2.3, "local_g_rec": 1.0, "visitante_g_fav": 2.0, "visitante_g_rec": 1.2, "local_cor": 6.8, "visitante_cor": 6.0, "local_tar": 1.7, "visitante_tar": 2.0},
    ],
    "Liga Portugal": [
        {"id": 11, "local": "Sporting CP", "visitante": "FC Porto", "fecha": "2026-12-20", "local_g_fav": 2.4, "local_g_rec": 0.7, "visitante_g_fav": 2.0, "visitante_g_rec": 0.9, "local_cor": 6.3, "visitante_cor": 5.5, "local_tar": 1.8, "visitante_tar": 2.2},
    ],
    "Eredivisie": [
        {"id": 12, "local": "PSV Eindhoven", "visitante": "Ajax", "fecha": "2026-12-19", "local_g_fav": 2.6, "local_g_rec": 0.8, "visitante_g_fav": 2.1, "visitante_g_rec": 1.1, "local_cor": 7.3, "visitante_cor": 6.4, "local_tar": 1.5, "visitante_tar": 1.8},
    ],
    "Süper Lig (Turquía)": [
        {"id": 13, "local": "Galatasaray", "visitante": "Fenerbahçe", "fecha": "2026-12-20", "local_g_fav": 2.4, "local_g_rec": 0.8, "visitante_g_fav": 2.2, "visitante_g_rec": 0.9, "local_cor": 7.2, "visitante_cor": 6.1, "local_tar": 2.2, "visitante_tar": 2.5},
    ],
    "Brasileirão": [
        {"id": 14, "local": "Flamengo", "visitante": "Palmeiras", "fecha": "2026-12-21", "local_g_fav": 2.1, "local_g_rec": 0.9, "visitante_g_fav": 1.9, "visitante_g_rec": 1.0, "local_cor": 6.8, "visitante_cor": 6.0, "local_tar": 2.3, "visitante_tar": 2.4},
    ],
    "Liga Profesional Argentina": [
        {"id": 15, "local": "River Plate", "visitante": "Boca Juniors", "fecha": "2026-12-21", "local_g_fav": 2.0, "local_g_rec": 0.7, "visitante_g_fav": 1.7, "visitante_g_rec": 0.9, "local_cor": 6.5, "visitante_cor": 5.9, "local_tar": 2.5, "visitante_tar": 2.7},
    ],
    "UEFA Champions League": [
        {"id": 5, "local": "Real Madrid", "visitante": "Bayern Múnich", "fecha": "2027-02-16", "local_g_fav": 2.4, "local_g_rec": 0.9, "visitante_g_fav": 2.2, "visitante_g_rec": 1.0, "local_cor": 6.8, "visitante_cor": 6.0, "local_tar": 1.9, "visitante_tar": 2.1},
        {"id": 6, "local": "Paris Saint-Germain", "visitante": "Manchester City", "fecha": "2027-02-17", "local_g_fav": 2.1, "local_g_rec": 1.1, "visitante_g_fav": 2.5, "visitante_g_rec": 0.9, "local_cor": 6.5, "visitante_cor": 6.9, "local_tar": 2.0, "visitante_tar": 1.8},
    ],
}

# Motor de cálculo Poisson
def calcular_pronosticos(partido):
    lam_local = partido["local_g_fav"] * 1.1
    lam_visit = partido["visitante_g_fav"] * 0.9
    
    max_goles = 6
    x = np.arange(0, max_goles + 1)
    prob_l = poisson.pmf(x, lam_local)
    prob_v = poisson.pmf(x, lam_visit)
    
    matrix = np.outer(prob_l, prob_v)
    
    win_local = np.sum(np.tril(matrix, -1))
    empate = np.sum(np.diag(matrix))
    win_visitante = np.sum(np.triu(matrix, 1))
    
    over_25 = 1 - np.sum(matrix[0:3, 0:3])
    under_25 = 1 - over_25
    btts = (1 - prob_l[0]) * (1 - prob_v[0])
    
    idx_max = np.unravel_index(np.argmax(matrix), matrix.shape)
    marcador_exacto = f"{idx_max[0]}-{idx_max[1]}"
    
    exp_corners = (partido["local_cor"] + partido["visitante_cor"]) / 2
    exp_tarjetas = (partido["local_tar"] + partido["visitante_tar"])
    
    return {
        "1": round(win_local * 100, 1),
        "X": round(empate * 100, 1),
        "2": round(win_visitante * 100, 1),
        "over_2.5": round(over_25 * 100, 1),
        "under_2.5": round(under_25 * 100, 1),
        "btts": round(btts * 100, 1),
        "marcador": marcador_exacto,
        "corners": round(exp_corners, 1),
        "tarjetas": round(exp_tarjetas, 1)
    }

# Interfaz
st.title("⚽ Pronósticos Deportivos Pro")

# Filtros laterales
st.sidebar.header("Filtros de Competición")
ligas_seleccionadas = st.sidebar.multiselect(
    "Selecciona las ligas a revisar:",
    list(data.keys()),
    default=list(data.keys())
)

todos_partidos = []
for liga in ligas_seleccionadas:
    for p in data[liga]:
        preds = calcular_pronosticos(p)
        p_info = p.copy()
        p_info["liga"] = liga
        p_info.update(preds)
        todos_partidos.append(p_info)

df_partidos = pd.DataFrame(todos_partidos)
if not df_partidos.empty:
    df_partidos["max_prob"] = df_partidos[["1", "2"]].max(axis=1)
    df_partidos = df_partidos.sort_values(by="max_prob", ascending=False)

    st.subheader("Partidos Ordenados por Mayor Probabilidad")
    
    for idx, row in df_partidos.iterrows():
        with st.container(border=True):
            col1, col2, col3, col4 = st.columns([2, 1, 1.5, 1.5])
            
            with col1:
                st.caption(f"🏆 {row['liga']} | Fecha: {row['fecha']}")
                st.markdown(f"**{row['local']}** vs **{row['visitante']}**")
                st.caption(f"Marcador más probable: **{row['marcador']}**")
                
            with col2:
                st.write("**Probabilidades 1X2**")
                st.write(f"1: {row['1']}% | X: {row['X']}% | 2: {row['2']}%")
                
            with col3:
                st.write("**Goles y Ambos Anotan**")
                st.write(f"📈 +2.5 Goles: {row['over_2.5']}%")
                st.write(f"🤝 Ambos Anotan: {row['btts']}%")
                
            with col4:
                st.write("**Estadísticas Esperadas**")
                st.write(f"Corneres: ~{row['corners']}")
                st.write(f"Tarjetas: ~{row['tarjetas']}")
else:
    st.info("Selecciona al menos una liga en el menú lateral.")
