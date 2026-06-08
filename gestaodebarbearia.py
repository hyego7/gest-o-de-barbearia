'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# Sistema de Gestão de Barbearia

fila_clientes = []

servicos = {
    1: ("Corte", 25.0),
    2: ("Barba", 15.0),
    3: ("Sobrancelha", 10.0),
    4: ("Pigmentação", 20.0)
}

total_clientes = 0
total_servicos = 0
faturamento = 0

while True:
    print("\n=== BARBEARIA ===")
    print("1 - Adicionar cliente")
    print("2 - Atender cliente")
    print("3 - Ver fila")
    print("4 - Encerrar")

    opcao = input("Opção: ")

    if opcao == "1":
        nome = input("Nome do cliente: ")

        lista_servicos = []

        while True:
            print("\nServiços:")
            for codigo, (nome_serv, preco) in servicos.items():
                print(f"{codigo} - {nome_serv} (R$ {preco:.2f})")

            escolha = input(
                "Escolha um serviço (0 para finalizar): "
            )

            if escolha == "0":
                break

            try:
                escolha = int(escolha)

                if escolha in servicos:
                    lista_servicos.append(servicos[escolha])
                    print("Serviço adicionado!")
                else:
                    print("Código inválido!")

            except ValueError:
                print("Digite apenas números!")

        fila_clientes.append({
            "nome": nome,
            "servicos": lista_servicos
        })

        print(f"Cliente {nome} adicionado à fila!")

    elif opcao == "2":
        if not fila_clientes:
            print("Fila vazia!")
        else:
            cliente = fila_clientes.pop(0)

            valor_total = 0

            print(f"\nAtendendo {cliente['nome']}")

            for servico, preco in cliente["servicos"]:
                print(f"- {servico}: R$ {preco:.2f}")
                valor_total += preco
                total_servicos += 1

            faturamento += valor_total
            total_clientes += 1

            print(f"Total: R$ {valor_total:.2f}")

    elif opcao == "3":
        if not fila_clientes:
            print("Fila vazia!")
        else:
            print("\nFila:")
            for i, cliente in enumerate(fila_clientes, start=1):
                print(f"{i} - {cliente['nome']}")

    elif opcao == "4":
        print("\n=== RELATÓRIO FINAL ===")
        print(f"Clientes atendidos: {total_clientes}")
        print(f"Serviços realizados: {total_servicos}")
        print(f"Faturamento: R$ {faturamento:.2f}")
        break

    else:
        print("Opção inválida!")