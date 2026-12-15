# Exemplo educacional de correção de SQL Injection
# Apenas para análise estática.

import sqlite3

def buscar_usuario(conexao, usuario):
    consulta = "SELECT * FROM usuarios WHERE nome = ?"
    cursor = conexao.execute(consulta, (usuario,))
    return cursor.fetchone()
