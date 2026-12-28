from datetime import datetime
from fpdf import FPDF
import gspread
import streamlit as st

st.set_page_config(page_title="Zapper Telecom - Controle de OS", page_icon="📡")

LISTA_CIDADES = ["Franca", "Cristais", "Outra"]

LISTA_MATERIAIS = [
    "Fixacabo",
    "Conector APC",
    "Conector UPC",
    "RJ45",
    "Cabo Ethernet",
    "Roldana",
    "Abraçadeira de nylon",
    "BAP 2",
    "BAP 3",
    "BAP 4",
    "CABO DROP",
    "ANEL AGF",
    "Jota",
    "FECHO METÁLICO",
    "Caixa Pocket",
    "CTO Think",
    "CEO",
    "Alça G 12fo",
    "Alça P 12fo",
]

LISTA_EQUIPAMENTOS = [
    "ONU 01B",
    "FIBER 04FA",
    "ONU 02B",
    "HUAWEI",
    "TP_LINK",
]

LISTA_TECNICOS = ["Eliezer", "Pedro", "Dogmar", "Outro"]


def conectar_planilha(nome_aba=None):
  prefixo = "https://www." + "googleapis" + ".com/auth/"
  escopos = [
      prefixo + "spreadsheets",
      prefixo + "drive",
  ]
  credenciais_dict = dict(st.secrets["gcp_service_account"])
  cliente = gspread.service_account_from_dict(credenciais_dict, scopes=escopos)
  planilha = cliente.open("OS_Materiais_Telecom")
  if nome_aba:
    return planilha.worksheet(nome_aba)
  return planilha.sheet1


def gerar_pdf_entrega(tecnico, cidade, data_entrega, itens_lista):
  pdf = FPDF()
  pdf.add_page()

  # Cabeçalho
  pdf.set_font("Helvetica", "B", 16)
  pdf.cell(0, 10, "ZAPPER TELECOM", ln=True, align="C")
  pdf.set_font("Helvetica", "B", 13)
  pdf.cell(0, 8, "COMPROVANTE DE SAIDA DE ESTOQUE", ln=True, align="C")
  pdf.ln(6)

  # Dados da entrega
  pdf.set_font("Helvetica", "", 11)
  tec_txt = f"Tecnico: {tecnico}".encode("latin-1", "replace").decode("latin-1")
  cid_txt = f"Cidade: {cidade}".encode("latin-1", "replace").decode("latin-1")
  pdf.cell(0, 7, tec_txt, ln=True)
  pdf.cell(0, 7, cid_txt, ln=True)
  pdf.cell(0, 7, f"Data da Entrega: {data_entrega}", ln=True)
  pdf.ln(6)

  # Cabeçalho da Tabela
  pdf.set_font("Helvetica", "B", 11)
  pdf.cell(140, 8, "Material / Equipamento", border=1)
  pdf.cell(40, 8, "Quantidade", border=1, ln=True, align="C")

  # Linhas dos itens
  pdf.set_font("Helvetica", "", 11)
  for linha in itens_lista:
    item_nome = str(linha[3]).encode("latin-1", "replace").decode("latin-1")
    qtd_valor = str(linha[4])
    pdf.cell(140, 8, item_nome, border=1)
    pdf.cell(40, 8, qtd_valor, border=1, ln=True, align="C")

  # Assinatura
  pdf.ln(22)
  pdf.cell(0, 8, "______________________________________________", ln=True, align="C")
  ass_txt = f"Assinatura do Tecnico: {tecnico}".encode("latin-1", "replace").decode("latin-1")
  pdf.cell(0, 6, ass_txt, ln=True, align="C")

  return bytes(pdf.output())


