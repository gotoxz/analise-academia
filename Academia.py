#Dias de exercicios
dias = { 
    "segunda": [],
    "terca": [],
    "quarta": [],
    "quinta": [],
    "sexta": [],
    "sabado": [],
    "domingo": []
}

#1
def exercicios():
    exercicio = input("Informe o exercício realizado: ")
    tempo = input("Qual foi o tempo gasto em minutos: ")
    calorias = input("Informe a quantidade de calorias queimadas: ")
    dia = input("Informe o dia da semana: ").lower()
    
    produtos = [exercicio, tempo, calorias]
    
    if dia in dias:
        dias[dia].append(produtos)
    else:
        print("Dia inválido")

#2
def relatorio(): 
    resumo = input("Informe o dia que você quer ver o resumo: ").lower()
    
    if resumo in dias:
        print(f"Resumo das atividades de {resumo}:")
        
        if len(dias[resumo]) == 0:
            print("Nenhuma atividade realizada") 
        else:
            for produtos in dias[resumo]:
                print(f"- Exercício: {produtos[0]}, Tempo: {produtos[1]} min, Calorias: {produtos[2]} kcal")
    else:
        print("Dia inválido!")

#3
def imc():
    peso = float(input("Informe seu peso: "))
    altura = float(input("Informe sua altura: "))
    imc = peso / (altura ** 2)

    if imc < 18.5:
        print("Baixo Peso")
    elif 18.5 <= imc < 24.9:
        print("Peso normal")
    elif 25.0 <= imc < 29.9:
        print("Sobrepeso")
    else:
        print("Obesidade")

#4
def calcular_total_calorias():
    total = 0
    for dia in dias:
        for atividade in dias[dia]:
            total += float(atividade[2])
    return total

#5
def meta(calorias_totais):
    metasemanal = float(input("Defina uma meta semanal de calorias gastas: "))
    if calorias_totais >= metasemanal: 
        print("Meta atingida!")
    else: 
        diferenca = metasemanal - calorias_totais
        print(f"Meta não atingida. Faltam {diferenca:.2f} kcal para atingir sua meta.")
    
#6
def frases():
    import random
    lista_frases = [
        "Acredite em você e todo o resto virá naturalmente.",
        "O único treino ruim é aquele que não aconteceu.",
        "Seu corpo pode aguentar. É sua mente que você precisa convencer.",
        "Cada rep te deixa mais perto do seu objetivo.",
        "Consistência é o que transforma a ação em hábito.",
    ]
    print(random.choice(lista_frases))

#7 - CORRIGIDO: variável corrigida e acesso correto à lista
def media():
    dia_escolhido = input("Informe o dia que você gostaria: ").lower()

    if dia_escolhido in dias:
        atividades_dia = dias[dia_escolhido]

        if len(atividades_dia) == 0:
            print(f"Nenhuma atividade registrada para {dia_escolhido.capitalize()}.")
            return

        total_calorias_dia = 0
        for atividade in atividades_dia:
            total_calorias_dia += float(atividade[2])  # atividade[2] é calorias

        quantidade_exercicios = len(atividades_dia)
        media_calorias = total_calorias_dia / quantidade_exercicios
        print(f"Média de calorias queimadas em {dia_escolhido.capitalize()}: {media_calorias:.2f} kcal")
    else:
        print("Dia não encontrado.")

#8 - CORRIGIDO: agora busca o dia com mais calorias e passa os argumentos corretos
def gerar_barra_calorias_dia():
    dia_escolhido = input("Informe o dia para ver o gráfico de calorias: ").lower()

    if dia_escolhido not in dias:
        print("Dia inválido.")
        return

    atividades_dia = dias[dia_escolhido]

    if len(atividades_dia) == 0:
        print(f"Nenhuma atividade registrada para {dia_escolhido.capitalize()}.")
        return

    calorias_por_exercicio = [float(a[2]) for a in atividades_dia]
    max_calorias = max(calorias_por_exercicio)

    print(f"\nGráfico de calorias para {dia_escolhido.capitalize()}:")
    for i, atividade in enumerate(atividades_dia):
        calorias = float(atividade[2])
        tamanho_barra = int((calorias / max_calorias) * 50)
        barra = '█' * tamanho_barra
        print(f"  {atividade[0]}: [{barra}] {calorias:.0f} kcal")

# Programa principal
while True:
    print("\nMENU:")
    print("1 - Cadastrar Exercício")
    print("2 - Ver Relatório")
    print("3 - Calcular IMC")
    print("4 - Verificar Meta De Calorias")
    print("5 - Frases Motivacionais")
    print("6 - Média de Calorias por Exercício")
    print("7 - Gráfico de Calorias no Terminal")
    print("8 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == '1':
        exercicios()
    elif opcao == '2':
        relatorio()
    elif opcao == '3':
        imc()
    elif opcao == '4':
        total = calcular_total_calorias()
        print(f"Total de calorias gastas na semana: {total:.2f} kcal")
        meta(total)
    elif opcao == '5':
        frases()
    elif opcao == '6':
        media()
    elif opcao == '7':
        gerar_barra_calorias_dia()
    elif opcao == '8':
        print("Encerrando o programa.")
        break
    else:
        print("Opção inválida!")
