import duckdb

print("1. Iniciando a fase de Agregação (Camada Ouro)...")
conexao = duckdb.connect('steam_dados.db')

print("2. Resumindo os dados por Desenvolvedora...")
# Vamos agrupar (GROUP BY) por desenvolvedora e tirar médias
conexao.execute("""
    CREATE OR REPLACE TABLE desenvolvedoras_top AS 
    SELECT 
        desenvolvedora,
        COUNT(nome_jogo) AS total_jogos,
        ROUND(AVG(taxa_aprovacao), 2) AS media_aprovacao,
        ROUND(AVG(preco), 2) AS preco_medio
    FROM jogos_limpos
    GROUP BY desenvolvedora
    -- Filtro: Só queremos avaliar empresas que tenham lançado pelo menos 3 jogos
    HAVING COUNT(nome_jogo) >= 3 
    ORDER BY media_aprovacao DESC
""")

print("3. Exportando o produto final para o 'Cliente'...")
# Esse comando pega a nossa tabela Ouro e transforma num arquivo físico para abrirmos no Excel!
conexao.execute("""
    COPY desenvolvedoras_top TO 'relatorio_desenvolvedoras.csv' (HEADER, DELIMITER ',')
""")

print("\n--- TOP 5 MELHORES DESENVOLVEDORAS ---")
resultado = conexao.execute("SELECT * FROM desenvolvedoras_top LIMIT 5").fetchdf()
print("\n", resultado)

conexao.close()
print("\nProcesso finalizado! Olhe a barra lateral do seu VS Code!")