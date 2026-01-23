''' Dont possuo uso do gemini flash image
from google import genai
from google.genai import types
from PIL import Image



client = genai.Client()

def albumArtGen(text):
    prompt = ("Me gere um art album para a musica:\n"+text)
    response = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=[prompt],
    )

    for part in response.parts:
        if part.text is not None:
            print(part.text)
        elif part.inline_data is not None:
            image = part.as_image()
            image.save("generated_image.png")

text = albumArtGen(input("teste do gemini:"))
# print (text)
'''

# pollinations api key = VAI ATRAS DE UMA

import requests
# Gemini dicionario para o prompt
# --- O "Dicionário Tradutor" ---
# Mapeia a escolha simples do usuário para instruções visuais ricas em inglês.

visual_prompts = {
    "animado": "vibrant colors, dynamic composition, energetic, joyful atmosphere, euphoria, bright lighting, movement lines, pop art style",
    "melancolico": "muted tones, desaturated colors, monochrome, rainy atmosphere, somber, emotional, lonely figure, cinematic lighting, film grain",
    "calmo": "dreamy, pastel colors, soft light, ethereal, minimalist, peaceful landscape, gentle nature, smooth textures, serene",
    "pesado": "dark fantasy cover, gothic style, high contrast, aggressive, chaotic, red and black palette, gritty texture, intense",
    "psicodelico": "neon colors, surrealism, swirling patterns, abstract, hallucination, mind-bending, intricate details, visionary art",
    "romantico": "warm lighting, soft focus, shades of pink and purple, dreamy, affectionate, beautiful, elegant tones"
}
###


apiKey = "Bearer whoknows"
# url = f"https://pollinations.ai/p/{prompt}"
#
# response = requests.get(url)
# nomeMusica='Evolution'
# nomeArtista='symphony x'
# sensacao='melancolico'
nomeMusica= input("nome do musica: ")
nomeArtista= input("\nnome do artista: ")
sensacao = input(f"\nsensacao: escreva uma das chaves:\n{(lambda d: '\n'.join([f"{k}: {v}" for k, v in d.items()]))(visual_prompts)}\nSua escolha: ")
                 # {(lambda x: '\n'.join(x))(visual_prompts)}\n\nEscolha: ")
keywords_visuais = visual_prompts.get(sensacao, "atmospheric, expressive art style")
prompt = f"Album cover art, conceptual art inspired by '{nomeMusica}' by '{nomeArtista}'. {keywords_visuais}. Highly detailed, epic composition, stunning visuals. clean art, textless, no typography"
image_url= f"https://gen.pollinations.ai/image/{prompt}?model=nanobanana"

input(f"\nPrompt enviado para API:\n{prompt}")

response = requests.get(image_url,
            headers={
              "Authorization": apiKey
            }
)
with open("image2.jpg", "wb") as f:
    print(response.content, response)
    f.write(response.content)
