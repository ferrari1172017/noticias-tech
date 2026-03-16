import urllib.request
import json
import datetime

def fetch_top_stories():
    url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    response = urllib.request.urlopen(req)
    data = json.loads(response.read().decode('utf-8'))
    return data[:15]

def fetch_story_details(story_id):
    url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    response = urllib.request.urlopen(req)
    return json.loads(response.read().decode('utf-8'))

def generate_html(stories):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    html = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Noticias Tech Top 15 - Actualizado Diariamente</title>
        <style>
            body {{ font-family: Arial, sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 20px; background-color: #f4f4f9; }}
            h1 {{ color: #333; text-align: center; }}
            .story {{ background: white; margin: 15px 0; padding: 15px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            .story a {{ color: #0066cc; text-decoration: none; font-weight: bold; font-size: 1.1em; }}
            .story a:hover {{ text-decoration: underline; }}
            .meta {{ color: #777; font-size: 0.9em; margin-top: 5px; }}
            .adsense-placeholder {{ background-color: #e0ffe0; border: 2px dashed #4caf50; padding: 20px; text-align: center; color: #2e7d32; font-weight: bold; margin: 20px 0; }}
            .footer {{ text-align: center; margin-top: 30px; font-size: 0.8em; color: #555; }}
        </style>
    </head>
    <body>
        <h1>🔥 Top 15 Noticias de Tecnología y Negocios</h1>
        <p style="text-align:center;">Última actualización automática: {now}</p>

        <div class="adsense-placeholder">
            [Espacio reservado para Banner Publicitario - Aquí irá tu código de Google AdSense $$$]
        </div>

        <div id="noticias">
    """

    for i, story in enumerate(stories, 1):
        title = story.get('title', 'Sin título')
        url = story.get('url', f"https://news.ycombinator.com/item?id={story.get('id')}")
        score = story.get('score', 0)
        by = story.get('by', 'anónimo')
        
        html += f"""
            <div class="story">
                <a href="{url}" target="_blank">{i}. {title}</a>
                <div class="meta">Puntos: {score} | Autor: {by}</div>
            </div>
        """

    html += """
        </div>

        <div class="adsense-placeholder">
            [Espacio reservado para Banner Publicitario - Otro espacio para monetizar]
        </div>

        <div class="footer">
            Generado automáticamente en piloto automático. 
        </div>
    </body>
    </html>
    """
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)

if __name__ == "__main__":
    print("Obteniendo noticias...")
    top_ids = fetch_top_stories()
    stories = []
    for story_id in top_ids:
        details = fetch_story_details(story_id)
        if details:
            stories.append(details)
    print("Generando index.html...")
    generate_html(stories)
    print("¡Éxito! Archivo index.html creado.")
