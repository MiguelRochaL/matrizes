import os

def ClearScreen():
    os.system("cls" if os.name == "nt" else "clear")

notas = [[7,8,9], [5,9,7], [8,6,10]]

ClearScreen()
print("Lista de notas:")

for i in range(len(notas)):
    for j in range(len(notas)):
        print(notas[i][j])