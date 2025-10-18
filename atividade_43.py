# Contador de Cliques em um Botão (Simulado)
# Simule um contador que pergunte quantas vezes o botão foi clicado e mostre mensagens como “Clique 1 registrado”, “Clique 2 registrado” até o número informado.
clique = int(input("Digite quantas vezes quer cliqua no botão: "))
for contador in range(1,clique +1):
    print(f"Clique {contador} resgistrado.")
print("Fim!")
