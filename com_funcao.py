def menu_opcões():
    print("=== SISTEMA ESCOLAR ===")
    print("1 - Cadastrar aluno")
    print("2 - Lista aluno")
    print("3 - Sair")
    print("4 Total de alunos")

def cadastrar_aluno():
    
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

def listar_aluno():

    if len(alunos) > 0:
        for aluno in alunos:
             print(aluno)
    else:
        print("A listra de alunos está vazia")
def total_alunos():
    if len(alunos) < 1:
        print("Nenhum aluno cadastrado ainda")

    else:
        print (f'A lista tem{len(alunos)} alunos cadastrado')


#Lista de alunos
alunos = []

while True:
    menu_opcões()

    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1": cadastrar_aluno()
            
        case "2": listar_aluno()
            
        
        case "3":
            print("Encerrando o sistema...")
            break  

        case "4":
            total_alunos()


        case _:
            print("Opção inválida!") 