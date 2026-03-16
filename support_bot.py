import ollama

# Lit le contenu de la FAQ / doc produit
def load_knowledge_base(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Aucune documentation produit n'a été fournie."

KB_PATH = "product_faq.txt"
DEFAULT_MODEL = "llama3"  # essayer"llama3.2" ou "tinyllama" si c'est lent

SYSTEM_PROMPT = """Tu es un assistant de support utilisateur pour une application.
Réponds en français, de manière claire, concise et professionnelle.
Si tu ne sais pas répondre à partir des informations fournies, dis-le honnêtement."""

def ask_ollama_stream(question: str, model: str = DEFAULT_MODEL) -> None:
    knowledge_base = load_knowledge_base(KB_PATH)
    prompt = f"""{SYSTEM_PROMPT}

Voici la documentation produit :

\"\"\" 
{knowledge_base}
\"\"\"

Question de l'utilisateur :
{question}
"""

    print("Bot    : ", end="", flush=True)
    try:
        stream = ollama.chat(
            model=model,
            messages=[
                {"role": "system", "content": "Tu es un assistant utile de support client."},
                {"role": "user", "content": prompt},
            ],
            stream=True,
        )
        for chunk in stream:
            content = chunk.get("message", {}).get("content", "")
            if content:
                print(content, end="", flush=True)
        print("\n")
    except Exception as e:
        print("\n")
        print(
            "Bot    : Je n'arrive pas à obtenir une réponse d'Ollama pour le moment.\n"
            f"Erreur : {type(e).__name__}: {e}\n"
            "Astuce: la 1ère réponse peut prendre 30-120s (chargement du modèle). "
            f"Si c'est trop lent, essaie de remplacer DEFAULT_MODEL par 'llama3.2' ou 'tinyllama'.\n"
        )

def main():
    print("Chatbot de support utilisateur (Ollama local).")
    print("Tape 'quit' ou 'exit' pour quitter.\n")

    while True:
        user_input = input("Utilisateur: ").strip()
        if user_input.lower() in {"quit", "exit"}:
            break

        ask_ollama_stream(user_input)

if __name__ == "__main__":
    main()