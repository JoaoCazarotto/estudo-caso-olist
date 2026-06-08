from operator import index

import duckdb
from pathlib import Path

con = duckdb.connect()

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_PATH = BASE_DIR / "data" / "raw"

con.execute(f"CREATE VIEW olist_order_items_dataset AS SELECT * FROM '{OUTPUT_PATH}/olist_order_items_dataset.csv'", )
con.execute(f"CREATE VIEW olist_orders_dataset AS SELECT * FROM '{OUTPUT_PATH}/olist_orders_dataset.csv'")
con.execute(f"CREATE VIEW olist_products_dataset AS  SELECT * FROM '{OUTPUT_PATH}/olist_products_dataset.csv'")
con.execute(f"CREATE VIEW product_category_name_translation AS SELECT * FROM '{OUTPUT_PATH}/product_category_name_translation.csv'")

print("--- Validação de Dados: Preços Negativos ou Zeros ---")
checagem = con.execute("""
    SELECT
        price
    FROM olist_order_items_dataset
    WHERE price <= 0

""").df()

print(checagem)

print("\n--- Validação de Dados: Valores Nulos ---")
checagem = con.execute("""
    SELECT
        COUNT(*) - COUNT(order_id) AS nulos_ordens,
        COUNT(*) - COUNT(product_id) AS nulos_produtos,
        COUNT(*) - COUNT(price) AS nulos_preco
    FROM olist_order_items_dataset

""").df()

print(checagem)

print("\n--- Top 5 Produtos por Receita ---")
maior_receita = con.execute(""" 
    SELECT 
        product_id,
        ROUND(SUM(price), 2) AS receita,
        ROUND(SUM(price)*100/SUM(SUM(price)) OVER(), 2) AS percentagem_total
    FROM olist_order_items_dataset
    GROUP BY product_id
    ORDER BY receita DESC
    LIMIT 10
    
""").df()

print(maior_receita.to_string(index = False))


print("\n--- Top 5 Produtos por Quantidade de Vendas ---")
mais_vendas = con.execute("""
    SELECT 
        product_id,
        COUNT(*) AS vendas
    FROM olist_order_items_dataset
    GROUP BY product_id
    ORDER BY vendas DESC
    LIMIT 10

""").df()

print(mais_vendas.to_string(index = False))

print("\n--- Ticket Médio Geral por Pedido ---")
ticket_medio = con.execute("""
    SELECT 
        ROUND(AVG(preco), 2) AS ticket_medio
    FROM( 
        SELECT
            order_id,
            SUM(price) as preco
        FROM olist_order_items_dataset
        GROUP BY order_id 
    )
""").df()

print(ticket_medio.to_string(index = False))

print("\n--- Top 5 Categorias por Receita ---")
melhor_categoria = con.execute("""
        WITH total AS(
            SELECT 
                SUM(price) AS total_geral
            FROM 
                olist_order_items_dataset
        )
        
        SELECT 
            translation.product_category_name_english AS categoria_produto,
            SUM(order_items.price) AS total_compras, 
            ROUND(SUM(order_items.price)*100/total.total_geral ,2) AS porcentagem_total
        FROM olist_products_dataset AS products
        JOIN olist_order_items_dataset AS order_items
            ON products.product_id = order_items.product_id
        CROSS JOIN  
            total
        JOIN product_category_name_translation AS translation
            ON products.product_category_name = translation.product_category_name
        GROUP BY categoria_produto, total.total_geral
        ORDER BY total_compras DESC
        LIMIT 10

""").df()

print(melhor_categoria.to_string(index = False))

print("\n--- Top 5 Categorias por Ticket Médio ---")
melhor_categoria_ticket_medio = con.execute("""

        SELECT 
            translation.product_category_name_english AS categoria_produto,
            ROUND(SUM(order_items.price)/COUNT(DISTINCT order_items.order_id), 2) AS ticket_medio_categoria, 
        FROM olist_products_dataset AS products
        JOIN olist_order_items_dataset AS order_items
            ON products.product_id = order_items.product_id
        JOIN product_category_name_translation AS translation
            ON products.product_category_name = translation.product_category_name
        GROUP BY categoria_produto
        ORDER BY ticket_medio_categoria DESC
        LIMIT 10

""").df()

