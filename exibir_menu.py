from classPessoaFisica import PessoaFisica
from conta import Conta


def exibir_menu():
    print(
        """
====== MENU ======
[1] Cadastrar cliente
[2] Abrir conta
[3] Depositar
[4] Sacar
[5] Listar contas
[6] Ver extrato
[7] Gerar relatório
[0] Sair
"""
    )
    return input("Escolha uma opção: ").strip()


def selecionar_conta(cliente):
    if not cliente.contas:
        print("Cliente não possui conta.")
        return None

    if len(cliente.contas) == 1:
        return cliente.contas[0]

    print("\nContas do cliente:")
    for i, conta in enumerate(cliente.contas):
        print(f"[{i+1}] Conta {conta.numero_conta}")

    while True:
        try:
            escolha = int(input("Escolha uma conta: "))
            if 1 <= escolha <= len(cliente.contas):
                return cliente.contas[escolha - 1]
            else:
                print("Opção inválida.")
        except ValueError:
            print("Entrada inválida.")


clientes = []

while True:
    opcao = exibir_menu()

    if opcao == "1":
        nome = input("Nome: ").strip()
        cpf = input("CPF: ").strip()
        data_de_nascimento = input("Data de nascimento (dd/mm/aaaa): ").strip()
        cliente = PessoaFisica(nome, data_de_nascimento, cpf)
        clientes.append(cliente)
        print(f"\nCliente {nome} cadastrado com sucesso!\n")

    elif opcao == "2":
        cpf = input("CPF do cliente: ").strip()
        cliente = next((c for c in clientes if c.cpf == cpf), None)
        if cliente:
            if not cliente.contas:
                conta = Conta(cliente)
                print(f"\nConta {conta.numero_conta} criada para {cliente.nome}.\n")
            else:
                print("Cliente já possui uma conta.")
        else:
            print("Cliente não encontrado.")

    elif opcao == "3":
        cpf = input("CPF do cliente: ").strip()
        cliente = next((c for c in clientes if c.cpf == cpf), None)
        if cliente:
            conta = selecionar_conta(cliente)
            if conta:
                try:
                    valor_str = input("Valor para depósito: R$").replace(",", ".")
                    valor = float(valor_str)
                    conta.depositar(valor)
                except ValueError:
                    print("Valor inválido. A operação foi cancelada.")
        else:
            print("Cliente não encontrado.")

    elif opcao == "4":
        cpf = input("CPF do cliente: ").strip()
        cliente = next((c for c in clientes if c.cpf == cpf), None)
        if cliente:
            conta = selecionar_conta(cliente)
            if conta:
                try:
                    valor_str = input("Valor para saque: R$").replace(",", ".")
                    valor = float(valor_str)
                    conta.sacar(valor)
                except ValueError:
                    print("Valor inválido. A operação foi cancelada.")
        else:
            print("Cliente não encontrado.")

    elif opcao == "5":
        if not clientes:
            print("Nenhum cliente cadastrado.")
        else:
            print("\n=== LISTA DE CONTAS EXISTENTES ===")
            for cliente in clientes:
                if cliente.contas:
                    for conta in cliente.contas:
                        print(
                            f"Cliente: {cliente.nome} | "
                            f"CPF: {cliente.cpf} | "
                            f"Conta: {conta.numero_conta} | "
                            f"Saldo: R${conta.saldo:.2f}"
                        )
                else:
                    print(
                        f"Cliente: {cliente.nome} | CPF: {cliente.cpf} | Sem contas cadastradas."
                    )

    elif opcao == "6":
        cpf = input("CPF do cliente: ").strip()
        cliente = next((c for c in clientes if c.cpf == cpf), None)
        if cliente:
            conta = selecionar_conta(cliente)
            if conta:
                conta.exibir_extrato()
        else:
            print("Cliente não encontrado.")

    elif opcao == "7":
        print("\n=== RELATÓRIO COMPLETO DE TODAS AS CONTAS E CLIENTES ===")
        for cliente in clientes:
            print(f"\nCliente: {cliente.nome} | CPF: {cliente.cpf}")
            if not cliente.contas:
                print("Nenhuma conta cadastrada.")
                continue
            for conta in cliente.contas:
                print(f"  Conta: {conta.numero_conta}")
                transacoes = list(conta.historico.gerar_relatorio())
                if not transacoes:
                    print("    Nenhuma transação registrada.")
                else:
                    for t in transacoes:
                        print(f"    {t}")

    elif opcao == "0":
        print("Encerrando o sistema. Até logo!")
        break

    else:
        print("Opção inválida. Tente novamente.")
