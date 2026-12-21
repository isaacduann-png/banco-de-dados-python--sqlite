import sqlite3
from model.Livro import Livro

class Biblioteca:
    nome: str

    def __init__(self, nome: str):
        self.nome = nome

    def listarLivros(self):
        conexao = sqlite3.connect("database/biblioteca.db")
        conexao.row_factory = sqlite3.Row
        cursor = conexao.cursor()
        try:
            cursor.execute("SELECT id, titulo, autor, anoPublicação FROM livros")
            livros = cursor.fetchall()
        finally:
            conexao.close()

        if not livros:
            print("nenhum livro encontrado")
            return[]
        for livro in livros:
            print(f"{livro['id']} - {livro['titulo']} - {livro['autor']}, {livro['anoPublicação']}")

        return livros

    def adicionar_livro(titulo, autor, anoPublicação, disponivel):
        cursor.execute(
            "INSERT INTO livros (titulo, autor, anoPublicação, disponivel) VALUES (?, ?, ?, ?)",
            (titulo, autor, anoPublicação, disponivel),
        )
        conexao.commit()
    
        
    