from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        try:
            page.goto('https://www.vivareal.com.br/venda/sp/sao-paulo/')

            # Espere por um elemento dentro do último anúncio, por exemplo
            #page.wait_for_selector('.property-card__container--last')
            page.wait_for_timeout(4000)

            # Coleta os links dos 4 primeiros anúncios
            links = page.query_selector_all('.js-card-selector .property-card__content-link')
            for link in links:
                print(link.get_attribute('href'))

        except Exception as e:
            print(f"Ocorreu um erro: {str(e)}")

        finally:
            browser.close()

if __name__ == "__main__":
    main()

