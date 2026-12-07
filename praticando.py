print("Bem vindo")

nome = input("Digite seu nome: ")

print("Prazer, agora diga suas notas semestrais", nome)

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2 

print("aluno:", nome)
print("media:", media)

if media >= 7:
    print("Parabéns! Você foi aprovado!")
else:
    print("infelizmente, você foi reprovado!")
