qntd_notas = int(input("quantas notas? "))
notas = []
i = 0
while i < qntd_notas:
    x = float(input("digite a nota: "))
    notas.append(x)
    i += 1

soma = 0
for j in notas:
    soma += j
media = soma / qntd_notas

if media >= 6:
    print("aprovado")
else:
    print("reprovado")
print(media)
