nome = input("Digite seu nome: ")

idade = int(input("Digite sua idade: "))

print("\nOlá,", nome, "!")

if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")



ano_nascimento = 2026 - idade
print("Você nasceu aproximadamente em:", ano_nascimento)