# Exemplo educacional de SQL Injection
# Apenas para análise estática. Não executar em produção.

def buscar_usuario(usuario):
    consulta = "SELECT * FROM usuarios WHERE nome = '" + usuario + "'"
    return consulta
