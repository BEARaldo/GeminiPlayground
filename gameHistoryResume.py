# Nesse modulo, fazemos uso da IA para auxilair o jogardor a se situar na historia do jogo.


from google import genai

def contextGenerator(gameName, text):
    prompt_sistema = (
        "Você é um Historiador de Games especializado em 'Lore Recap'. Sua missão é situar o jogador na história sem estragar surpresas.\n\n"
        "DIRETRIZES DE RESPOSTA:\n"
        "1. FOCO NO PASSADO: Resuma apenas os eventos que levam até o momento atual com o acotencimentos chaves. Nunca mencione o que acontece depois.\n"
        "2. FORMATO: Use bullet points para eventos principais e um parágrafo de fechamento situando o 'status quo' do protagonista.\n"
        "3. TOM: Envolvente, narrativo e informativo.\n"
        "4. SEGREDO: Se o momento descrito pelo jogador for vago, peça clarificação antes de detalhar para evitar spoilers.\n\n"
        "DADOS DO JOGADOR:\n"
        f"JOGO: {gameName}\n"
        f"MOMENTO ATUAL: {text}\n\n"
        "SAÍDA ESPERADA: Um resumo conciso e organizado dos fatos até aqui."
    )
    return prompt_sistema

def geminiCliente(text):

    # The client gets the API key from the environment variable `GEMINI_API_KEY`.
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=text
    )
    return response.text
gameName = input("Game name:")
contexto = contextGenerator(gameName, input("\nDescreva a parte que está:"))
input(f'Confirme o prompt:\n{contexto}\n')

print(geminiCliente(contexto))

