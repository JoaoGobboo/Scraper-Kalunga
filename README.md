# Scraper Kalunga

Este projeto é um scraper simples feito em Python usando Selenium para coletar informações de produtos no site da Kalunga, com foco em buscas por notebooks.

---

## Funcionalidades

- Busca produtos na Kalunga por um termo específico (ex: "notebook").
- Navega automaticamente pelas primeiras 3 páginas de resultados.
- Extrai nome do produto, preço e link para o produto.
- Salva os resultados em um arquivo JSON.

---

## Pré-requisitos

- Python 3.7+
- [Google Chrome](https://www.google.com/chrome/) (ou outro navegador compatível com Selenium)
- [ChromeDriver](https://chromedriver.chromium.org/downloads) compatível com sua versão do Chrome
- Instalar dependências Python:

```bash
pip install selenium
```