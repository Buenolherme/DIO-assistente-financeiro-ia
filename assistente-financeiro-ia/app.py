# ==========================================
# FINANSMART AI
# ==========================================

# LER AGENTE
with open("AGENTE.txt", "r", encoding="utf-8") as arquivo:
    agente = arquivo.read()

print("=" * 50)
print("        FINANSMART AI")
print("Assistente Virtual Financeiro")
print("=" * 50)

# NOME USUÁRIO
nome = input("\nDigite seu nome: ")

print(f"\nOlá, {nome}!")
print("Sou o FinanSmart AI.\n")

print("Posso ajudar com:")
print("- investimentos")
print("- economia")
print("- cartão de crédito")
print("- CDI")
print("- Tesouro Direto")
print("- simulação financeira")

print("\nDigite 'sair' para encerrar.\n")

# MEMÓRIA SIMPLES
historico = []

# LOOP PRINCIPAL
while True:

    pergunta = input(f"{nome}: ").lower()

    historico.append(pergunta)

    # SAIR
    if pergunta == "sair":

        print("\nFinanSmart AI:")
        print("Obrigado por utilizar o sistema.")
        print("Até logo!")

        break

    # ASSUNTOS PROIBIDOS
    assuntos_proibidos = [
        "hack",
        "crime",
        "sexo",
        "política",
        "futebol"
    ]

    bloqueado = False

    for assunto in assuntos_proibidos:

        if assunto in pergunta:

            print("\nFinanSmart AI:")
            print("Desculpe, respondo apenas assuntos financeiros.")

            bloqueado = True
            break

    if bloqueado:
        continue

    # CDI
    elif "cdi" in pergunta:

        print("\nFinanSmart AI:")
        print("O CDI é uma taxa utilizada pelos bancos")
        print("para empréstimos entre instituições financeiras.")
        print("Muitos investimentos utilizam o CDI")
        print("como referência de rendimento.")

    # TESOURO
    elif "tesouro" in pergunta:

        print("\nFinanSmart AI:")
        print("Tesouro Direto é um programa do governo")
        print("que permite investir em títulos públicos.")
        print("É considerado um investimento seguro.")

    # CARTÃO
    elif "cartão" in pergunta or "credito" in pergunta:

        print("\nFinanSmart AI:")
        print("O cartão de crédito permite compras")
        print("parceladas e pagamento posterior da fatura.")
        print("É importante controlar os gastos.")

    # PIX
    elif "pix" in pergunta:

        print("\nFinanSmart AI:")
        print("PIX é um sistema de pagamento instantâneo")
        print("criado pelo Banco Central do Brasil.")

    # ECONOMIA
    elif "economizar" in pergunta or "economia" in pergunta:

        print("\nFinanSmart AI:")
        print("Dicas para economizar:")
        print("- evite gastos desnecessários")
        print("- organize seus gastos")
        print("- crie reserva de emergência")

    # INVESTIMENTO
    elif "investimento" in pergunta or "simular" in pergunta:

        print("\nSIMULADOR FINANCEIRO")

        try:

            valor = float(input("Valor inicial: R$ "))
            taxa = float(input("Taxa mensal (%): "))
            meses = int(input("Tempo em meses: "))

            if valor <= 0 or taxa <= 0 or meses <= 0:

                print("\nDigite apenas valores positivos.")
                continue

            taxa = taxa / 100

            montante = valor * (1 + taxa) ** meses

            print("\nFinanSmart AI:")
            print(f"Valor investido: R$ {valor:.2f}")
            print(f"Taxa mensal: {taxa*100:.2f}%")
            print(f"Período: {meses} meses")
            print(f"Valor final estimado: R$ {montante:.2f}")

        except:

            print("\nDigite valores válidos.")

    # DESCONHECIDO
    else:

        print("\nFinanSmart AI:")
        print("Desculpe, ainda não entendi sua pergunta.")
        print("Tente perguntar sobre investimentos,")
        print("CDI, PIX, Tesouro Direto ou economia.")