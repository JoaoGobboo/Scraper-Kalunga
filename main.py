from scraper.driver_setup import setup_driver
from scraper.busca_produtos import buscar_produtos
from scraper.detalhes_produto import coletar_detalhes
from scraper.utils import selecionar_top5, salvar_json
from scraper.utils import selecionar_top5, salvar_json

def main():
    driver = setup_driver()
    
    termo = "notebook"
    resultados1 = buscar_produtos(driver, termo)
    resultados2 = buscar_produtos(driver, termo, filtro="melhor-avaliados")

    top5 = selecionar_top5(resultados1, resultados2)

    detalhados = [coletar_detalhes(driver, p) for p in top5]

    salvar_json(detalhados, "data/produtos_rankeados.json")

    driver.quit()

if __name__ == "__main__":
    main()
