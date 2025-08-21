import json
from botcity.web.browsers.chrome import default_options
from webdriver_manager.chrome import ChromeDriverManager
import os
from botcity.web import *
from datetime import datetime
from botcity.plugins.excel import *
import requests

class Bot:
    def bot(self):

        # Flowchart Activity
        # Displayname: Cadastro de Usuários
        flowStep = "__ReferenceID0"

        while True:

            if flowStep == "__ReferenceID0":

                # Read Excel Activity
                # Displayname: Read_Excel
                excelBot = BotExcelPlugin()
                file_or_path = "C:\\Users\\Simone\\Downloads\\lista_clientes.xlsx"

                listaClientes = excelBot.read(file_or_path=file_or_path).as_list(sheet="Sheet1")[1:]
                flowStep = "__ReferenceID1"
                continue

            if flowStep == "__ReferenceID1":

                # Open Browser Activity
                # Displayname: OpenBrowser
                webDriverPath = ChromeDriverManager().install()
                webBot = WebBot()
                webBot.driver_path = webDriverPath
                webBot.browser = Browser.CHROME
                webBot.headless = False
                webBotDef_options = default_options()
                webBotDef_options.add_argument("--page-load-strategy=Normal")
                webBot.options = webBotDef_options
                webBot.browse("https://jornadarpa.com.br/alunos/desafios/cep/")

                flowStep = "__ReferenceID2"
                continue

            if flowStep == "__ReferenceID2":

                # DisplayName: Element_Library

                # Sequence: Element list

                # Find Element Activity
                # Displayname: Find_Element
                campoNome = webBot.find_element(selector="nome", by=By.ID, waiting_time=1000, ensure_visible=False, ensure_clickable=False)

                # Find Element Activity
                # Displayname: Find_Element
                campoCEP = webBot.find_element(selector="cep", by=By.ID, waiting_time=1000, ensure_visible=False, ensure_clickable=False)

                # Find Element Activity
                # Displayname: Find_Element
                campoEstado = webBot.find_element(selector="estado", by=By.ID, waiting_time=1000, ensure_visible=False, ensure_clickable=False)

                # Find Element Activity
                # Displayname: Find_Element
                campoRua = webBot.find_element(selector="rua", by=By.ID, waiting_time=1000, ensure_visible=False, ensure_clickable=False)

                # Find Element Activity
                # Displayname: Find_Element
                campoBairro = webBot.find_element(selector="bairro", by=By.ID, waiting_time=1000, ensure_visible=False, ensure_clickable=False)

                # Find Element Activity
                # Displayname: Find_Element
                botaoSalvar = webBot.find_element(selector="Salvar", by=By.ID, waiting_time=1000, ensure_visible=False, ensure_clickable=False)

                flowStep = "__ReferenceID3"
                continue

            if flowStep == "__ReferenceID3":

                # ForEach Activity
                # Displayname: ForEach
                for linha in listaClientes:
                    # Sequence: Body

                    # Http request Activity
                    # Displayname: 'Http_Request_Swegger'
                    api_key = ''
                    headers = {'Accept': 'application/json'}
                    query_params = {}
                    url = 'https://cepsapi.com.br/getLogradourosByCep/{cep}'
                    path_params = {'cep': 20550000}
                    if 'cep' in path_params:
                        url = url.replace('{cep}', str(path_params['cep']))
                    timeout_sec = 30
                    resultAPI = requests.get(url=url, headers=headers, params=query_params, timeout=timeout_sec)

                    # Displayname: Get_Field_API_Result
                    resultadoUF = (resultAPI.json() if hasattr(resultAPI, 'json') else resultAPI)['data'][0]['uf_sigla']
                    # Displayname: Get_Field_API_Result
                    resultadoRua = (resultAPI.json() if hasattr(resultAPI, 'json') else resultAPI)['data'][0]['logradouro_completo']
                    # Displayname: Get_Field_API_Result
                    resultadoBairro = (resultAPI.json() if hasattr(resultAPI, 'json') else resultAPI)['data'][0]['bairro_nome']
                    # DisplayName: Form_Element_Action_Web

                    # Sequence: Action list

                    # Type Into Activity
                    # Displayname: Type Into campoNome field
                    campoNome.send_keys(linha[0])

                    # Type Into Activity
                    # Displayname: Type Into campoCEP field
                    campoCEP.send_keys(linha[1])

                    # Type Into Activity
                    # Displayname: Type Into campoEstado field
                    campoEstado.send_keys(resultadoUF)

                    # Type Into Activity
                    # Displayname: Type Into campoRua field
                    campoRua.send_keys(resultadoRua)

                    # Type Into Activity
                    # Displayname: Type Into campoBairro field
                    campoBairro.send_keys(resultadoBairro)

                    # Click Activity
                    # Displayname: Click in botaoSalvar element
                    botaoSalvar.click()


            break


        return
if __name__ == '__main__':
    bot = Bot()
    bot.bot()