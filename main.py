from service.Biblioteca import Biblioteca;

def iniciar_biblioteca():
    biblioteca = Biblioteca("ark")
    x = 1;
    while(x == 1):
        print("bem vindo à biblioteca " + biblioteca.nome)

iniciar_biblioteca()