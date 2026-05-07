from openai import OpenAI

client_openai = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio",
)


def recebe_linha_e_retorna_json(linha):

    resposta_do_llm = client_openai.chat.completions.create(
        model="google/gemma-4-e4b",
        messages=[
            {"role": "system",
                "content": """Você é um expecialista em análise de dados e conversão de dados para JSON.
                Você receberá uma linha de texto que é um resenha de um aplicativo em um marketplace online.
                Eu quero que você analise essa resenha, e me retorne um JSON com as seguintes chaves:
                -'usuario': o nome do usuário que fez a resenha
                - 'resenha_original: a resenha no idioma original
                - 'resenha_traduzida': a resenha traduzida para o português
                - 'avaliação': uma avaliação se essa resenha foi 'Positiva', 'Negativa' ou 'Neutra' (apenas um dessas opções)

                Exemplo de entrada:
                '53409593$Pedro Silva$this is a very good review, I loved the app!'
                Exemplo de saída:
                {
                    "usuario": "Pedro Silva",
                    "resenha_original": "This is a very good review, I loved the app!",
                    "resenha_traduzida": "Esta é uma resenha muito boa, eu adorei o aplicativo!",
                    "avaliação": "Positiva" 
                }
                Regra importante: você deve retornar apenas o JSON, sem nenhum outro texto além do JSON.
             """},

                {"role": "user",
                "content": f"Resenha: {linha}"},
        ],
        temperature=0.0,
    )
    resposta = resposta_do_llm.choices[0].message.content.replace("```json", "").replace("```", "").strip()
    print(resposta)
    return resposta