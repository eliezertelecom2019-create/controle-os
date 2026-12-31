import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime, timezone, timedelta
from fpdf import FPDF

st.set_page_config(page_title="Zapper Telecom - Controle de OS", page_icon="📡", layout="centered")

def hoje_brasil():
    fuso_br = timezone(timedelta(hours=-3))
    return datetime.now(fuso_br).date()

# ==========================================
# LISTAS DE MATERIAIS, EQUIPAMENTOS E TÉCNICOS
# ==========================================
LISTA_MATERIAIS = [
    "Fixacabo",
    "Conector APC",
    "Conector UPC",
    "RJ45",
    "Cabo Ethernet",
    "Roldana",
    "Braçadeira de nylon",
    "BAP 2",
    "BAP 3",
    "BAP 4",
    "CABO DROP",
    "Fecho inox",
    "Fita inox",
    "CTO think",
    "Anel AGF",
    "Splitter 1x8",
    "Splitter 1x16",
    "Alça G",
    "Alça P",
    "Cabo As 12fo",
    "CAIXA POCKET",
]

LISTA_EQUIPAMENTOS = [
    "ONU 01B",
    "FIBER 04FA",
    "ONU 02B",
    "HUAWEI",
    "TP_LINK",
]

LISTA_TECNICOS = ["Eliezer", "Pedro", "Dogmar"]
LISTA_CIDADES = ["Franca", "Cristais"]
SENHA_ESTOQUE = "Zapper@2026"

# ==========================================
# CONEXÃO COM GOOGLE SHEETS
# ==========================================
@st.cache_resource
def conectar_planilha():
    dominio = ".".join(["www", "googleapis", "com"])
    escopos = [
        f"https://{dominio}/auth/spreadsheets",
        f"https://{dominio}/auth/drive",
    ]
    credenciais = Credentials.from_service_account_info(
        st.secrets["gcp_service_account"], scopes=escopos
    )
    cliente = gspread.authorize(credenciais)
    return cliente.open("OS_Materiais_Telecom")

# ==========================================
# GERADOR DE PDF DE ENTREGA
# ==========================================
def gerar_pdf_entrega(tecnico, cidade, data_entrega, itens_lista):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Zapper Telecom - Comprovante de Entrega de Material", ln=True, align="C")
    pdf.ln(5)

    pdf.set_font("Arial", "", 11)
    pdf.cell(0, 8, f"Tecnico: {tecnico}".encode("latin-1", "replace").decode("latin-1"), ln=True)
    pdf.cell(0, 8, f"Cidade: {cidade}".encode("latin-1", "replace").decode("latin-1"), ln=True)
    pdf.cell(0, 8, f"Data: {data_entrega}", ln=True)
    pdf.ln(5)

    pdf.set_font("Arial", "B", 11)
    pdf.cell(130, 8, "Material / Equipamento", border=1)
    pdf.cell(50, 8, "Quantidade", border=1, ln=True, align="C")

    pdf.set_font("Arial", "", 11)
    for item, qtd in itens_lista:
        nome_limpo = item.encode("latin-1", "replace").decode("latin-1")
        pdf.cell(130, 8, nome_limpo, border=1)
        pdf.cell(50, 8, str(qtd), border=1, ln=True, align="C")

    pdf.ln(20)
    pdf.line(40, pdf.get_y(), 170, pdf.get_y())
    pdf.ln(2)
    ass_txt = f"Assinatura do Tecnico: {tecnico}".encode("latin-1", "replace").decode("latin-1")
    pdf.cell(0, 8, ass_txt, ln=True, align="C")

    saida = pdf.output(dest="S")
    if isinstance(saida, str):
        return saida.encode("latin-1")
    return bytes(saida)

# ==========================================
# MENU DE NAVEGAÇÃO NO TOPO
# ==========================================
pagina = st.radio(
    "Selecione a operação:",
    ["📋 Lançar OS (Técnico)", "📦 Entregar Material (Estoque)"],
    horizontal=True,
)

st.divider()