print(melhor_categoria_ticket_medio.to_string(index=False))

print("\n--- Análise de Sazonalidade: Dias da Semana ---")
dia_semana = con.execute("""
    SELECT
        CASE DAYNAME(order_purchase_timestamp) 
            WHEN 'Sunday' THEN 'Domingo'
            WHEN 'Monday' THEN 'Segunda'
            WHEN 'Tuesday' THEN 'Terça'
            WHEN 'Wednesday' THEN 'Quarta'
            WHEN 'Thursday' THEN 'Quinta'
            WHEN 'Friday' THEN 'Sexta'
            WHEN 'Saturday' THEN 'Sábado'
        END AS dia_semana,
        SUM(items.price) AS receita,
        COUNT(orders.order_id) AS compras
    FROM olist_orders_dataset AS orders
    JOIN olist_order_items_dataset AS items
        ON orders.order_id = items.order_id
    GROUP BY DAYOFWEEK(order_purchase_timestamp), dia_semana 
    ORDER BY DAYOFWEEK(order_purchase_timestamp)

""").df()

print(dia_semana.to_string(index = False))

print("\n--- Análise de Sazonalidade: Meses dos Anos ---")
mes =  con.execute("""
    SELECT
        STRFTIME(order_purchase_timestamp, '%Y-%m') AS mes,
        COUNT(order_id) AS compras
    FROM olist_orders_dataset
    GROUP BY mes 
    ORDER BY mes

""").df()

print(mes.to_string(index = False))

print("\n--- Análise de Sazonalidade: Dia dos Mês ---")
dia_mes = con.execute("""
    SELECT
        DAY(order_purchase_timestamp) AS dia,
        COUNT(order_id) AS compras
    FROM olist_orders_dataset
    GROUP BY dia 
    ORDER BY dia

""").df()

print(dia_mes.to_string(index = False))

print("\n--- Análise de Sazonalidade: Meses ---")
receita_mes = con.execute("""
    SELECT
        CASE MONTH(orders.order_purchase_timestamp) 
            WHEN 1 THEN 'Janeiro'
            WHEN 2 THEN 'Fevereiro'
            WHEN 3 THEN 'Março'
            WHEN 4 THEN 'Abril'
            WHEN 5 THEN 'Maio'
            WHEN 6 THEN 'Junho'
            WHEN 7 THEN 'Julho'
            WHEN 8 THEN 'Agosto'
            WHEN 9 THEN 'Setembro'
            WHEN 10 THEN 'Outubro'
            WHEN 11 THEN 'Novembro'
            WHEN 12 THEN 'Dezembro'
        END AS mes,
        SUM(items.price) AS receita,
        COUNT(orders.order_id) AS compras
    FROM olist_orders_dataset AS orders
    JOIN olist_order_items_dataset AS items
        ON orders.order_id = items.order_id
    GROUP BY MONTH(orders.order_purchase_timestamp) 
    ORDER BY MONTH(orders.order_purchase_timestamp)

""").df()

print(receita_mes.to_string(index = False))

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_PATH = BASE_DIR / "data" / "processed"

maior_receita.to_csv(OUTPUT_PATH / 'top_5_produtos_por_receita.csv', index = False)
mais_vendas.to_csv(OUTPUT_PATH / 'top_5_produtos_mais_vendidos.csv', index = False)
melhor_categoria.to_csv(OUTPUT_PATH /'top_5_categorias_receita.csv', index = False)
melhor_categoria_ticket_medio.to_csv(OUTPUT_PATH / 'top_5_categorias_por_ticket_medio.csv', index = False)
ticket_medio.to_csv(OUTPUT_PATH / 'ticket_medio.csv', index = False)
receita_mes.to_csv(OUTPUT_PATH / 'receita_por_meses.csv', index = False)
dia_semana.to_csv(OUTPUT_PATH / 'receita_por_dia_semana.csv', index = False)
mes.to_csv(OUTPUT_PATH / 'vendas_por_mes_ano.csv', index = False)

