from datetime import datetime
import gspread
import streamlit as st

st.set_page_config(page_title="Zapper Telecom - Controle de OS", page_icon="📡")
st.title("📡 Zapper Telecom - Controle de OS")

def conectar_planilha():
  prefixo = "https://www." + "googleapis" + ".com/auth/"
  escopos = [
      prefixo + "spreadsheets",
      prefixo + "drive",
  ]
  credenciais_dict = dict(st.secrets["gcp_service_account"])
  cliente = gspread.service_account_from_dict(credenciais_dict, scopes=escopos)
  return cliente.open("OS_Materiais_Telecom").sheet1

with st.form("form_os", clear_on_submit=True):
  tecnico = st.selectbox(
      "Técnico Responsável:*",
      ["Selecione...", "Eliezer", "PEDRO 2", "DOGMAR 3", "Outro"],
  )

  col1, col2 = st.columns(2)
  with col1:
    num_os = st.text_input("Ordem de Serviço:*")
  with col2:
    data_os = st.date_input("Data:*", value=datetime.now(), format="DD/MM/YYYY")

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
