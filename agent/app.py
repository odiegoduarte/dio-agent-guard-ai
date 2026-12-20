"""Exemplo didático de login vulnerável — uso exclusivo em laboratório.

Este arquivo existe para o GuardiAI analisar. A vulnerabilidade é intencional:
a consulta SQL é montada colando diretamente o que a pessoa digitou.
"""

import sqlite3

BANCO = "banco_de_dados.db"


def criar_banco_de_teste():
    """Cria um banco de laboratório com dados fictícios."""
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS usuarios "
        "(username TEXT UNIQUE, password TEXT)"
    )
    cursor.execute(
        "INSERT OR IGNORE INTO usuarios (username, password) VALUES (?, ?)",
        ("admin", "senha123"),
    )
    conexao.commit()
    conexao.close()


def fazer_login(usuario, senha):
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()

    # VULNERABILIDADE (intencional): a entrada vira parte da instrução SQL.
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."


if __name__ == "__main__":
    criar_banco_de_teste()
    print(fazer_login("admin", "senha123"))
