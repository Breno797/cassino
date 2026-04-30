import random
import time
import os

#Rolos
simbolos = ["🍎", "💎", "🍒", "🔔", "🍉", "⭐"]

#Frases aleatórias para dois simbolos iguais
frases_do_cassino = [
    "Quase lá! Tente novamente! 🍀",
    "Boa tentativa! Continue jogando! 🎰",
    "Quase um prêmio! Tente mais uma vez! 🍀",
    "Quase um jackpot! Tente novamente! 🎉"
]

def girar_slot():
    resultado = [random.choice(simbolos) for _ in range(3)]
    return resultado

def animar_giro(duracao=2):
    """Anima o giro dos rolos por 'duracao' segundos."""
    inicio = time.time()
    while time.time() - inicio < duracao:
        rolos_temp = [random.choice(simbolos) for _ in range(3)]
        print(" | ".join(rolos_temp), end="\r")
        
        time.sleep(0.1)
    print(" " * 20, end="\r")

def verificar_resultado(rolos):
    if rolos[0] == rolos[1] == rolos[2]:
        return "JACKPOT! Três iguais! 🎉"
    elif rolos[0] == rolos[1] or rolos[1] == rolos[2] or rolos[0] == rolos[2]:
        return random.choice(frases_do_cassino)
    else:
        return None

def jogar():
    print("Bem-vindo ao Caça-Níquel EESAP! 🎰")
    while True:
        input("Pressione Enter para girar os rolos...")
        os.system('cls')
        animar_giro()
        rolos = girar_slot()
        print(" | ".join(rolos))
        resultado = verificar_resultado(rolos)
        if resultado:
            print(resultado)
        time.sleep(1)

if __name__ == "__main__":
    jogar()