import json
import os

ARQUIVO_ESTOQUE = "estoque.json"

PRODUTOS = []
MOVIMENTACOES = []
HISTORICO = []
FILA_REPOSICAO = []


def SALVAR_ESTOQUE():
    with open(ARQUIVO_ESTOQUE, "w",
    encoding = "utf-8") as arquivo:
        json.dump(PRODUTOS, arquivo, indent = 4, ensure_ascii = False)


def CARREGAR_ESTOQUE():
    global PRODUTOS
    if os.path.exists(ARQUIVO_ESTOQUE):
        with open(ARQUIVO_ESTOQUE, "r",
        encoding = "utf-8") as arquivo:
            PRODUTOS = json.load(arquivo)
    else:
        PRODUTOS = []


def LER_INTEIRO(mensagem, minimo = None):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                print("Digite um número maior ou igual a", minimo)
            else:
                return valor
        except ValueError:
            print("Digite um número inteiro válido.")


def LER_PRECOS(mensagem, minimo = None):
    while True:
        try:
            valor = float(input(mensagem))
            if valor <=0:
                print("O preço precisa ser maior que zero.")
            else:
                return valor
        except ValueError:
            print("Digite um preço válido.")


def BUSCAR_PRODUTO(codigo):
    for produto in PRODUTOS:
        if produto["codigo"] == codigo:
            return produto
    return None


def CALCULAR_SUBTOTAL(produto):
    return round(produto["preco"] * produto["quantidade"], 2)


def MOSTRAR_PRODUTO(produto):
    print("Código:", produto["codigo"])
    print("Nome:", produto["nome"])
    print("Preço: R$", produto["preco"])
    print("Quantidade em estoque:", produto["quantidade"])
    print("Estoque mínimo:", produto["estoque_minimo"])
    print("Subtotal: R$", CALCULAR_SUBTOTAL(produto))


def REGISTRAR_HISTORICO(acao, produto, quantidade):
    historico = {
        "acao": acao,
        "codigo": produto["codigo"],
        "nome": produto["nome"],
        "quantidade": quantidade
    }
    HISTORICO.append(historico)


def EXIBIR_MENU():
    print()
    print("O que você deseja fazer?")
    print("[1] Registrar entrada (chegou mercadoria)")
    print("[2] Registrar saída (venda)")
    print("[3] Apenas consultar")
    print("[4] Sair")


def CADASTRAR_PRODUTO():
    codigo = input("Código do produto: ")
    nome = input("Nome do produto: ")
    preco = LER_PRECOS("Preço de venda (R$): ")
    quantidade = LER_INTEIRO("Quantidade em estoque: ", 0)
    estoque_minimo = LER_INTEIRO("Estoque mínimo: ", 0)

    if preco > 0 and quantidade >= 0 and estoque_minimo >= 0:
        produto = {
            "codigo": codigo,
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade,
            "estoque_minimo": estoque_minimo
        }
        PRODUTOS.append(produto)
        SALVAR_ESTOQUE()
        print("Cadastro válido!")
        return produto
    else:
        print("Cadastro inválido. Preço, quantidade e estoque mínimo devem ser maiores ou iguais a zero.")
        return None


def REGISTRAR_ENTRADA(produto):
    entrada = LER_INTEIRO("Quantas unidades chegaram? ", 1)
    produto["quantidade"] += entrada
    SALVAR_ESTOQUE()
    REGISTRAR_HISTORICO("entrada", produto, entrada)
    print("Entrada registrada:", entrada, "unidade(s).")


def REGISTRAR_VENDA(produto):
    saida = LER_INTEIRO("Quantas unidades foram vendidas? ", 1)
    if saida > produto["quantidade"]:
        print("ERRO: estoque insuficiente. Disponível:", produto["quantidade"])
    else:
        produto["quantidade"] -= saida
        SALVAR_ESTOQUE()
        REGISTRAR_HISTORICO("venda", produto, saida)
        print("Saída registrada:", saida, "unidade(s).")


