# Chatbot support utilisateur (Python + Ollama local)

Petit chatbot en ligne de commande pour répondre à des questions de support utilisateur à partir d'une FAQ (`product_faq.txt`), en utilisant Ollama en local.

## Prérequis

- Python 3.9+ recommandé
- [Ollama](https://ollama.com) installé

## Installation

1) Installer un modèle (exemples) :

```bash
ollama pull llama3
# ou (plus léger / souvent plus rapide)
ollama pull llama3.2
ollama pull tinyllama
```

2) Installer la dépendance Python :

```bash
pip install ollama
```

## Fichiers

- `support_bot.py` : le chatbot (terminal)
- `product_faq.txt` : la base de connaissances (questions/réponses)

## Utilisation

Depuis le dossier du projet :

```bash
cd /Users/ines/Desktop/chatbot
python support_bot.py
```

Ensuite, pose tes questions dans le terminal. Tape `exit` ou `quit` pour quitter.

## Personnaliser la FAQ

Édite `product_faq.txt` et ajoute des blocs :

```text
Q: Ma question ?
R: La réponse.
```

Le script relit `product_faq.txt` à chaque question, donc tu peux modifier la FAQ pendant que le bot tourne.

## Choisir un modèle plus rapide

Si la génération est lente, ouvre `support_bot.py` et change :

- `DEFAULT_MODEL = "llama3.2"` (souvent un bon compromis)
- ou `DEFAULT_MODEL = "tinyllama"` (très rapide, qualité plus faible)

## Dépannage

- **Ça semble bloqué / rien ne s'affiche** :
  - La 1ère réponse peut prendre 30–120s (chargement du modèle).
  - Essaie `DEFAULT_MODEL = "llama3.2"` ou `tinyllama`.

- **Ollama ne répond pas** :
  - Vérifie que le service Ollama est lancé.
  - Test rapide :

```bash
curl http://localhost:11434/api/tags
```

- **Le bot “invente” des réponses** :
  - Ajoute plus d’infos dans `product_faq.txt`.
  - Reformule les Q/R pour être plus explicites (menus, étapes exactes, messages d'erreur).

