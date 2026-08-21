import nltk
from nltk.chat.util import Chat, reflections
import random

reflexoes_pt = {
    "eu": "você",
    "meu": "seu",
    "minha": "sua",
    "sou": "é",
    "estou": "está",
    "vou": "vai",
    "você": "eu",
    "seu": "meu",
    "sua": "minha",
}

pares = [
   
    (r".*(oi|olá|ola|opa|eai|fala|hey).*", [
        "Fala! Sou o Professor Nerd. Sobre o que quer falar hoje?",
    ]),

    (r".*(o que você faz|pra que serve|o que você pode fazer|o que você sabe|me ajuda com o que|como você pode me ajudar).*", [
        "Sou especialista em jogos! Explico gêneros, comparo títulos e faço as melhores recomendações! Por onde quer começar?",
    ]),

    (r".*(me recomenda|me indica|recomende|me recomende|que jogo|sugestão|recomendações|recomendação|qual jogo jogar).*", [
        "Beleza, mas pra indicar algo mais preciso, preciso saber se você é iniciante ou já é experiente?",
    ]),

    (r".*(iniciante|começando|nunca joguei|primeiro jogo).*", [
        "Tem vários jogos ótimos pra iniciantes, como por exemplo Minecraft, Stardew Valley e Portal 2. Você quer indicações de jogos gratuitos ou prefere os pagos?",
    ]),

    (r".*(experiente|avançado|já jogo faz tempo|jogo muito|jogo há anos).*", [
        "Que ótimo, então você já sabe o que é bom! Pra quem tem experiência, os jogos mais recomendados são Elden Ring, CS2, Valorant e League of Legends. Você prefere jogos mais competitivos ou mais casuais?",
    ]),

    (r".*(gratuito|gratis|gratuitos|free to play|grátis).*", [
        "Jogos gratuitos evoluiram demais, hoje os melhores jogos do mundo não custam nada. Pra FPS temos CS2 e Valorant. Pra MOBA tem LoL e entre outros. Você quer que te explique o que é um jogo FPS ou MOBA?",
    ]),

    (r".*(pago|pagos|comprar|vale a pena comprar).*", [
        "Os jogos pagos costumam entregar experiências mais completas e sem microtransações. Os mais aclamados são Minecraft, GTA V, Elden Ring e Red Dead Redemption 2. Você prefere algo mais tranquilo e casual ou gosta de um desafio?",
    ]),

    (r".*(fps|jogo de tiro|shooter).*", [
        "FPS(First-Person Shooter) é um tipo de jogo de tiro em que você joga em primeira pessoa, ou seja, vê o jogo como se estivesse olhando pelos olhos do personagem. Você já jogou algum desse tipo? Se sim qual?",
    ]),

    (r".*(valorant).*", [
        "Valorant é um fps que tem a fusão perfeita da mira técnica do CS combinada com habilidades únicas de cada personagem. É gratuito, muito bem polido e tem um ranked extremamente competitivo. Falando nisso, você gosta de jogos competitivos ou prefere mais casual?",
    ]),

    (r".*(cs|csgo|cs2|counter[-\s]strike).*", [
        "CS2 é o FPS mais puro que existe, sem habilidades especiais, tudo depende de mira, posicionamento e trabalho em equipe. A curva de aprendizado é longa, mas dominar isso dá uma satisfação que poucos jogos entregam. Você prefere esses jogos mais competitivos ou casuais?",
    ]),

    (r".*(moba).*", [
        "Um MOBA é um tipo de jogo estratégico em que duas equipes competem para destruir a base uma da outra, controlando personagens com habilidades únicas. Um dos mais conhecidos atualmente é o League of Legends(lol) e o Dota 2, você quer falar sobre algum deles?",
    ]),

    (r".*(competitivo|competição|desafio|competicao|ranked).*", [
        "Então você curte a emoção dos jogos competitivos né? Também gosto muito. Falando de jogos competitivos, o gênero MOBA e battle royale tem muitos jogos muito competitivos. Quer que eu te explique qual deles?",
    ]),

    (r".*(lol|league of legends).*", [
        "Tem que ter paciencia pra jogar lol kkkkk. O jogo tem mais de 160 campeões, cada um com identidade própria, e uma das curvas de aprendizado mais longas. Mas quando aprende o jogo fica muito viciante. Quer falar sobre outro gênero ou jogo?",
    ]),

    (r".*(battle royale).*", [
        "Um Battle Royale é um tipo de jogo em que vários jogadores entram em uma partida em um mapa enorme e lutam entre si até sobrar apenas um vencedor. Você já jogou algum jogo nesse estilo? Se sim qual?",
    ]),

    (r".*(fortnite).*", [
        "Muita gente gosta, fortnite é battle royale com construção. Enquanto todos atiram, você pode erguer paredes e rampas em segundos, mudando completamente a dinâmica do combate. É gratuito e tem atualizações constantes. Mais alguma dúvida?",
    ]),

    (r".*(rpg|roleplay).*", [
        "Jogos RPG (Role-Playing Game) são aqueles em que você assume o papel de um personagem e evolui ao longo de uma história. Os mais conhecidos são Dark Souls e Elden Ring. Se quiser posso falar sobre eles.",
    ]),

    (r".*(gta|grand theft auto).*", [
        "GTA é liberdade total: você pode seguir a campanha, explorar a cidade ou simplesmente criar o caos. GTA V tem uma das histórias mais bem escritas do gênero e um online que ainda movimenta milhões. Se curte essa pegada de mundo aberto com narrativa forte, o RPG é o gênero que leva isso ainda mais a sério, vale explorar.",
    ]),

    (r".*(minecraft).*", [
        "Minecraft é um dos jogos mais versáteis já criados, no modo criativo você constrói sem limites, no survival você coleta, crafta e sobrevive às noites cheias de monstros. Com mods, o jogo vira outro universo. Mas se quiser dificuldade temos Dark Souls ou se quiser mais liberdade temos gta, quer falar sobre um deles?",
    ]),

    (r".*(relaxar|tranquilo|casual|casuais|sem pressão|sem pressao).*", [
        "Jogos casuais são muito bons, os mais aclamados são gta e minecraft, você ja jogou um desses? Se sim qual?",
    ]),

    (r".*(dark souls|elden ring|soulslike|souls).*", [
        "Elden Ring e Dark Souls são a definição de recompensa merecida, cada chefe vencido depois de várias tentativas dá uma sensação que poucos jogos replicam. É RPG de ação com dificuldade e exploração incrível. Mas se gosta desse tipo de dificuldade, jogos como Valorant e CS vão te agradar, se quiser posso falar sobre um deles.",
    ]),

    (r".*(não sei|nao sei|tanto faz|sei lá|sei la|você decide).*", [
        "Sem problema, vamos descobrir junto! Uma pergunta rápida, você prefere vencer graças à sua habilidade individual, tipo mira afiada num FPS, ou prefere quando a vitória depende do time inteiro sincronizado, como num MOBA?",
    ]),

    (r".*(tchau|até|flw|falou|obrigado|obrigada|valeu).*", [
        "Valeu! Espero ter ajudado a encontrar seu próximo jogo favorito. Boas partidas!",
        "Até logo! Qualquer hora que quiser falar de jogos, qualquer coisa, é só chamar o Professor Nerd.",
    ]),
]

