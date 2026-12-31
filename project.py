"""
Monte um programa que exiba a ficha de um chamado de suporte com dados fixos escritos em variáveis no código: 
nome do solicitante, 
setor, 
descrição do problema, 
hora de abertura do chamado e 
prazo de atendimento em horas (por exemplo, abertura às 9h e prazo de 8 horas). 
Calcule com operadores aritméticos a hora prevista de atendimento, somando abertura e prazo. 
Pratique também a coerção de tipos: guarde o código do chamado como texto em uma variável e converta onde precisar. 
Exiba a ficha completa com print. O programa não classifica nem decide nada: só organiza os dados e calcula o prazo.
"""

codigo_chamado = "101"
nome_solicitante = "Ana Souza"
setor = "Financeiro"
descricao_problema = "Computador não liga"
hora_abertura = 9
prazo_atendimento = 8
hora_prevista_atendimento = hora_abertura + prazo_atendimento

print("Ficha do Chamado")
print("Código:", int(codigo_chamado))
print("Solicitante:", nome_solicitante)
print("Setor:", setor)
print("Problema:", descricao_problema)
print("Hora de abertura:", hora_abertura, "Horas")
print("Prazo de atendimento:", prazo_atendimento, "Horas")
print("Hora prevista de atendimento:", hora_prevista_atendimento, "Horas")