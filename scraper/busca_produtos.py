import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

def buscar_produtos(driver, termo_busca, filtro=None):
    url_base = f"https://www.kalunga.com.br/busca/{termo_busca}"
    driver.get(url_base)
    time.sleep(3)

    produtos = []
    pagina_atual = 1

    for _ in range(3):  # Navegar nas primeiras 3 páginas
        print(f"[INFO] Página {pagina_atual} sendo processada...")

        # Seleciona as divs que contêm cada produto
        cards = driver.find_elements(
            By.CSS_SELECTOR,
            "div.col-12.col-sm-8.col-md-12.px-1.px-sm-3.d-flex.flex-column.justify-content-between"
        )
        print(f"[DEBUG] Encontrados {len(cards)} produtos na página {pagina_atual}")

        for idx, card in enumerate(cards, start=1):
            try:
                # Nome do produto
                nome = card.find_element(
                    By.CSS_SELECTOR,
                    "a.blocoproduto__link > h2.blocoproduto__title"
                ).text.strip()

                # Link do produto
                link = card.find_element(
                    By.CSS_SELECTOR,
                    "a.blocoproduto__link"
                ).get_attribute("href")

                # Preço do produto (nem sempre existe)
                try:
                    preco = card.find_element(
                        By.CSS_SELECTOR,
                        "span.blocoproduto__text.blocoproduto__text--bold.blocoproduto__price"
                    ).text.strip()
                except NoSuchElementException:
                    preco = "Indisponível"

                print(f"[DEBUG] Produto {idx}: Nome='{nome}', Preço='{preco}', Link='{link}'")

                produtos.append({
                    "nome": nome,
                    "preco": preco,
                    "link": link
                })

            except Exception as e:
                print(f"[ERRO] Erro ao processar item: {e}")
                continue

        # Paginação — Clica na próxima página pelo atributo data-page
        proxima_pagina = pagina_atual + 1
        try:
            botao_proxima = driver.find_element(
                By.CSS_SELECTOR,
                f'a.page-link.text-dark[onclick="ObterProdutosPorPaginaBusca(this)"][data-page="{proxima_pagina}"]'
            )
            botao_proxima.click()
            time.sleep(3)
            pagina_atual = proxima_pagina
        except NoSuchElementException:
            print("[INFO] Última página ou botão da próxima página não encontrado.")
            break

    print(f"[INFO] Total de produtos coletados: {len(produtos)}")
    return produtos
