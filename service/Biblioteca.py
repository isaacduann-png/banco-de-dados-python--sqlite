import sqlite3

conexao = sqlite3.connect("database/biblioteca.db")  # cria o arquivo se não existir
cursor = conexao.cursor()

class Biblioteca:
    nome: str
    listaLivros: list
    listaMembros: list

    def __init__(self, nome: str):
        self.nome = nome
        self.listaLivros = []
        self.listaMembros = []

    def adicionar_livro(titulo, autor, anoPublicação, disponivel):
        cursor.execute(
            "INSERT INTO livros (titulo, autor, anoPublicação, disponivel) VALUES (?, ?, ?, ?)",
            (titulo, autor, anoPublicação, disponivel),
        )
        conexao.commit()
        
    