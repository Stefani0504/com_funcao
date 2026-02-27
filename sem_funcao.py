#Lista de alunos
alunos = []

while True:
    print("=== SISTEMA ESCOLAR ===")
    print("1 - Cadastrar aluno")
    print("2 - Lista aluno")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":
            
        
            nome = input("Digite o nome do aluno: ")
            nota1 = int(input("Digite a primeira nota: "))
            nota2 = int(input("Digite a segunda nota: "))

            media = (nota1 + nota2) / 2

            if media >= 7:
                situacao = "APROVADO"
            else:
                situacao = "REPROVADO"
            

            alunos.append(f"{nome} - {situacao}")
            print("Aluno cadastrado com sucesso!")

        case "2":
            for aluno in alunos:
                print(aluno)
        
        case "3":
            print("Encerrando o sistema...")
            break

        case _:
            print("Opção inválida!") 