import duckdb

print("1. Conectando ao banco de dados...")
conexao = duckdb.connect('steam_dados.db')

print("2. Lendo o CSV REAL e recriando a tabela...")
# O comando 'OR REPLACE' garante que vamos apagar a tabela antiga de teste e criar a nova por cima
conexao.execute("""
    CREATE OR REPLACE TABLE jogos_brutos AS 
    SELECT * FROM read_csv_auto('steam.csv')
""")

print("3. Sucesso! Vamos ver quantos jogos carregamos no nosso banco:")
# Conta o total de linhas (jogos) na tabela
total_jogos = conexao.execute("SELECT COUNT(*) FROM jogos_brutos").fetchone()[0]
print(f"-> Total de jogos no banco: {total_jogos}")

print("\n4. Espiando os primeiros 5 jogos reais:")
resultado = conexao.execute("SELECT name, developer, price FROM jogos_brutos LIMIT 5").fetchdf()
print("\n", resultado)

conexao.close()
print("\nProcesso finalizado!")