# Menu de navegação no topo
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
        "Técnico Responsável:*", ["Selecione..."] + LISTA_TECNICOS
    )

    col1, col2 = st.columns(2)
    with col1:
      num_os = st.text_input("Ordem de Serviço:*")
    with col2:
      data_os = st.date_input(
          "Data:*", value=datetime.now(), format="DD/MM/YYYY"
      )

    st.subheader("Quantidade de Materiais")

    fixacabo = st.number_input("Fixacabo", min_value=0, step=1)
    conector_apc = st.number_input("Conector APC", min_value=0, step=1)
    conector_upc = st.number_input("Conector UPC", min_value=0, step=1)
    rj45 = st.number_input("RJ45", min_value=0, step=1)
    cabo_eth = st.number_input("Cabo Ethernet (metros)", min_value=0, step=1)
    roldana = st.number_input("Roldana", min_value=0, step=1)
    abracadeira = st.number_input("Abraçadeira Nylon", min_value=0, step=1)
    bap_2 = st.number_input("BAP 2", min_value=0, step=1)
    bap_3 = st.number_input("BAP 3", min_value=0, step=1)
    bap_4 = st.number_input("BAP 4", min_value=0, step=1)
    cabo_drop = st.number_input("Cabo Drop (metros)", min_value=0, step=1)
    anel_agf = st.number_input("Anel AGF", min_value=0, step=1)
    jota = st.number_input("Jota", min_value=0, step=1)
    fecho_metalico = st.number_input("Fecho Metálico", min_value=0, step=1)
    caixa_pocket = st.number_input("Caixa Pocket", min_value=0, step=1)
    cto_think = st.number_input("CTO Think", min_value=0, step=1)
    ceo = st.number_input("CEO", min_value=0, step=1)
    alca_g_12fo = st.number_input("Alça G 12FO", min_value=0, step=1)
    alca_p_12fo = st.number_input("Alça P 12FO", min_value=0, step=1)

    st.subheader("Equipamentos (ONU / Roteadores)")

    onu_01b = st.number_input("ONU 01B", min_value=0, step=1)
    fiber_04fa = st.number_input("FIBER 04FA", min_value=0, step=1)
    onu_02b = st.number_input("ONU 02B", min_value=0, step=1)
    huawei = st.number_input("HUAWEI", min_value=0, step=1)
    tp_link = st.number_input("TP_LINK", min_value=0, step=1)

    enviado = st.form_submit_button(
        "💾 Enviar Ordem de Serviço", use_container_width=True
    )

    if enviado:
      if tecnico == "Selecione..." or not num_os.strip():
        st.warning(
            "⚠️ Selecione o Técnico e preencha o número da Ordem de Serviço!"
        )
      else:
        try:
          aba = conectar_planilha()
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
              anel_agf,
              jota,
              fecho_metalico,
              caixa_pocket,
              cto_think,
              ceo,
              alca_g_12fo,
              alca_p_12fo,
              onu_01b,
              fiber_04fa,
              onu_02b,
              huawei,
              tp_link,
          ]
          aba.append_row(nova_linha)
          st.success(f"✅ OS {num_os} enviada com sucesso!")
        except Exception as erro:
          st.error(f"Erro ao enviar: {erro}")

# ==========================================
# TELA 2: ENTREGA DE MATERIAL EM LOTE (COM SENHA E CIDADE)
# ==========================================
else:
  st.title("📦 Saída de Estoque para Técnico")

  senha_digitada = st.text_input(
      "🔒 Digite a senha de administrador para liberar:", type="password"
  )

  if senha_digitada == st.secrets["senha_estoque"]:
    with st.form("form_estoque", clear_on_submit=True):
      col1, col2 = st.columns(2)
      with col1:
        tec_estoque = st.selectbox(
            "Técnico:*", ["Selecione..."] + LISTA_TECNICOS
        )
      with col2:
        cid_estoque = st.selectbox("Cidade:*", ["Selecione..."] + LISTA_CIDADES)

      data_estoque = st.date_input(
          "Data da Entrega:*", value=datetime.now(), format="DD/MM/YYYY"
      )

      st.subheader("Quantidade de Materiais Entregues")
      quantidades_estoque = {}
      for mat in LISTA_MATERIAIS:
        quantidades_estoque[mat] = st.number_input(
            mat, min_value=0, step=1, key=f"est_{mat}"
        )

      st.subheader("Equipamentos Entregues (ONU / Roteadores)")
      for eqp in LISTA_EQUIPAMENTOS:
        quantidades_estoque[eqp] = st.number_input(
            eqp, min_value=0, step=1, key=f"est_{eqp}"
        )

      salvar_estoque = st.form_submit_button(
          "📥 Registrar Entrega ao Técnico", use_container_width=True
      )

      if salvar_estoque:
        if tec_estoque == "Selecione..." or cid_estoque == "Selecione...":
          st.warning("⚠️ Selecione o Técnico e a Cidade!")
        else:
          linhas_para_salvar = []
          data_formatada = data_estoque.strftime("%d/%m/%Y")

          for item, qtd in quantidades_estoque.items():
            if qtd > 0:
              linhas_para_salvar.append(
                  [data_formatada, tec_estoque, cid_estoque, item, qtd]
              )

          if not linhas_para_salvar:
            st.warning(
                "⚠️ Informe a quantidade de pelo menos 1 item antes de salvar!"
            )
          else:
            try:
              aba_carga = conectar_planilha("Carga_Tecnicos")
              aba_carga.append_rows(linhas_para_salvar)
              st.success(
                  f"✅ {len(linhas_para_salvar)} item(ns) registrado(s) de uma vez para {tec_estoque} ({cid_estoque})!"
              )
              # Gera e armazena o PDF na sessão
              st.session_state["pdf_bytes"] = gerar_pdf_entrega(
                  tec_estoque, cid_estoque, data_formatada, linhas_para_salvar
              )
              st.session_state["pdf_nome"] = (
                  f"Saida_Estoque_{tec_estoque}_{data_estoque.strftime('%d-%m-%Y')}.pdf"
              )
            except Exception as erro:
              st.error(f"Erro ao registrar no estoque: {erro}")

    # Botão para baixar/imprimir o PDF (fica fora do st.form)
    if "pdf_bytes" in st.session_state:
      st.download_button(
          label="📄 Baixar / Imprimir Comprovante (PDF)",
          data=st.session_state["pdf_bytes"],
          file_name=st.session_state["pdf_nome"],
          mime="application/pdf",
          use_container_width=True,
      )

  elif senha_digitada != "":
    st.error("❌ Senha incorreta! Acesso restrito ao administrador.")
