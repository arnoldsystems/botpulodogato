from kivy.lang import Builder
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.popup import Popup
from kivy.uix.image import Image
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.behaviors import ToggleButtonBehavior
from kivy.properties import StringProperty
from kivy.properties import ObjectProperty
from threading import Thread
from kivy.clock import Clock
from playwright.sync_api import sync_playwright
import random, time

Window.maximize()

class MainScreen(Screen): 
    num_perguntas = ObjectProperty(None)
    output_text = ObjectProperty(None)

    NOME = 'Achilles'
    TELEFONE = '11911111111'
    EMAIL = 'achillesguarim@gmail.com'
    MENSAGENS = [f"""Prezado Corretor(a), tudo bem? 
Sou proprietário de imóvel muito parecido com esse de seu anúncio. 
Gostaria de saber se você tem interesse em comercializá-lo. 
Pago comissão integral, 100% o valor do primeiro aluguel. 
NÃO SOU CORRETOR.
Caso tenha interesse entre em contato por e-mail: achillesguarim@gmail.com.
Abs,
Achilles""",
f"""Olá tudo bem? 
Tenho um imóvel parecido com esse de seu anúncio. 
Gostaria de saber se você tem interesse em comercializá-lo. 
Sou proprietário. NÃO SOU CORRETOR.
Pago comissão integral, 100% o valor do primeiro aluguel.
Caso tenha interesse entre em contato por e-mail: achillesguarim@gmail.com.
Abs,
Achilles""",
f"""Prezado(a), 
Possuo um imóvel parecido com esse de seu anúncio. 
Você tem interesse em comercializá-lo? 
Sou proprietário, não sou corretor.
Pago comissão integral, 100% o valor do primeiro aluguel. 
Caso tenha interesse entre em contato por e-mail: achillesguarim@gmail.com.
Obrigado
Abs,
Achilles"""]

    def zap_imoveis(self, page, NOME, TELEFONE, EMAIL, MENSAGENS):
        #1ª pesquisa
        page.goto("https://www.zapimoveis.com.br/aluguel/loja-salao/sp+sao-paulo+zona-oeste+pinheiros/?transacao=aluguel&onde=,S%C3%A3o%20Paulo,S%C3%A3o%20Paulo,Zona%20Oeste,Pinheiros,,,neighborhood,BR%3ESao%20Paulo%3ENULL%3ESao%20Paulo%3EZona%20Oeste%3EPinheiros,-23.563579,-46.691607,;,S%C3%A3o%20Paulo,S%C3%A3o%20Paulo,Zona%20Oeste,Lapa,,,neighborhood,BR%3ESao%20Paulo%3ENULL%3ESao%20Paulo%3EZona%20Oeste%3ELapa,-23.533414,-46.705553,;,S%C3%A3o%20Paulo,S%C3%A3o%20Paulo,Zona%20Oeste,Vila%20Romana,,,neighborhood,BR%3ESao%20Paulo%3ENULL%3ESao%20Paulo%3EZona%20Oeste%3EVila%20Romana,-23.52919,-46.697924,;,S%C3%A3o%20Paulo,S%C3%A3o%20Paulo,Zona%20Sul,Vila%20Santa%20Catarina,,,neighborhood,BR%3ESao%20Paulo%3ENULL%3ESao%20Paulo%3EZona%20Sul%3EVila%20Santa%20Catarina,-23.642354,-46.662085,;,S%C3%A3o%20Paulo,S%C3%A3o%20Paulo,Zona%20Sul,Vila%20Mascote,,,neighborhood,BR%3ESao%20Paulo%3ENULL%3ESao%20Paulo%3EZona%20Sul%3EVila%20Mascote,-23.640097,-46.669327,;,S%C3%A3o%20Paulo,S%C3%A3o%20Paulo,Zona%20Oeste,Barra%20Funda,,,neighborhood,BR%3ESao%20Paulo%3ENULL%3ESao%20Paulo%3EZona%20Oeste%3EBarra%20Funda,-23.532169,-46.645579,;,S%C3%A3o%20Paulo,S%C3%A3o%20Paulo,Zona%20Sul,Cidade%20Ademar,,,neighborhood,BR%3ESao%20Paulo%3ENULL%3ESao%20Paulo%3EZona%20Sul%3ECidade%20Ademar,-23.670956,-46.662085,;,S%C3%A3o%20Paulo,Diadema,,,,,city,BR%3ESao%20Paulo%3ENULL%3EDiadema,-23.687992,-46.62518,&tipos=ponto-comercial_comercial,sala_comercial,imovel-comercial_comercial,andar-loja-corporativa_comercial,predio_comercial,galpao_comercial,garagem_comercial&itl_id=1000072&itl_name=zap_-_botao-cta_buscar_to_zap_resultado-pesquisa")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="__next"]/main/section/div/form/div[2]/div[4]/div[1]/div/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            try:
                link = container.locator('//div/a').get_attribute('href')
            except:
                continue
            print(link)
            with open("data/data_zapimoveis.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            if container.get_by_role('button', name="Mensagem").is_visible():  
                container.get_by_role('button', name="Mensagem").click()
            else:
                continue
            page.wait_for_timeout(3000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            page.get_by_label('Email').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Email').type(EMAIL)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_placeholder("Mensagem (opcional)").click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_placeholder("Mensagem (opcional)").type(mensagem)
            page.wait_for_timeout(2000)
            page.get_by_role('button', name='Enviar mensagem').click()
            page.wait_for_timeout(4000)
            if page.locator('//*[@id="__next"]/div/div[2]/span').is_visible():
                page.locator('//*[@id="__next"]/div/div[2]/span').click()
            else:
                page.locator('//*[@id="__next"]/main/section/div[3]/span').click()
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_zapimoveis.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.4  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

    #2ª pesquisa
        page.goto("https://www.zapimoveis.com.br/aluguel/apartamentos/sp+sao-paulo+zona-oeste+pinheiros/?transacao=aluguel&onde=,São%20Paulo,São%20Paulo,Zona%20Oeste,Pinheiros,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Pinheiros,-23.559397,-46.668759,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Lapa,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Lapa,-23.515253,-46.690828,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Vila%20Romana,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Vila%20Romana,-23.52919,-46.697924,;,São%20Paulo,São%20Paulo,Zona%20Sul,Jabaquara,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Jabaquara,-23.652321,-46.658595,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Vila%20Madalena,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Vila%20Madalena,-23.551437,-46.697566,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Pompeia,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>POMPEIA,-23.532291,-46.685022,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Jardins,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Jardins,-23.559397,-46.668759,;,São%20Paulo,São%20Paulo,Centro,Bela%20Vista,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Centro>Bela%20Vista,-23.555405,-46.645643,;,São%20Paulo,São%20Paulo,Zona%20Sul,Brooklin,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Brooklin,-23.623783,-46.691059,;,São%20Paulo,São%20Paulo,Zona%20Sul,Campo%20Belo,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Campo%20Belo,-23.62203,-46.67202,;,São%20Paulo,São%20Paulo,Zona%20Sul,Vila%20Mariana,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Vila%20Mariana,-23.589702,-46.634638,;,São%20Paulo,São%20Paulo,Zona%20Sul,Itaim%20Bibi,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Itaim%20Bibi,-23.583748,-46.678074,;,São%20Paulo,São%20Paulo,Zona%20Sul,Vila%20Olímpia,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Vila%20Olimpia,-23.598157,-46.68293,;,São%20Paulo,Diadema,,DIADEMA,,,neighborhood,BR>Sao%20Paulo>NULL>Diadema>Barrios>DIADEMA,-23.683827,-46.627097,;,São%20Paulo,São%20Paulo,Zona%20Sul,Cidade%20Ademar,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Cidade%20Ademar,-23.670956,-46.662085,&tipos=apartamento_residencial,studio_residencial,kitnet_residencial,casa_residencial,sobrado_residencial,condominio_residencial,casa-vila_residencial,cobertura_residencial,flat_residencial,loft_residencial&itl_id=1000072&itl_name=zap_-_botao-cta_buscar_to_zap_resultado-pesquisa")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="__next"]/main/section/div/form/div[2]/div[4]/div[1]/div/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/a').get_attribute('href')
            print(link)
            with open("data/data_zapimoveis.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            if container.get_by_role('button', name="Mensagem").is_visible():  
                container.get_by_role('button', name="Mensagem").click()
            else:
                continue
            page.wait_for_timeout(3000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            page.get_by_label('Email').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Email').type(EMAIL)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_placeholder("Mensagem (opcional)").click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_placeholder("Mensagem (opcional)").type(mensagem)
            page.wait_for_timeout(2000)
            page.get_by_role('button', name='Enviar mensagem').click()
            page.wait_for_timeout(4000)
            page.locator('//*[@id="__next"]/div/div[2]/span').click()
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_zapimoveis.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.4  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1


        #3ª pesquisa
        page.goto("https://www.zapimoveis.com.br/aluguel/loja-salao/sp+guaruja/?transacao=aluguel&onde=,São%20Paulo,Guarujá,,,,,city,BR>Sao%20Paulo>NULL>Guaruja,-23.994798,-46.256856,&tipos=ponto-comercial_comercial,imovel-comercial_comercial&itl_id=1000072&itl_name=zap_-_botao-cta_buscar_to_zap_resultado-pesquisa")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="__next"]/main/section/div/form/div[2]/div[4]/div[1]/div/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/a').get_attribute('href')
            print(link)
            with open("data/data_zapimoveis.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            if container.get_by_role('button', name="Mensagem").is_visible():  
                container.get_by_role('button', name="Mensagem").click()
            else:
                continue
            page.wait_for_timeout(3000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            page.get_by_label('Email').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Email').type(EMAIL)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_placeholder("Mensagem (opcional)").click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_placeholder("Mensagem (opcional)").type(mensagem)
            page.wait_for_timeout(2000)
            page.get_by_role('button', name='Enviar mensagem').click()
            page.wait_for_timeout(4000)
            page.locator('//*[@id="__next"]/div/div[2]/span').click()
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_zapimoveis.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

    def viva_real(self, page, NOME, TELEFONE, EMAIL, MENSAGENS):
        #1ª pesquisa
        page.goto("https://www.vivareal.com.br/aluguel/sp/sao-paulo/zona-oeste/pinheiros/#onde=Brasil,São%20Paulo,São%20Paulo,Zona%20Oeste,Pinheiros,,,,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Pinheiros,,,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Lapa,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Lapa,-23.522734,-46.711419,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Vila%20Romana,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Vila%20Romana,-23.52919,-46.697924,;,São%20Paulo,São%20Paulo,Zona%20Sul,Vila%20Santa%20Catarina,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Vila%20Santa%20Catarina,-23.642354,-46.662085,;,São%20Paulo,São%20Paulo,Zona%20Sul,Vila%20Mascote,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Vila%20Mascote,-23.640097,-46.669327,;,São%20Paulo,São%20Paulo,Zona%20Oeste,Barra%20Funda,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Barra%20Funda,-23.522342,-46.661303,;,São%20Paulo,São%20Paulo,Zona%20Sul,Jabaquara,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Jabaquara,-23.636496,-46.645191,;,São%20Paulo,São%20Paulo,Zona%20Sul,Cidade%20Ademar,,,neighborhood,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Sul>Cidade%20Ademar,-23.670794,-46.653034,;,São%20Paulo,Diadema,,,,,city,BR>Sao%20Paulo>NULL>Diadema,-23.687992,-46.62518,&tipos=galpao_comercial,imovel-comercial_comercial,ponto-comercial_comercial,sala_comercial,predio_comercial")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="js-site-main"]/div[2]/div[1]/section/div[2]/div[1]/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/article/a').get_attribute('href')
            print(link)
            with open("data/data_vivareal.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass
            
            page.wait_for_timeout(4000)
            container.get_by_role('button', name="Enviar Mensagem").click()
            page.wait_for_timeout(2000)
            page.get_by_role('button', name="Quero mais informações").click()
            page.wait_for_timeout(2000)
            if page.get_by_label('Nome').is_visible():
                page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_placeholder('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Outras informações').type(mensagem)
            page.wait_for_timeout(2000)
            if page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/div[1]/button').is_visible():
                page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/div[1]/button').click()
            page.wait_for_timeout(2000)

            if page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/button').is_visible():
                page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/button').click()
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_vivareal.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.4  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

        #2ª pesquisa
        page.goto("https://www.vivareal.com.br/aluguel/sp/sao-paulo/zona-oeste/pinheiros/apartamento_residencial/#onde=Brasil,São%20Paulo,São%20Paulo,Zona%20Oeste,Pinheiros,,,,BR>Sao%20Paulo>NULL>Sao%20Paulo>Zona%20Oeste>Pinheiros,,,")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="js-site-main"]/div[2]/div[1]/section/div[2]/div[1]/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/article/a').get_attribute('href')
            with open("data/data_vivareal.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
                file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            container.get_by_role('button', name="Enviar Mensagem").click()
            page.wait_for_timeout(2000)
            page.get_by_role('button', name="Quero mais informações").click()
            page.wait_for_timeout(2000)     
            if page.get_by_label('Nome').is_visible():
                page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_placeholder('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Outras informações').type(mensagem)
            page.wait_for_timeout(2000)
            if page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/div[1]/button').is_visible():
                page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/div[1]/button').click()
            page.wait_for_timeout(2000)

            if page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/button').is_visible():
                page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/button').click()
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_vivareal.txt', "a") as file:
                file.write("\n" + link)
            file.close()

            percent = 0.4  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

        #3ª pesquisa
        page.goto("https://www.vivareal.com.br/aluguel/sp/guaruja/#onde=Brasil,São%20Paulo,Guarujá,,,,,,BR>Sao%20Paulo>NULL>Guaruja,,,&tipos=imovel-comercial_comercial,ponto-comercial_comercial")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="js-site-main"]/div[2]/div[1]/section/div[2]/div[1]/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/article/a').get_attribute('href')
            with open("data/data_vivareal.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
                file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass
            container.get_by_role('button', name="Enviar Mensagem").click()
            page.wait_for_timeout(2000)
            page.get_by_role('button', name="Quero mais informações").click()
            page.wait_for_timeout(2000)     
            if page.get_by_label('Nome').is_visible():
                page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_placeholder('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Outras informações').type(mensagem)
            page.wait_for_timeout(2000)
            if page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/div[1]/button').is_visible():
                page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/div[1]/button').click()
            page.wait_for_timeout(2000)

            if page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/button').is_visible():
                page.locator('//*[@id="js-site-main"]/div[2]/div[2]/div/div/section/button').click()
            page.wait_for_timeout(2000)
            
            #grava o link que pegou do anúncio no txt
            with open('data/data_vivareal.txt', "a") as file:
                file.write(link + "\n")
            file.close()

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

    def imovel_web(self, page, NOME, TELEFONE, EMAIL, MENSAGENS):
        #1ª pesquisa
        page.goto("https://www.imovelweb.com.br/comerciais-aluguel-diadema-sp-pinheiros-sao-paulo-lapa-sao-paulo-vila-romana-sao-paulo-vila-santa-catarina-sao-paulo-vila-mascote-barra-funda-sao-paulo-jabaquara-sao-paulo-cidade-ademar.html")
        page.wait_for_timeout(3000)
        page.evaluate('window.scrollBy(0, 50)')
        page.wait_for_timeout(2000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div[1]').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/div/div[2]/div[1]/div[1]/h3/a').get_attribute('href')
            print(link)
            with open("data/data_imovelweb.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.locator('//*[@id="contactFormSubmit"]').click()
            page.wait_for_timeout(2000)
            while True:
                if page.locator('dialog').locator('//*[@id="modalButtonClose"]').is_visible():
                    page.locator('dialog').locator('//*[@id="modalButtonClose"]').click()
                    page.wait_for_timeout(2000)
                else:
                    break
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_imovelweb.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.4  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

        #2ª pesquisa
        page.goto("https://www.imovelweb.com.br/apartamentos-aluguel-diadema-sp-pinheiros-sao-paulo-vila-madalena-sao-paulo-pompeia-sao-paulo-jardins-sao-paulo-bela-vista-sao-paulo-brooklin-campo-belo-sao-paulo-vila-mariana-sao-paulo-itaim-bibi-vila-olimpia-sao-paulo-lapa-sao-paulo-vila-romana-sao-paulo-jabaquara-sao-paulo-cidade-ademar.html")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/div/div[2]/div[1]/div[1]/h3/a').get_attribute('href')
            print(link)
            with open("data/data_imovelweb.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.locator('//*[@id="contactFormSubmit"]').click()
            page.wait_for_timeout(2000)
            while True:
                if page.locator('dialog').locator('//*[@id="modalButtonClose"]').is_visible():
                    page.locator('dialog').locator('//*[@id="modalButtonClose"]').click()
                    page.wait_for_timeout(2000)
                else:
                    break
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_imovelweb.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

        #3ª pesquisa
        page.goto("https://www.imovelweb.com.br/casas-aluguel-diadema-sp-pinheiros-sao-paulo-vila-madalena-sao-paulo-pompeia-sao-paulo-jardins-sao-paulo-bela-vista-sao-paulo-brooklin-campo-belo-sao-paulo-vila-mariana-sao-paulo-itaim-bibi-vila-olimpia-sao-paulo-lapa-sao-paulo-vila-romana-sao-paulo-jabaquara-sao-paulo-cidade-ademar.html")    
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/div/div[2]/div[1]/div[1]/h3/a').get_attribute('href')
            print(link)
            with open("data/data_imovelweb.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.locator('//*[@id="contactFormSubmit"]').click()
            page.wait_for_timeout(2000)
            while True:
                if page.locator('dialog').locator('//*[@id="modalButtonClose"]').is_visible():
                    page.locator('dialog').locator('//*[@id="modalButtonClose"]').click()
                    page.wait_for_timeout(2000)
                else:
                    break
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_imovelweb.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

        #4ª pesquisa
        page.goto("https://www.imovelweb.com.br/comerciais-aluguel-guaruja-sp.html")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div').all()
        n = 0
        for container in lista_imoveis:
            #pega o link e verifica se já foi enviado mensagem
            link = container.locator('//div/div/div[2]/div[1]/div[1]/h3/a').get_attribute('href')
            print(link)
            with open("data/data_imovelweb.txt", 'r') as file:
                lista = [line.strip() for line in file.readlines()]
                for l in lista:
                    if l == link:
                        ctn = 'sim'
                        break
                    else:
                        ctn = 'nao'               
            file.close()

            #se já tiver enviado a mensagem continua pro próxmo anúncio, se não o código continua
            if ctn == 'sim':
                continue
            else:
                pass

            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.locator('//*[@id="contactFormSubmit"]').click()
            page.wait_for_timeout(2000)
            while True:
                if page.locator('dialog').locator('//*[@id="modalButtonClose"]').is_visible():
                    page.locator('dialog').locator('//*[@id="modalButtonClose"]').click()
                    page.wait_for_timeout(2000)
                else:
                    break
            page.wait_for_timeout(2000)

            #grava o link que pegou do anúncio no txt
            with open('data/data_imovelweb.txt', "a") as file:
                file.write("\n"+link)
            file.close()

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break
            else:
                n+=1

    def casa_mineira(self, page, NOME, TELEFONE, EMAIL, MENSAGENS):
        #1ª pesquisa
        page.goto("https://www.casamineira.com.br/aluguel/comercial/diadema_sp+barra-funda_sao-paulo_sp+cidade-ademar_sao-paulo_sp+jabaquara_sao-paulo_sp+lapa_sao-paulo_sp+pinheiros_sao-paulo_sp+vila-mascote_sao-paulo_sp+vila-romana_sao-paulo_sp")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div').all()
        for n, container in enumerate(lista_imoveis):
            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.locator('//*[@id="contactFormSubmit"]').click()
            page.wait_for_timeout(2000)
            while True:
                if page.locator('dialog').locator('//*[@id="modalButtonClose"]').is_visible():
                    page.locator('dialog').locator('//*[@id="modalButtonClose"]').click()
                    page.wait_for_timeout(2000)
                else:
                    break
            page.wait_for_timeout(2000)

            percent = 0.4  * int(self.num_perguntas.text)
            if n == int(percent):
                break

        #2ª pesquisa
        page.goto("https://www.casamineira.com.br/aluguel/casa/diadema_sp+bela-vista_sao-paulo_sp+brooklin_sao-paulo_sp+campo-belo_sao-paulo_sp+cidade-ademar_sao-paulo_sp+itaim-bibi_sao-paulo_sp+jabaquara_sao-paulo_sp+jardins_sao-paulo_sp+lapa_sao-paulo_sp+pinheiros_sao-paulo_sp+pompeia_sao-paulo_sp+vila-madalena_sao-paulo_sp+vila-mariana_sao-paulo_sp+vila-olimpia_sao-paulo_sp+vila-romana_sao-paulo_sp")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div').all()
        for n, container in enumerate(lista_imoveis):
            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.locator('//*[@id="contactFormSubmit"]').click()
            page.wait_for_timeout(2000)
            while True:
                if page.locator('dialog').locator('//*[@id="modalButtonClose"]').is_visible():
                    page.locator('dialog').locator('//*[@id="modalButtonClose"]').click()
                    page.wait_for_timeout(2000)
                else:
                    break
            page.wait_for_timeout(2000)

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break

        #3ª pesquisa
        page.goto("https://www.casamineira.com.br/aluguel/apartamento/diadema_sp+bela-vista_sao-paulo_sp+brooklin_sao-paulo_sp+campo-belo_sao-paulo_sp+cidade-ademar_sao-paulo_sp+itaim-bibi_sao-paulo_sp+jabaquara_sao-paulo_sp+jardins_sao-paulo_sp+lapa_sao-paulo_sp+pinheiros_sao-paulo_sp+pompeia_sao-paulo_sp+vila-madalena_sao-paulo_sp+vila-mariana_sao-paulo_sp+vila-olimpia_sao-paulo_sp+vila-romana_sao-paulo_sp")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div').all()
        for n, container in enumerate(lista_imoveis):
            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(2000)
            page.get_by_label('E-mail').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(2000)
            page.get_by_label('Nome').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(2000)
            page.get_by_label('Telefone').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(2000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.locator('//*[@id="contactFormSubmit"]').click()
            page.wait_for_timeout(2000)
            while True:
                if page.locator('dialog').locator('//*[@id="modalButtonClose"]').is_visible():
                    page.locator('dialog').locator('//*[@id="modalButtonClose"]').click()
                    page.wait_for_timeout(2000)
                else:
                    break
            page.wait_for_timeout(2000)

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break

        #4ª pesquisa
        page.goto("https://www.casamineira.com.br/aluguel/comercial/guaruja_sp")
        page.wait_for_timeout(3000)
        lista_imoveis = page.locator('//*[@id="root"]/div[2]/div/div/div[2]/div[2]/div[2]/div').all()
        for n, container in enumerate(lista_imoveis):
            container.get_by_role('button', name="Contatar").click()
            page.wait_for_timeout(3000)
            page.get_by_label('E-mail').type(EMAIL)
            page.wait_for_timeout(3000)
            page.get_by_label('Nome').type(NOME)
            page.wait_for_timeout(3000)
            page.get_by_label('Telefone').type(TELEFONE)
            page.wait_for_timeout(3000)
            mensagem = random.choice(MENSAGENS)
            page.get_by_label('Mensagem').click()
            page.keyboard.press('Control+A')
            page.keyboard.press('Backspace')
            page.get_by_label('Mensagem').type(mensagem)
            page.get_by_role('button', name="Contatar").click()

            percent = 0.2  * int(self.num_perguntas.text)
            if n == int(percent):
                break

    def start_process(self):
        if self.num_perguntas.text == '':
            self.showMessage('Campo Vazio','O Campo nº de mesagens está vazio')
        else:
            Thread(target=self.inicia_busca).start()
    
    def showMessage(self, title, message):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text=message, size_hint_y=None, height=50))
        close_button = Button(text="Fechar", size_hint_y=None, height = 50)
        content.add_widget(close_button)
        popup = Popup(title= title, content = content, size_hint=(None, None), size=(300,200))
        close_button.bind(on_press=popup.dismiss)
        popup.open()

    def inicia_busca(self):
        with sync_playwright() as p:
            
            self.update_text('O sistema Pulo do Gato Absoluta está sendo iniciado...')   
            #abre o navegador e passa o state
            browser = p.firefox.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()

            try:
                self.zap_imoveis(page, self.NOME, self.TELEFONE, self.EMAIL, self.MENSAGENS)
                self.update_text('Site Zap Imóveis concluído\n25% concluído')
            except:
                self.update_text('Site Zap Imóveis concluído\n25% concluído')
            
            try:
                self.viva_real(page, self.NOME, self.TELEFONE, self.EMAIL, self.MENSAGENS)
                self.update_text('Site Viva Real concluído\n50% concluído') 
            except:
                self.update_text('Site Viva Real concluído\n50% concluído') 
            
            try:
                self.imovel_web(page, self.NOME, self.TELEFONE, self.EMAIL, self.MENSAGENS)
                self.update_text('Site Imóvel Web concluído\n75% concluído')
            except:
                self.update_text('Site Imóvel Web concluído\n75% concluído')
            
            try:
                self.casa_mineira(page, self.NOME, self.TELEFONE, self.EMAIL, self.MENSAGENS)
                self.update_text('Site Casa Mineira concluído\n100% concluído')
            except:
                self.update_text('Site Casa Mineira concluído\n100% concluído')
                      
            self.update_text('Encerrando Navegador')
            context.close()
            browser.close()
            self.update_text('Sistema Finalizado com sucesso!') 

    def update_text(self, message):
        Clock.schedule_once(lambda dt: setattr(self.output_text, 'text', self.output_text.text + f'{message}\n'))

GUI = Builder.load_file("main.kv")

class PulodoGatoAbsoluta(App):
    def build(self):
        Window.set_icon('resources/icon.ico')
        Window.set_title('Sistema Pulo do Gato Absoluta')
        return GUI
    
if __name__ == '__main__':
    PulodoGatoAbsoluta().run()