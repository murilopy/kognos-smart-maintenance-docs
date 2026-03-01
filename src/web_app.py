import streamlit as st
import os
import tempfile
from app import kognos_translate_manual, kognos_generate_maintenance_insights
from utils import extract_text_from_pdf, load_text_file

# --- Configuração da Página ---
st.set_page_config(
    page_title="Kognos Smart Maintenance",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CSS Customizado para visual Industrial/Enterprise (Dark Mode) ---
st.markdown("""
<style>
    /* Fundo Escuro Global */
    .stApp {
        background-color: #121212;
        color: #E0E0E0;
    }
    
    /* Cabeçalhos */
    h1, h2, h3, h4, h5, h6 {
        color: #F8F9FA !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .super-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #00A3FF, #0055A4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    
    .sub-header {
        font-size: 1.1rem;
        color: #888888;
        margin-bottom: 2rem;
        border-bottom: 1px solid #333;
        padding-bottom: 1rem;
    }
    
    .kognos-card {
        background-color: #1E1E1E;
        border-left: 4px solid #0055A4;
        border-radius: 6px;
        padding: 24px;
        margin-top: 15px;
        margin-bottom: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    /* Ocultar elementos brancos fantasmas do Container Padrão */
    div[data-testid="stVerticalBlock"] > div:empty {
        display: none;
    }
    
    .stButton>button {
        background-color: #0055A4;
        color: white;
        border-radius: 4px;
        font-weight: 600;
        padding: 0.6rem 2.5rem;
        border: none;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background-color: #0077E6;
        box-shadow: 0 0 10px rgba(0, 163, 255, 0.4);
    }
    
    /* Expander Discreto para o Manual Bruto */
    .streamlit-expanderHeader {
        background-color: #262730;
        border-radius: 4px;
        color: #ccc;
    }
    
    /* Área de texto Escura */
    .stTextArea textarea {
        background-color: #262730 !important;
        color: #E0E0E0 !important;
        border: 1px solid #444 !important;
    }
    
    /* Alertas e Mensagens */
    .stAlert {
        border-radius: 4px;
    }
</style>
""", unsafe_allow_html=True)

# --- Gerenciamento de Estado (Para limpar a tela num novo Upload) ---
if 'last_uploaded_file' not in st.session_state:
    st.session_state.last_uploaded_file = None

# --- Cabeçalho da Aplicação ---
st.markdown("<h1 class='super-title'>🏭 Kognos Smart Maintenance</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-header'>Pipeline de Inteligência Industrial | Diagnóstico de Ativos Globais</p>", unsafe_allow_html=True)

# --- Interface Principal (Área de Upload) ---
uploaded_file = st.file_uploader("📥 Ingira o databook ou manual do equipamento suportado (PDF, TXT)", type=['pdf', 'txt'])

# Se houver troca de arquivo, limpa os resultados anteriores
if uploaded_file != st.session_state.last_uploaded_file:
    st.session_state.last_uploaded_file = uploaded_file
    st.session_state.processed = False
    st.session_state.translated_content = ""
    st.session_state.maintenance_summary = ""
    st.session_state.detected_lang = ""

# Só mostra os botões se tiver arquivo carregado e não estiver processado
if uploaded_file is not None and not st.session_state.get('processed', False):
    
    if st.button("⚙️ Iniciar Análise de IA do Chão de Fábrica"):
        
        # --- BLOCO DE PROCESSAMENTO VISUAL ---
        with st.status("Iniciando Pipeline Industrial Kognos...", expanded=True) as status_box:
            
            st.write("🔍 Extraindo dados técnicos do atuador servo ou componente...")
            with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                temp_path = tmp_file.name

            ext = os.path.splitext(uploaded_file.name)[1].lower()
            if ext == '.pdf':
                raw_text = extract_text_from_pdf(temp_path)
            else:
                raw_text = load_text_file(temp_path)
            os.remove(temp_path)
                
            if not raw_text:
                status_box.update(label="Falha na Extração", state="error", expanded=False)
                st.error("⚠️ Documento vazio, protegido ou corrompido.")
            else:
                st.write("🌐 Traduzindo e mapeando terminologias industriais (Azure Translator)...")
                translated_content, detected_lang = kognos_translate_manual(raw_text)
                st.session_state.detected_lang = detected_lang
                
                st.write("🧠 Aplicando heurística de manutenção e segurança (Azure OpenAI)...")
                maintenance_summary = kognos_generate_maintenance_insights(translated_content)
                
                # Salva no estado para renderizar os cards em seguida
                st.session_state.translated_content = translated_content
                st.session_state.maintenance_summary = maintenance_summary
                st.session_state.processed = True
                
                status_box.update(label="Processamento Concluído", state="complete", expanded=False)
                st.rerun() # Força recarregamento limpo da tela com os resultados

# --- RENDERIZAÇÃO CONDICIONAL DOS RESULTADOS (Pós-Processamento) ---
if st.session_state.get('processed', False):
    
    st.success("✅ Diagnóstico estruturado com sucesso.")
    st.info(f"🌐 **Log de Ingestão**: Idioma original detectado como **{st.session_state.detected_lang.upper()}**")
    
    # Nível 2 (Destaque Principal na Tela): O Resumo de Inteligência
    st.markdown("<div class='kognos-card'><h2>📋 IA Diagnóstico de Falhas (Cheat Sheet)</h2>" + st.session_state.maintenance_summary + "</div>", unsafe_allow_html=True)
    
    # Nível 3 (Área Discreta e Retrátil): O manual bruto convertido
    with st.expander("📖 Visualizar Manual Original Completo (Traduzido PT-BR)", expanded=False):
        st.text_area("", value=st.session_state.translated_content, height=350, disabled=True, label_visibility="collapsed")
    
    # Botão de Download Limpo na parte inferior
    final_output = f"====== KOGNOS: DIAGNÓSTICO DO EQUIPAMENTO ======\n\n{st.session_state.maintenance_summary}\n\n\n====== KOGNOS: TEXTO TRADUZIDO BRUTO (PT-BR) ======\n\n{st.session_state.translated_content}"
    
    st.markdown("---")
    st.download_button(
        label="📥 Protocolar Relatório Técnico Completo (.txt)",
        data=final_output,
        file_name=f"{os.path.splitext(uploaded_file.name)[0]}_kognos_report.txt",
        mime="text/plain",
        use_container_width=True
    )
