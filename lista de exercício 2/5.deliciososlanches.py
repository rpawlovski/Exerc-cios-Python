# Lista de itens do menu
menu = {
    1: ("Hot dog", 11.20),
    2: ("Hamburguer", 16.60),
    3: ("Cheeseburguer", 22.00),
    4: ("Refrigerante em lata", 8.00),
    5: ("Batatas fritas", 32.50),
    6: ("Misto quente", 13.00),
    7: ("Sucos naturais", 8.00)
}

nome = input("Digite o nome do cliente: ")
total = 0

print("\nMenu:")
for codigo, (item, preco) in menu.items():
    print(f"{codigo:02d} - {item} - R$ {preco:.2f}")

print("\nDigite a quantidade de cada item pedido:")

for codigo, (item, preco) in menu.items():
    qtd = int(input(f"{item}: "))
    total += qtd * preco

print(f"\nCliente: {nome}")
print(f"Total da compra: R$ {total:.2f}")
        