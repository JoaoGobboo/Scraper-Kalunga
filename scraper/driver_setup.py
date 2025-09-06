from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver():
    options = Options()
    options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    # options.add_argument("--headless")  # descomente se quiser rodar sem abrir a janela

    # Força baixar a versão correta do ChromeDriver
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager(chrome_type="brave").install()),
        options=options
    )
    return driver
