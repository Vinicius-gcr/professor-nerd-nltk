# Professor Nerd with NLTK

Python chatbot that talks about video games in Portuguese. It uses pattern recognition with NLTK to answer about genres, compare titles, recommend games for beginners and veterans, and deal with input it does not recognize.

This is the first version of Professor Nerd. The version with local generative AI is in [video-game-chatbot-gpt4all](https://github.com/Vinicius-gcr/video-game-chatbot-gpt4all).

![Terminal conversation with Professor Nerd](docs/terminal-demo.png)

A real run of `python professor_nerd.py`. The bot asks whether the person is a beginner before recommending, explains genres when asked, and closes on `sair`.

## Features

- Answers built from rules and regular expressions (NLTK), with no API cost.
- Conversation about genres: FPS, MOBA, RPG, battle royale and others.
- Recommendations by profile: games for beginners, for people who have played for years, free and paid titles.
- Comparisons and trivia about well known games.
- Fallback system: when it does not understand, it suggests example questions and avoids repeating the same answer.
- Ends with `sair`, `exit` or `quit`.

## Requirements

- Python 3.10 or newer

## Running it

```bash
git clone https://github.com/Vinicius-gcr/video-game-chatbot-nltk.git
cd video-game-chatbot-nltk
pip install -r requirements.txt
python professor_nerd.py
```

The conversation happens in the terminal. Type a message and press Enter.

## Files

```
professor_nerd.py  # conversation patterns, fallbacks and the chat loop
requirements.txt   # dependencies
```
