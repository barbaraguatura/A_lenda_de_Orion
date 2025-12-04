import random
import time

def texto_lento(frase):
    for letra in frase:
        print(letra, end='', flush=True)
        time.sleep(0.02)
    print()

# ============= HISTÓRIA INICIAL =============
def introducao():
    texto_lento("\n🌟 A LENDA DE ORION 🌟")
    texto_lento("Há muito tempo, o Reino de Eltoria vivia em paz...")
    texto_lento("Até que a Estrela de Orion — fonte da magia do reino — foi roubada.")
    texto_lento("Desde então, criaturas sombrias surgiram por toda parte.")
    texto_lento("Agora, apenas um herói pode recuperar a estrela e restaurar o equilíbrio.\n")

# ============= CRIAÇÃO DO HERÓI =============
def criar_personagem():
    nome = input("Digite o nome do seu herói: ")
    texto_lento(f"\nBem-vindo, {nome}. Seu destino está ligado à Estrela de Orion...\n")
    return {
        "nome": nome,
        "vida": 120,
        "ataque": 12,
        "defesa": 6,
        "nivel": 1,
        "xp": 0
    }

# ============= INIMIGOS DO UNIVERSO DE ORION =============
def criar_inimigo():
    inimigos = [
        ("Sombra Errante", 60, 8, 4),
        ("Guardião Caído", 80, 10, 5),
        ("Serpente Lunar", 70, 12, 3),
        ("Oráculo Corrompido", 90, 11, 6)
    ]

    nome, vida, ataque, defesa = random.choice(inimigos)

    return {
        "nome": nome,
        "vida": vida,
        "ataque": ataque,
        "defesa": defesa
    }

# ============= SISTEMA DE BATALHA =============
def batalha(jogador, inimigo):

    texto_lento(f"\n Uma batalha começou!")
    texto_lento(f"{jogador['nome']} encontrou um {inimigo['nome']}!\n")

    while jogador["vida"] > 0 and inimigo["vida"] > 0:

        # Jogador ataca
        dano = jogador["ataque"] - inimigo["defesa"]
        dano = dano if dano > 0 else 1
        inimigo["vida"] -= dano
        texto_lento(f" Você atacou e causou {dano} de dano ao {inimigo['nome']}!")

        if inimigo["vida"] <= 0:
            texto_lento(f"\n Você derrotou o {inimigo['nome']}!")
            ganho_xp = random.randint(15, 30)
            jogador["xp"] += ganho_xp
            texto_lento(f" Você ganhou {ganho_xp} XP!")
            subir_nivel(jogador)
            return True

        # Inimigo ataca
        dano = inimigo["ataque"] - jogador["defesa"]
        dano = dano if dano > 0 else 1
        jogador["vida"] -= dano
        texto_lento(f" {inimigo['nome']} atacou e te causou {dano} de dano!")

        if jogador["vida"] <= 0:
            texto_lento("\n Você foi derrotado... O Reino de Eltoria cai na escuridão.")
            return False

# ============= SISTEMA DE NÍVEL =============
def subir_nivel(jogador):
    xp_para_subir = jogador["nivel"] * 50
    if jogador["xp"] >= xp_para_subir:
        jogador["nivel"] += 1
        jogador["vida"] += 20
        jogador["ataque"] += 4
        jogador["defesa"] += 2
        texto_lento(f"\n {jogador['nome']} SUBIU PARA O NÍVEL {jogador['nivel']}!")
        texto_lento("Seus atributos aumentaram!")

# ============= MENU =============
def menu():
    print("\n===== MENU =====")
    print("1 - Explorar a floresta de Orion")
    print("2 - Ver status")
    print("3 - Sair do jogo")
    return input("Escolha: ")

# ============= LOOP PRINCIPAL =============
def main():
    introducao()
    jogador = criar_personagem()

    while True:
        opcao = menu()

        if opcao == "1":
            texto_lento("\n Você adentra a misteriosa Floresta de Orion...")
            time.sleep(1)
            if random.randint(1, 100) <= 70:
                inimigo = criar_inimigo()
                batalha(jogador, inimigo)
            else:
                texto_lento("✨ Você encontrou um caminho seguro. Nenhum inimigo apareceu.")

        elif opcao == "2":
            print("\n===== STATUS DO HERÓI =====")
            for k, v in jogador.items():
                print(f"{k.capitalize()}: {v}")

        elif opcao == "3":
            texto_lento("\nQue a luz de Orion guie seus passos, herói.")
            break

        else:
            print("Opção inválida! Tente novamente.")

main()
