import aiohttp

async def ask_ai(model, prompt, stream, temperature):
    try:
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": stream,
            "options": {
                "temperature": temperature
            }
        }

        async with aiohttp.ClientSession() as session:
            async with session.post("http://localhost:11434/api/generate", json=payload) as response:

                if response.status == 200:
                    data = await response.json()
                    return data.get("response", "").strip()
                else:
                    return f"Une erreur s'est produite pendant le traitement de votre demande: erreur {response.status}"
    except Exception as e:
        return f"Erreur: {str(e)}"