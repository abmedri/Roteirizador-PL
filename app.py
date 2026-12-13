import os
import hmac
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Roteirizador Pro Entregas",
    page_icon="📦",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Proteção CSS no Streamlit (oculta menu, Deploy, rodapé e bloqueia seleção/cópia da interface)
st.markdown(
    """
    <style>
        #MainMenu {visibility: hidden !important;}
        footer {visibility: hidden !important;}
        header {visibility: hidden !important;}
        .stDeployButton {display: none !important;}
        [data-testid="stToolbar"] {display: none !important;}
        [data-testid="stDecoration"] {display: none !important;}
        .block-container {
            padding-top: 0.5rem !important;
            padding-bottom: 0.5rem !important;
            padding-left: 0.5rem !important;
            padding-right: 0.5rem !important;
            max-width: 560px !important;
        }
        * {
            -webkit-user-select: none !important;
            -moz-user-select: none !important;
            -ms-user-select: none !important;
            user-select: none !important;
        }
        input, textarea {
            -webkit-user-select: text !important;
            -moz-user-select: text !important;
            -ms-user-select: text !important;
            user-select: text !important;
        }
        @media print {
            body { display: none !important; }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

def check_password() -> bool:
    """Bloqueia o acesso no servidor Streamlit até que a senha correta seja digitada."""
    if st.session_state.get("password_correct", False):
        return True

    # Busca a senha configurada nos Secrets do Streamlit Cloud (ou usa '123456' se não definida)
    expected_password = st.secrets.get("APP_PASSWORD", "123456")

    st.markdown("### 🔒 Roteirizador Pro — Acesso Restrito")
    st.caption("Digite sua senha de acesso para liberar o sistema de entregas.")

    pwd = st.text_input("Senha", type="password", key="login_pwd")
    if st.button("🔓 Entrar", use_container_width=True, type="primary"):
        if hmac.compare_digest(pwd, str(expected_password)):
            st.session_state["password_correct"] = True
            st.rerun()
        else:
            st.error("❌ Senha incorreta.")
    return False

if not check_password():
    st.stop()

# Carrega o index.html mantendo toda a lógica no navegador (Chave API fica salva só no seu celular)
html_path = os.path.join(os.path.dirname(__file__), "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html_code = f.read()

# Ajusta para não pedir senha duas vezes quando já autenticou no servidor Streamlit
html_code = html_code.replace(
    'if (sessionStorage.getItem("rot_autenticado") === "1") {',
    'sessionStorage.setItem("rot_autenticado", "1"); if (true) {'
)

components.html(html_code, height=920, scrolling=True)
