from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

import time
import pandas as pd

import ClassFds


# Caminho para o Microsoft Edge WebDriver
edge_driver_path = r'D:\My Dev\WINDOWS\SRC\Python\VSO\cotas_cvm\drivers\edge\edgedriver_win64\msedgedriver.exe'

# Configuração do WebDriver
service = Service(edge_driver_path)
options = webdriver.EdgeOptions()

# Inicializa o navegador Edge
driver = webdriver.Edge(service=service, options=options)

# Define o tamanho da janela para 1024x768
driver.set_window_size(1024, 768)

dicFds = {}

try:

    # Garantir que estamos no contexto principal
    driver.switch_to.default_content()

    # Abrir a URL principal
    driver.get("https://cvmweb.cvm.gov.br/swb/default.asp?sg_sistema=fundosreg")

    # Esperar até que o frame "Main" esteja presente
    WebDriverWait(driver, 10).until(
        EC.frame_to_be_available_and_switch_to_it((By.NAME, "Main")))

    # Agora você está dentro do frame "Main"
    # Você pode interagir com os elementos dentro do frame aqui
    # Exemplo: imprimir a URL atual (que deve ser a do frame)
    #print("URL dentro do frame:", driver.current_url)

    # Aqui você pode continuar com suas ações dentro do frame
    # Exemplo: encontrar um elemento dentro do frame

    cnpj_in = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "txtCNPJNome"))
    )

    cnpj_fds = '13.400.050/0001-08'
    cnpj_in.send_keys(cnpj_fds)

    dicFds[cnpj_fds] = ClassFds.Fundo_Cota( cnpj_fds , None, None , None )

    btn_continuar = driver.find_element("id","btnContinuar")
    btn_continuar.click()

    #Click no link do Fundo
    url_fds = driver.find_element(By.XPATH, value='//*[@id="ddlFundos__ctl0_lnkbtn1"]')
    dicFds[cnpj_fds].nome = url_fds.text
    url_fds.click()


    # Aguardar até 10 segundos
    url_dados_diarios = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="Hyperlink2"]/li/font'))
    )
    url_dados_diarios.click()
    
    # Aguardar até 10 segundos
    select_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="ddComptc"]'))
    )

    #select_element = driver.find_element(By.XPATH, '//*[@id="ddComptc"]')
    select = Select(select_element)

    #texto_selecionado = select.first_selected_option.text
    #valor_selecionado = select.first_selected_option.get_attribute("value")
    dicFds[cnpj_fds].anomes = select.first_selected_option.text

    #print(f"Texto selecionado: {texto_selecionado}")
    #print(f"Valor selecionado: {valor_selecionado}")

     #Monta o DataFrame com os valores das Cotas
    tabela = driver.find_element(By.ID, "dgDocDiario")
    linhas = tabela.find_elements(By.TAG_NAME, "tr")

    dados = []
    for linha in linhas:
        celulas = linha.find_elements(By.TAG_NAME, "td")
        linha_dados = [celula.text for celula in celulas]
        dados.append(linha_dados)

    dicFds[cnpj_fds].dfCotaMes  = pd.DataFrame(dados)

    #print(df)

except Exception as e:
    print(f"Ocorreu um erro: {e}")

finally:

     # Aguardar 5 segundos
    #time.sleep(5)
    # Fechar o navegador
    driver.quit()



for chave, clsvalue in dicFds.items():
    print( f"Cnpj: {clsvalue.cnpj}, Nome: {clsvalue.nome}, AnoMes: {clsvalue.anomes} , Dados: {clsvalue.dfCotaMes}" )
    #print(f"Chave: {chave}, Valor: {valor}")
