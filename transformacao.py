import duckdb

print("1. Iniciando a fase de Transformação (Camada Prata)...")
conexao = duckdb.connect('steam_dados.db')

print("2. Limpando os dados e calculando a Taxa de Aprovação...")
# O comando abaixo cria a tabela nova já filtrada e com a nova matemática
conexao.execute("""
    CREATE OR REPLACE TABLE jogos_limpos AS 
    SELECT 
        name AS nome_jogo,
        developer AS desenvolvedora,
        price AS preco,
        positive_ratings AS avaliacoes_positivas,
        negative_ratings AS avaliacoes_negativas,
        -- A matemática: (positivas / total de avaliações) * 100
        ROUND((positive_ratings::FLOAT / (positive_ratings + negative_ratings)) * 100, 2) AS taxa_aprovacao
    FROM jogos_brutos
    -- Filtro: Só queremos jogos com mais de 500 avaliações no total
    WHERE (positive_ratings + negative_ratings) > 500 
""")

print("3. Sucesso! Tabela 'jogos_limpos' criada.")

print("\n--- TOP 5 JOGOS MAIS BEM AVALIADOS DA STEAM ---")
# Vamos consultar a nossa tabela nova, ordenando pela melhor nota
resultado = conexao.execute("""
    SELECT nome_jogo, taxa_aprovacao, preco 
    FROM jogos_limpos 
    ORDER BY taxa_aprovacao DESC 
    LIMIT 5
""").fetchdf()

print("\n", resultado)

conexao.close()
print("\nProcesso finalizado!")