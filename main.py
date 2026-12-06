# ==================================
# SISTEMA ESCOLAR EM PYTHON
# ==================================


alunos = []

def solicitar_nota(mensagem):

    while True:
        try:
            nota = float(input(mensagem))

            if nota >= 0 and nota <= 10:
                return nota

            else:
                print("Erro! A nota deve estar entre 0 e 10.")

        except ValueError:
            print("Digite um número válido!")

def cadastrar_aluno():

    print("\n=== CADASTRO DE ALUNO ===")

    nome = input("Digite o nome do aluno: ").strip()

    if not nome:
        print("Nome não pode ficar vazio!")
        return

    nota1 = solicitar_nota("Digite a primeira nota: ")
    nota2 = solicitar_nota("Digite a segunda nota: ")
    media = (nota1 + nota2) / 2

    if media >= 7:
        situacao = "Aprovado"

    elif media >= 5:
        situacao = "Recuperação"

    else:
        situacao = "Reprovado"


    aluno = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "media": media,
        "situacao": situacao
    }

    alunos.append(aluno)

    print("\nAluno cadastrado com sucesso!")

def listar_alunos():

    print("\n=== LISTA DE ALUNOS ===")

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    for aluno in alunos:

        print("----------------------")
        print("Nome:", aluno["nome"])
        print("Nota 1:", aluno["nota1"])
        print("Nota 2:", aluno["nota2"])
        print("Média:", aluno["media"])
        print("Situação:", aluno["situacao"])


def consultar_aluno():

    nome = input("\nDigite o nome do aluno: ").strip()

    encontrado = False

    for aluno in alunos:

        if aluno["nome"].lower() == nome.lower():

            print("\n=== ALUNO ENCONTRADO ===")
            print("Nome:", aluno["nome"])
            print("Média:", aluno["media"])
            print("Situação:", aluno["situacao"])

            encontrado = True
            break

    if not encontrado:
        print("Aluno não encontrado.")


while True:

    print("\n===== SISTEMA ESCOLAR =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Consultar aluno")
    print("4 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        cadastrar_aluno()

    elif opcao == "2":
        listar_alunos()

    elif opcao == "3":
        consultar_aluno()

    elif opcao == "4":
        print("Encerrando o sistema. Até mais!")
        break

    else:
        print("Opção inválida! Tente novamente.")