from service.Biblioteca import Biblioteca;

def iniciar_biblioteca():
    biblioteca = Biblioteca("ark")
    x = 1;
    while(x == 1):
        print("bem vindo à biblioteca " + biblioteca.nome)
        print("selecione o serviço")
        print("1. lista de livros")
        print("2. lista de membros")
        print("3. adicionar livro")
        print("4. adicionar membro.")
        executar = input("--:")

        match executar:
            case "1":
                biblioteca.listarLivros()



            
iniciar_biblioteca()