def FICHA_PRODUTO(produto):
    print()
    print("Ficha do produto:")
    MOSTRAR_PRODUTO(produto)


def GRAFICO_ESTOQUE():
    print()
    print("Gráfico de estoque:")
    for produto in PRODUTOS:
        print(f"{produto['nome']}: {'*' * produto['quantidade']} ({produto['quantidade']})")


def INVENTARIO_PRATELEIRA():
    print()
    print("Inventário da prateleira:")
    for produto in PRODUTOS:
        if produto["quantidade"] < produto["estoque_minimo"]:
            print(f"{produto['nome']} - Estoque baixo: {produto['quantidade']} unidades (mínimo: {produto['estoque_minimo']})")
            prateleira = input("Qual prateleira deseja consultar para este produto? ")
            total_prateleira = LER_INTEIRO(f"Quantas unidades estão na prateleira {prateleira}? ", 0)
            encontrou = False
            for produto in PRODUTOS:
                if produto.get("prateleira") == prateleira:
                    encontrou = True
                    produto["quantidade"] += total_prateleira
                    SALVAR_ESTOQUE()
                    print("total na prateleira:", total_prateleira, "unidade(s) adicionadas ao estoque.")
                else:
                    print("Nenhum produto encontrado na prateleira especificada.")


def GERAR_RELATORIO():
    print()
    print("Relatório de produtos:")
    for produto in PRODUTOS:
        MOSTRAR_PRODUTO(produto)
        print("-" * 30)


def ALTERAR_PRECO(produto):
    novo_preco = LER_PRECOS("Digite o novo preço de venda (R$): ")
    produto["preco"] = novo_preco
    SALVAR_ESTOQUE()
    print("Preço atualizado para R$", novo_preco)


def EXCLUIR_PRODUTO(produto):
    PRODUTOS.remove(produto)
    SALVAR_ESTOQUE()
    print("Produto excluído do estoque.")


def CONSULTAR_PRODUTO():
    codigo = input("Digite o código do produto para consulta: ")
    produto = BUSCAR_PRODUTO(codigo)
    if produto:
        FICHA_PRODUTO(produto)
        return produto
    else:
        print("Produto não encontrado.")
        return None


