import duckdb

# Conectando ao nosso banco de dados já existente
conexao = duckdb.connect('steam_dados.db')

print("--- EXPLORANDO OS DADOS DA STEAM ---\n")

print("1. Quais são as colunas que vieram no arquivo?")
colunas = conexao.execute("DESCRIBE jogos_brutos").fetchdf()
# Vamos mostrar só o nome da coluna e o tipo de dado para não poluir a tela
print(colunas[['column_name', 'column_type']])

print("\n-----------------------------------\n")

print("2. Quais são os 5 jogos mais CAROS da loja?")
# O comando ORDER BY price DESC ordena do maior preço para o menor
jogos_caros = conexao.execute("""
    SELECT name, developer, price 
    FROM jogos_brutos 
    ORDER BY price DESC 
    LIMIT 5
""").fetchdf()
print(jogos_caros)

conexao.close()