import os
import random

def inicio(word):
    resposta = []
    for i in range(len(word)):
        if i != len(word) - 1:
            if word[i] != " ":
                print("_", end=" ")
            else:
                print(" ", end=" ")
        else:
            print("_")
    for i in word:
        if i != " ":
            resposta.append("_")
        else:
            resposta.append(" ")
    
    return resposta

def sprite(erros):
    forca = [
    """
     _______
    |/      |
    |
    |
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      ( )
    |
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      ( )
    |       |
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      ( )
    |      /|
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      ( )
    |      /|\\
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      ( )
    |      /|\\
    |      /
    |
    |___
    """,
    """
     _______
    |/      |
    |      ( )
    |      /|\\
    |      / \\
    |
    |___
    """
    ]
    print(forca[erros])

def resposta(disponivel, usado):
    digitou_corretamente = False
    while not digitou_corretamente:
        letra = input("Letra: ")
        letra = letra.lower()
        if letra not in disponivel:
            print("Insira uma letra que ainda não tenha sido usada")
        else:
            digitou_corretamente = True
            disponivel.remove(letra)
            usado.append(letra)
    return letra

def dica(classe):
    tipos = ["fruta", "filme", "anime", "jogo"]
    print(f"Dica: {tipos[classe]}")

def analisando(word, letra, resposta, qtd_erros):
    resposta_soletrada = []
    for i in word:
        resposta_soletrada.append(i)
    if resposta_soletrada.count(letra) > 0:
        for i in range(len(resposta_soletrada)):
            if resposta_soletrada[i] == letra.lower():
                resposta[i] = letra
    else:
        qtd_erros += 1
    sprite(qtd_erros)
    for o in range(len(resposta)):
        if o == len(resposta)-1:
            print(resposta[o])
        else:
            print(resposta[o], end=' ')

    return resposta, qtd_erros

def verificar(palavra, resultado, qtd_erros):
    base = []
    for i in palavra:
        base.append(i)
    if base == resultado:
        print("parabens, você ganhou!")
        return True
    elif qtd_erros >= 6:
        print("você perdeu!")
        return True
        
def finalizar():
    digitou_corretamente = False
    while not digitou_corretamente:
        continuar = input("Deseja continuar? (S/N): ")
        if continuar.upper() != "S" and continuar.upper() != "N":
            print("Insira S ou N")
        else:
            return continuar

palavras = [["manga", "abacaxi", "melancia", "pessego", "morango", "kiwi", "acerola", "jabuticaba", "caju", "carambola", "maça", "pera", "laranja"], \
            ["coraline", "estranho mundo de jack", "matrix", "cinderela", "bee movie", "frozen", "shrek", "toy story", "uma noite no museu"], \
            ["code geass", "frieren", "eight six", "full metal alchemist brotherhood", "death note", "angel beats", "steins gate", "charlotte"], \
            ["hollow knight", "celeste", "terraria", "omori", "counter strike", "papers please", "dark souls", "bloodborne", "resident evil", "silent hill", "devil may cry", "god of war"]]

fechar = False
while not fechar:
    erros = 0
    letras_disponiveis = ["a", "b", "c", "d", "e", "f", 'g', "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z", "ç"]
    letras_usadas = []
    sprite(erros)
    tema = random.randrange(0, len(palavras))
    palavra = palavras[tema][random.randrange(0,len(palavras[tema]))]
    lista = inicio(palavra)
    while True:
        dica(tema)
        letra = resposta(letras_disponiveis, letras_usadas)
        os.system('cls')
        resultado, erros = analisando(palavra, letra, lista, erros)
        print(f"letras usadas: {letras_usadas}")
        acabou = verificar(palavra, resultado, erros)
        if acabou:
            continuar = finalizar()
            if continuar.upper() == "N":
                fechar = True
                break
            else:
                os.system('cls')
                break