def ATUALIZAR_PRODUTO():
    produto = CONSULTAR_PRODUTO()
    if produto:
        print("O que deseja fazer com este produto?")
        print("[1] Registrar entrada (chegou mercadoria)")
        print("[2] Registrar saída (venda)")
        print("[3] Alterar preço")
        print("[4] Excluir produto")
        print("[5] Voltar ao menu principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            REGISTRAR_ENTRADA(produto)
        elif opcao == "2":
            REGISTRAR_VENDA(produto)
        elif opcao == "3":
            ALTERAR_PRECO(produto)
        elif opcao == "4":
            EXCLUIR_PRODUTO(produto)
        elif opcao == "5":
            return
        else:
            print("Opção inválida.")


def RELATORIO_GERAL():
    print()
    print("Relatório geral de produtos:")
    for produto in PRODUTOS:
        MOSTRAR_PRODUTO(produto)
        print("-" * 30)


#OPCAO 18 - DESFAZER ULTIMA ALTERACAO
def DESFAZER_ALTERACAO():
    if HISTORICO:
        ultima_acao = HISTORICO.pop()
        codigo = ultima_acao["codigo"]
        produto = BUSCAR_PRODUTO(codigo)
        if produto:
            if ultima_acao["acao"] == "entrada":
                produto["quantidade"] -= ultima_acao["quantidade"]
                print(f"Desfeita a entrada de {ultima_acao['quantidade']} unidade(s) do produto {produto['nome']}.")
            elif ultima_acao["acao"] == "venda":
                produto["quantidade"] += ultima_acao["quantidade"]
                print(f"Desfeita a venda de {ultima_acao['quantidade']} unidade(s) do produto {produto['nome']}.")
            SALVAR_ESTOQUE()
        else:
            print("Produto não encontrado para desfazer a alteração.")
    else:
        print("Não há alterações para desfazer.")


#OPCAO 19 - HISTORICO DE ALTERACOES
def MOSTRAR_HISTORICO():
    if HISTORICO:
        print()
        print("Histórico de alterações:")
        for acao in HISTORICO:
            print(f"Ação: {acao['acao']}, Código: {acao['codigo']}, Nome: {acao['nome']}, Quantidade: {acao['quantidade']}")
    else:
        print("Não há histórico de alterações.")


#OPCAO 20 - PEDIR REPOSICAO
def PEDIR_REPOSICAO():
    print()
    print("Produtos abaixo do estoque mínimo:")
    for produto in PRODUTOS:
        if produto["quantidade"] < produto["estoque_minimo"]:
            print(f"{produto['nome']} - Estoque atual: {produto['quantidade']} unidades (mínimo: {produto['estoque_minimo']})")
            if produto not in FILA_REPOSICAO:
                FILA_REPOSICAO.append(produto)
                print(f"Produto {produto['nome']} adicionado à fila de reposição.")
            else:
                print(f"Produto {produto['nome']} já está na fila de reposição.")
    if not FILA_REPOSICAO:
        print("Nenhum produto precisa de reposição no momento.")


#OPCAO 21 - RECEBER REPOSICAO
def RECEBER_REPOSICAO():
    if FILA_REPOSICAO:
        print()
        print("Produtos na fila de reposição:")
        for produto in FILA_REPOSICAO:
            print(f"{produto['nome']} - Estoque atual: {produto['quantidade']} unidades (mínimo: {produto['estoque_minimo']})")
            entrada = LER_INTEIRO(f"Quantas unidades de {produto['nome']} chegaram? ", 1)
            produto["quantidade"] += entrada
            SALVAR_ESTOQUE()
            REGISTRAR_HISTORICO("entrada", produto, entrada)
            print(f"Entrada registrada: {entrada} unidade(s) do produto {produto['nome']}.")
        FILA_REPOSICAO.clear()
    else:
        print("Não há produtos na fila de reposição.")


#OPCAO 22 - VER FILA DE REPOSICAO
def VER_FILA_REPOSICAO():
    if FILA_REPOSICAO:
        print()
        print("Fila de reposição:")
        for produto in FILA_REPOSICAO:
            print(f"{produto['nome']} - Estoque atual: {produto['quantidade']} unidades (mínimo: {produto['estoque_minimo']})")
    else:
        print("Não há produtos na fila de reposição.")


def MAIN():
    CARREGAR_ESTOQUE()
    while True:
        EXIBIR_MENU()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            produto = CONSULTAR_PRODUTO()
            if produto:
                REGISTRAR_ENTRADA(produto)
        elif opcao == "2":
            produto = CONSULTAR_PRODUTO()
            if produto:
                REGISTRAR_VENDA(produto)
        elif opcao == "3":
            CONSULTAR_PRODUTO()
        elif opcao == "4":
            print("Saindo do programa.")
            break
        elif opcao == "5":
            CADASTRAR_PRODUTO()
        elif opcao == "6":
            INVENTARIO_PRATELEIRA()
        elif opcao == "7":
            RELATORIO_GERAL()
        elif opcao == "8":
            ATUALIZAR_PRODUTO()
        elif opcao == "9":
            GRAFICO_ESTOQUE()
        elif opcao == "10":
            DESFAZER_ALTERACAO()
        elif opcao == "11":
            MOSTRAR_HISTORICO()
        elif opcao == "12":
            PEDIR_REPOSICAO()
        elif opcao == "13":
            RECEBER_REPOSICAO()
        elif opcao == "14":
            VER_FILA_REPOSICAO()
        else:
            print("Opção inválida. Tente novamente.")
if __name__ == "__main__":
    MAIN()