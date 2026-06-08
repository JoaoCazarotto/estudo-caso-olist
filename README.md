# Estudo de Caso: Análise de Desempenho de E-commerce (Olist)

## Ask: 

O objetivo deste estudo de caso é analisar o desempenho de um e-commerce utilizando o dataset público da Olist, com foco na identificação de padrões de vendas, comportamento do consumidor e oportunidades de negócio.

Os dados serão analisados a fim de responder às seguintes perguntas:

* Quais produtos mais vendem?
* Quais produtos geram maior receita?
* Existe sazonalidade nas vendas ao longo do tempo?
* Quais categorias apresentam melhor desempenho?
* Qual o ticket médio por pedido?

## Prepare: 

Os dados utilizados nesta análise são um conjunto público que consiste em 9 arquivos CSV cedidos pela empresa Olist que aborda 25 meses de informação a respeito de transações, produtos, clientes, vendedores, entre outros. Os dados foram mascarados a fim de preservar identidade e informações sensíveis então não há dados de cunho pessoal e que possam comprometer as empresas.

## Process:

Os arquivos CSV foram lidos e utilizados para criação de views utilizando o banco de dados duckdb em conjunto com python.

* **Qualidade dos dados:** foram feitos testes de integridade dos dados para verificar preços inválidos ou ausentes, assim como ids de produtos e pedidos nulos. 

* **Transformação:** Houve a integração de múltiplas tabelas por meio de joins assim como a tradução de categoria de produtos para o inglês.

## Analyze:

* **Distribuição de receita:** Os resultados mostram que na participação dos produtos mais vendidos nenhum supera 1% da receita total da empresa. Isso mostra que a empresa possui um portfólio muito grande de produtos e a receita se distribui de forma homogênea dentro desse portfólio. 

* **Sazonalidade das compras:** Os dados apresentam um aumento no patamar de vendas durante o período de 2017, com estabilização em 2018. Os dados de 2016 e 2018 apresentam dados incompletos, logo quedas e aumentos bruscos nas vendas não indicam uma real tendência de mercado. O maior pico de vendas aconteceu em novembro, mês de Black Friday, mas acompanhado de longa queda em dezembro, o que pode indicar uma falta de interesse logo após os preços voltarem ao normal. Durante a semana as vendas se concentram durante os dias úteis e apresentam uma queda aos finais de semana.

* **Categoria com maior receita:** Dentre as categorias de produtos, *health & beauty* é a com maior receita bruta e maior participação total do rendimento da empresa seguida de perto por *watches gifts*, porém o maior valor por pedido é da categoria de *computers*, com ticket médio quase 9x maior que o da média da empresa, de R$137,75. 

## Share:

* **Análise de Sazonalidade**

<p align="center">
  <img src="img/sazonalidade.png" alt="Análise de Sazonalidade" width="100%">
</p>

* **Análise de Performance de Categorias**

<p align="center">
  <img src="img/Categorias.png" alt="Análise de Categorias" width="100%">
</p>

* **Análise de Performance por Produto**

<p align="center">
  <img src="img/Produtos.png" alt="Análise de Produtos" width="100%">
</p>


Os painéis destacam nossas conclusões, com pico de vendas na Black Friday, queda no mês seguinte, concentração de vendas maior durante a semana e com produtos bastante distribuídos na receita de vendas mas com categorias apresentando um destaque maior de participação.


## Act:

* **Expansão de portfólio:** Como os produtos têm uma distribuição de receita homogênea, a expansão do portfólio e criação ou captação de novos produtos pode trazer resultados financeiros superiores, especialmente em categorias que tiveram um melhor desempenho em receita como é o caso de *health & beauty* e *watches gifts*. Impulsionar produtos das categorias com melhor desempenho é outra estratégia que pode alavancar as vendas. 

* **Planos de Financiamento:** *computers* foi a categoria com o maior ticket médio, superando em mais que o dobro a segunda categoria. Buscar estratégias de financiamento e diversificação na forma de pagamento para o cliente pode aumentar a receita desse departamento, tal qual parcerias com empresas desse ramo para melhores preços.

* **Tratamento de Sazonalidade:** Promoções intermediárias e campanhas pré e pós-Black Friday podem trazer uma curva de vendas mais estável para a empresa. Da mesma forma há uma queda de vendas aos finais de semana. Promoções, frete grátis e campanhas no período podem ajudar a fazer com que a curva de vendas seja mais harmônica.



