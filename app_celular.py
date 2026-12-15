from datetime import datetime
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import streamlit as st

st.set_page_config(page_title="OS Materiais Telecom", page_icon="📡")
st.title("📡 Controle de Materiais - OS")

# Conecta com a Planilha do Google usando as credenciais seguras da nuvem
def conectar_planilha():
  escopo = [
      "https://google.com",
      "https://googleapis.com",
  ]
  # Lê as credenciais configuradas no painel do Streamlit Cloud
  credenciais_dict = dict(st.secrets["gcp_service_account"])
  creds = ServiceAccountCredentials.from_json_keyfile_dict(
      credenciais_dict, escopo
  )
  cliente = gspread.authorize(creds)
  return cliente.open("OS_Materiais_Telecom").sheet1

with st.form("form_os", clear_on_submit=True):
  # Campo para saber qual técnico lançou a OS
  tecnico = st.selectbox(
      "Técnico Responsável:*",
      ["Selecione...", "Eliezer", "Técnico 2", "Técnico 3", "Outro"],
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
        ]
        aba.append_row(nova_linha)
        st.success(f"✅ OS {num_os} enviada com sucesso!")
      except Exception as erro:
        st.error(f"Erro ao enviar: {erro}")
