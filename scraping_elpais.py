import requests
from bs4 import BeautifulSoup

# URL del sitio que quieres scrapear
URL = 'https://elpais.com/'

# Es una buena práctica simular un navegador (User-Agent) para evitar ser bloqueado
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# 1. Obtener el contenido HTML de la página
try:
    print(f"Accediendo a {URL}...")
    response = requests.get(URL, headers=HEADERS, timeout=10)
    response.raise_for_status() # Lanza un error para códigos de estado HTTP incorrectos
    print("Conexión exitosa.")
except requests.exceptions.RequestException as e:
    print(f"Error al acceder a la URL: {e}")
    exit()

# 2. Analizar el contenido con BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# 3. Encontrar y extraer los titulares.
# --- ¡La parte crucial! ---
# Basado en la inspección común de sitios de noticias, buscamos etiquetas de título (h2, h3)
# que probablemente estén dentro de la estructura de un artículo (que podría ser un div o section).
# ESTE SELECTOR DEBE VERIFICARSE MANUALMENTE
# Ejemplo de selectores comunes para titulares: 'h1 a', 'h2 a', 'h3 a'
titulares_html = soup.find_all(['h2', 'h3'])

titulares_encontrados = []
for titular_tag in titulares_html:
    # Filtramos para asegurarnos de que el texto no esté vacío y no sea solo un salto de línea
    texto = titular_tag.text.strip()
    if texto and len(texto) > 10:
        titulares_encontrados.append(texto)

# 4. Mostrar los resultados
print("\n--- Titulares Potenciales de El País ---")

if titulares_encontrados:
    # Usamos un set para eliminar duplicados si un titular aparece en múltiples tags
    titulares_unicos = sorted(list(set(titulares_encontrados)))
    
    for i, titular in enumerate(titulares_unicos, 1):
        print(f"{i}. {titular}")
else:
    print("No se pudieron encontrar titulares con los selectores definidos. Es posible que el selector haya cambiado o que el contenido se cargue con JavaScript.")
    
print("----------------------------------------")