# ==========================================
# TELA 1: LANÇAMENTO DE OS (SEM CIDADE)
# ==========================================
if pagina == "📋 Lançar OS (Técnico)":
    st.title("📡 Zapper Telecom - Controle de OS")

    with st.form("form_os", clear_on_submit=True):
        tecnico = st.selectbox(
            "Técnico Responsável:", ["Selecione..."] + LISTA_TECNICOS
        )

        col1, col2 = st.columns(2)
        with col1:
            num_os = st.text_input("Número da Ordem de Serviço:")
        with col2:
            data_os = st.date_input("Data da OS:", value=hoje_brasil())


        st.subheader("🧰 Materiais Utilizados")
        fixacabo = st.number_input("Fixacabo", min_value=0, step=1)
        conector_apc = st.number_input("Conector APC", min_value=0, step=1)
        conector_upc = st.number_input("Conector UPC", min_value=0, step=1)
        rj45 = st.number_input("RJ45", min_value=0, step=1)
        cabo_eth = st.number_input("Cabo Ethernet (metros)", min_value=0, step=1)
        roldana = st.number_input("Roldana", min_value=0, step=1)
        abracadeira = st.number_input("Braçadeira de nylon", min_value=0, step=1)
        bap_2 = st.number_input("BAP 2", min_value=0, step=1)
        bap_3 = st.number_input("BAP 3", min_value=0, step=1)
        bap_4 = st.number_input("BAP 4", min_value=0, step=1)
        cabo_drop = st.number_input("CABO DROP (metros)", min_value=0, step=1)
        fecho_inox = st.number_input("Fecho inox", min_value=0, step=1)
        fita_inox = st.number_input("Fita inox (metros)", min_value=0, step=1)
        cto_think = st.number_input("CTO think", min_value=0, step=1)
        anel_agf = st.number_input("Anel AGF", min_value=0, step=1)
        splitter_1x8 = st.number_input("Splitter 1x8", min_value=0, step=1)
        splitter_1x16 = st.number_input("Splitter 1x16", min_value=0, step=1)
        alca_g = st.number_input("Alça G", min_value=0, step=1)
        alca_p = st.number_input("Alça P", min_value=0, step=1)
        cabo_as_12fo = st.number_input("Cabo As 12fo (metros)", min_value=0, step=1)
        caixa_pocket = st.number_input("CAIXA POCKET", min_value=0, step=1)

        st.subheader("📶 Equipamentos")
        onu_01b = st.number_input("ONU 01B", min_value=0, step=1)
        fiber_04fa = st.number_input("FIBER 04FA", min_value=0, step=1)
        onu_02b = st.number_input("ONU 02B", min_value=0, step=1)
        huawei = st.number_input("HUAWEI", min_value=0, step=1)
        tp_link = st.number_input("TP_LINK", min_value=0, step=1)

        enviado = st.form_submit_button(
            "✅ Enviar Ordem de Serviço", use_container_width=True
        )

        if enviado:
            if tecnico == "Selecione..." or not num_os.strip():
                st.warning(
                    "⚠️ Selecione o Técnico e preencha o número da Ordem de Serviço!"
                )
            else:
                try:
                    sh = conectar_planilha()
                    aba = sh.worksheet("Página1")
                    nova_linha = [
                        tecnico,
                        num_os.strip(),
                        data_os.strftime("%d/%m/%Y"),
                        fixacabo,
                        conector_apc,
                        conector_upc,
                        rj45,
                        cabo_eth,
                        roldana,
                        abracadeira,
                        bap_2,
                        bap_3,
                        bap_4,
                        cabo_drop,
                        fecho_inox,
                        fita_inox,
                        cto_think,
                        anel_agf,
                        splitter_1x8,
                        splitter_1x16,
                        alca_g,
                        alca_p,
                        cabo_as_12fo,
                        caixa_pocket,
                        onu_01b,
                        fiber_04fa,
                        onu_02b,
                        huawei,
                        tp_link,
                    ]
                    aba.append_row(nova_linha, value_input_option="USER_ENTERED")
                    st.success(f"✅ OS {num_os.strip()} enviada com sucesso!")
                except Exception as e:
                    st.error(f"Erro ao salvar na planilha: {e}")

# ==========================================
# TELA 2: SAÍDA DE ESTOQUE (COM SENHA)
# ==========================================
elif pagina == "📦 Entregar Material (Estoque)":
    st.title("📦 Saída de Estoque para Técnico")

    senha_digitada = st.text_input("🔒 Digite a senha do estoque para liberar:", type="password")

    if senha_digitada == SENHA_ESTOQUE:
        col1, col2, col3 = st.columns(3)
        with col1:
            tecnico_ent = st.selectbox("Técnico:", ["Selecione..."] + LISTA_TECNICOS)
        with col2:
            cidade_ent = st.selectbox("Cidade:", LISTA_CIDADES)
        with col3:
            data_ent = st.date_input("Data da Entrega:", value=hoje_brasil())

        st.subheader("Selecione as quantidades entregues:")
        todos_itens = LISTA_MATERIAIS + LISTA_EQUIPAMENTOS
        quantidades = {}

        for item in todos_itens:
            quantidades[item] = st.number_input(
                item, min_value=0, step=1, key=f"ent_{item}"
            )

        if st.button("📤 Registrar Saída de Estoque", use_container_width=True):
            itens_entregues = [(item, qtd) for item, qtd in quantidades.items() if qtd > 0]

            if tecnico_ent == "Selecione...":
                st.warning("⚠️ Selecione o Técnico antes de registrar.")
            elif not itens_entregues:
                st.warning("⚠️ Informe a quantidade de pelo menos um material.")
            else:
                try:
                    sh = conectar_planilha()
                    aba_carga = sh.worksheet("Carga_Tecnicos")
                    data_str = data_ent.strftime("%d/%m/%Y")

                    linhas_para_adicionar = [
                        [data_str, tecnico_ent, cidade_ent, item, qtd]
                        for item, qtd in itens_entregues
                    ]
                    aba_carga.append_rows(
                        linhas_para_adicionar, value_input_option="USER_ENTERED"
                    )

                    pdf_bytes = gerar_pdf_entrega(
                        tecnico_ent, cidade_ent, data_str, itens_entregues
                    )
                    st.session_state["ultimo_pdf"] = pdf_bytes
                    st.session_state["nome_pdf"] = f"Entrega_{tecnico_ent}_{data_ent.strftime('%d-%m-%Y')}.pdf"
                    st.success(
                        f"✅ {len(itens_entregues)} item(ns) registrado(s) para {tecnico_ent}!"
                    )
                except Exception as e:
                    st.error(f"Erro ao registrar saída de estoque: {e}")

        if "ultimo_pdf" in st.session_state:
            st.download_button(
                label="📄 Baixar Comprovante em PDF",
                data=st.session_state["ultimo_pdf"],
                file_name=st.session_state["nome_pdf"],
                mime="application/pdf",
                use_container_width=True,
            )

    elif senha_digitada != "":
        st.error("❌ Senha incorreta!")
