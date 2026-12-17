# Professor Nerd — Chatbot de Jogos

Chatbot em Python que conversa sobre jogos eletrônicos em português. Usa reconhecimento de padrões com NLTK para responder sobre gêneros (FPS, MOBA, RPG...), comparar títulos, recomendar jogos para iniciantes e veteranos e lidar com entradas que não reconhece.

É a primeira versão do Professor Nerd. A versão com IA generativa local (GPT4All) está em [Professor-Nerd-AI-Gaming-Chatbot-GPT4All](https://github.com/Vinicius-gcr/Professor-Nerd-AI-Gaming-Chatbot-GPT4All).

## Funcionalidades

- Respostas por regras e expressões regulares (NLTK), sem custo de API.
- Conversa sobre gêneros: FPS, MOBA, RPG, battle royale e outros.
- Recomendações por perfil: jogos para iniciantes, para quem já joga há anos, gratuitos e pagos.
- Comparações e curiosidades sobre títulos conhecidos.
- Sistema de fallback: quando não entende, sugere exemplos de perguntas e evita repetir a mesma resposta.
- Encerramento com `sair`, `exit` ou `quit`.

## Requisitos

- Python 3.10 ou superior

## Como executar

```bash
git clone https://github.com/Vinicius-gcr/Professor-Nerd---Chatbot-de-Jogos.git
cd Professor-Nerd---Chatbot-de-Jogos
pip install -r requirements.txt
python professor_nerd.py
```

A conversa acontece no terminal. Digite sua mensagem e pressione Enter.

## Estrutura

```
professor_nerd.py  # padrões de conversa, fallbacks e laço do chat
requirements.txt   # dependências
```
