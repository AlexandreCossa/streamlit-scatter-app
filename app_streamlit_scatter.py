import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Configurações da página
st.set_page_config(page_title="Gráfico de Dispersão", page_icon="📈")

st.title("📈 Gráfico de Dispersão - Relação entre Marketing e Vendas")
st.write("""
O gráfico de dispersão é muito utilizado em Data Science para identificar correlações entre duas variáveis numéricas.
No exemplo abaixo, analisamos a relação entre investimento em marketing e vendas.
""")

# Gerar dados simulados
np.random.seed(42)
investimento = np.random.uniform(10, 100, 30)
vendas = investimento * 1.5 + np.random.normal(0, 10, 30)

df = pd.DataFrame({
    'Investimento em Marketing (R$ mil)': investimento,
    'Vendas (R$ mil)': vendas
})

st.subheader("📋 Dados simulados")
st.dataframe(df)

# Controles interativos
cor = st.color_picker("🎨 Escolha a cor dos pontos", "#1f77b4")
alpha = st.slider("🔆 Transparência dos pontos", 0.1, 1.0, 0.7)

# Criação do gráfico
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(df['Investimento em Marketing (R$ mil)'], df['Vendas (R$ mil)'],
           color=cor, alpha=alpha)
ax.set_xlabel('Investimento em Marketing (R$ mil)')
ax.set_ylabel('Vendas (R$ mil)')
ax.set_title('Relação entre Investimento e Vendas')
ax.grid(True, linestyle='--', alpha=0.5)

st.pyplot(fig)

st.markdown("""
#### 🧩 Indicações de uso:
- Avaliar **relações entre variáveis numéricas**  
- Identificar **correlações positivas ou negativas**  
- Detectar **outliers** e padrões de comportamento  
""")
