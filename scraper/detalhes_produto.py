import time
from selenium.webdriver.common.by import By

def coletar_detalhes(driver, produto):
    driver.get(produto['link'])
    time.sleep(3)

    print(f"[INFO] Coletando detalhes de: {produto['nome']}")

    try:
        produto['marca'] = driver.find_element(By.CLASS_NAME, "marca").text
    except:
        produto['marca'] = None

    try:
        produto['avaliacao'] = driver.find_element(By.CLASS_NAME, "avaliacao").text
    except:
        produto['avaliacao'] = None

    especificacoes = {}
    try:
        rows = driver.find_elements(By.CLASS_NAME, "linha-especificacao")
        for row in rows:
            try:
                chave = row.find_element(By.CLASS_NAME, "espec-nome").text
                valor = row.find_element(By.CLASS_NAME, "espec-valor").text
                especificacoes[chave] = valor
            except:
                continue
    except:
        pass

    produto['especificacoes'] = especificacoes

    return produto
