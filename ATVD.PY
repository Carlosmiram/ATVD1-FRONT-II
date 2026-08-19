alturas = []
homens = []
mulheres = 0

for i in range(3):
    altura = float(input("Altura: "))
    genero = input("Gênero (M/F): ").upper()

    alturas.append(altura)

    if genero == "M":
        homens.append(altura)
    else:
        mulheres += 1

print("Maior altura:", max(alturas))
print("Menor altura:", min(alturas))

if homens:
    print("Média dos homens:", sum(homens) / len(homens))
else:
    print("Não foi informado nenhum homem.")

print("Quantidade de mulheres:", mulheres)