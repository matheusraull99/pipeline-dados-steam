# 🎮 Pipeline de Engenharia de Dados - Steam Games

Este projeto demonstra a construção de um pipeline de dados (ETL) completo utilizando dados reais da plataforma Steam. O objetivo foi transformar dados brutos em insights sobre as melhores desenvolvedoras de jogos.

## 🚀 Tecnologias Utilizadas
- **Python 3.13**: Linguagem base para os scripts de automação.
- **DuckDB**: Banco de dados OLAP de alta performance para análise.
- **Pandas**: Manipulação e visualização rápida de dados.
- **SQL**: Utilizado para transformações complexas e agregações.

## 🏗️ Estrutura do Pipeline (Arquitetura Medalhão)
- **Camada Bronze (`ingestao.py`)**: Extração do CSV bruto e carga inicial no banco de dados.
- **Camada Prata (`transformacao.py`)**: Limpeza de dados, tratamento de nulos e criação da métrica "Taxa de Aprovação" baseada em avaliações de usuários.
- **Camada Ouro (`ouro.py`)**: Agregação de dados por desenvolvedora e exportação do relatório final de performance.

## 📊 Insights Obtidos
Através do pipeline, foi possível identificar as desenvolvedoras com maior média de aprovação, filtrando empresas com um volume relevante de títulos lançados.
