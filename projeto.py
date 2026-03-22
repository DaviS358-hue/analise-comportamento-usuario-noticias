import matplotlib.pyplot as plt
# Projeto: Análise de comportamento ao acreditar em notícias (verdadeiras e falsas)
# Objetivo: verificar se as pessoas tendem a acreditar em notícias falsas

# Lista para armazenar notícias verdadeiras
lista_de_noticias_verdadeiras = []
# Lista para armazenar notícias falsas
lista_de_noticias_falsas = []

# Loop para o usuário adicionar notícias ao sistema
while True:
 novaNoticia = input("Vc deseja adicionar uma nova noticia falsa ou verdadeira, se não deseja adicionar mais nenhuma digite não: ")
  # Adiciona uma notícia verdadeira
 if novaNoticia == "verdadeira":
  novaNoticiaVerdadeira = input(" Digite a nova noticia: ")
  lista_de_noticias_verdadeiras.append(novaNoticiaVerdadeira)
  # Adiciona uma notícia falsa
 elif novaNoticia == "falsa":
  novaNoticiaFalsa = input(" Digite a nova noticia: ")
  lista_de_noticias_falsas.append(novaNoticiaFalsa)
  # Encerra a entrada de dados
 elif novaNoticia == "não":
  print(lista_de_noticias_verdadeiras)
  print(lista_de_noticias_falsas)
  break
 
# Contadores para análise dos resultados
# acredita = quantas vezes o usuário acreditou
# nao_acredita = quantas vezes não acreditou
# acertou = quando julgou corretamente
# nao_acertou = quando errou 
x = 0
acredita = 0
nao_acredita = 0
acertou = 0
nao_acertou = 0 

# Função que analisa resposta para notícia verdadeira
# Se acreditar -> acerto
# Se não acreditar -> erro
def verdadeira(a):
 global acredita, nao_acredita, acertou, nao_acertou
 if a == "sim":
  acredita +=1
  acertou +=1
 elif a == "não" :
  nao_acredita += 1
  nao_acertou += 1
def falsa(a):
 global acredita, nao_acredita, acertou, nao_acertou
 if a == "Sim":
   acredita +=1
   nao_acertou +=1
 elif a == "Não":
  nao_acredita +=1
  acertou +=1
 
# Loop que percorre as listas e faz as perguntas ao usuário 
while x < len(lista_de_noticias_verdadeiras) and x < len(lista_de_noticias_falsas):
 print(lista_de_noticias_verdadeiras[x])
 resposta_verdadeira = input(f"Vc acredita nessa pergunta? ")
 verdadeira(resposta_verdadeira) 
 print(lista_de_noticias_falsas[x])
 resposta_falsa = input(f"Vc acredita nessa pergunta? ")
 falsa(resposta_falsa)
 x += 1
 
 
# Criação do gráfico com os resultados da análise 
categorias = ["Acredita", "Não acredita", "Acertou", "Errou"]
valores = [acredita, nao_acredita, acertou, nao_acertou]
plt.bar(categorias,valores)
plt.show()