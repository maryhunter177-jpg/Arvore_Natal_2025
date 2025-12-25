import os
import time
import random

ALTURA = 20   
CORES = [31, 32, 33, 34, 35, 36]

def limpar():
    os.system("cls")

while True:
    limpar()
    print("\n" * 2)

    
    print(" " * (ALTURA + 2) + "\033[93m★\033[0m\n")

    for i in range(ALTURA):
        espacos = " " * (ALTURA - i)
        linha = ""
        for _ in range(2 * i + 1):
            cor = random.choice(CORES)
            linha += f"\033[{cor}m*\033[0m "
        print(espacos + linha)

    
    for _ in range(3):
        print(" " * (ALTURA + 1) + "\033[33m||| ||| |||\033[0m")

    print("\n" + " " * (ALTURA - 3) + "🎄 FELIZ NATAL 🎄")
    time.sleep(0.6)
