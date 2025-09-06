import json

def setup_driver():
    options = Options()
    # options.add_argument("--headless")  # desabilite isso para ver o navegador
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    
    driver = webdriver.Chrome(options=options)
    return driver

def selecionar_top5(lista1, lista2):
    # Junta os resultados e remove duplicados pelo link do produto
    todos = {p['link']: p for p in (lista1 + lista2)}.values()

    # Converte preço para float (se não conseguir, joga infinito para ir pro final)
    def extrair_preco(produto):
        try:
            return float(
                produto["preco"]
                .replace("R$", "")
                .replace(".", "")
                .replace(",", ".")
                .strip()
            )
        except:
            return float("inf")

    # Ordena pelo menor preço
    ordenados = sorted(todos, key=extrair_preco)

    # Retorna só os 5 primeiros
    return ordenados[:5]


def salvar_json(dados, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