FALLBACKS = [
    "Não entendi muito bem. Você pode perguntar sobre um jogo como Valorant, LoL, Minecraft ou GTA?",
    "Tente algo como 'me explica FPS', 'fala sobre Valorant', 'jogos difíceis' ou 'me recomenda um jogo'.",
]

chatbot = Chat(pares, reflexoes_pt)

def responder_usuario(entrada, estado):
    resposta = chatbot.respond(entrada)

    if resposta is not None:
        estado["falhas"] = 0
        estado["ultimo_fallback"] = -1
        return resposta

    opcoes = [i for i in range(len(FALLBACKS)) if i != estado.get("ultimo_fallback", -1)]
    idx = random.choice(opcoes)
    estado["ultimo_fallback"] = idx
    estado["falhas"] = min(estado["falhas"] + 1, len(FALLBACKS))

    return FALLBACKS[idx]

def iniciar_chat():
    print("=" * 50)
    print("  Professor Nerd ")
    print("  Digite 'sair' para encerrar")
    print("=" * 50)

    estado = {"falhas": 0, "ultimo_fallback": -1}

    try:
        while True:
            entrada = input("\nVocê: ").lower().strip()

            if not entrada:
                continue

            if entrada in ("sair", "exit", "quit"):
                print("Professor Nerd: Até logo! Bons jogos!")
                break

            resposta = responder_usuario(entrada, estado)
            print(f"Professor Nerd: {resposta}")

    except KeyboardInterrupt:
        print("\nProfessor Nerd: Fui interrompido! Até logo e bom jogo!")

if __name__ == "__main__":
    iniciar_chat()
