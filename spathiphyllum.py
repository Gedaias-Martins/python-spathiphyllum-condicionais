# Solicita o nome da planta ao usuário
planta = input("Digite o nome da planta: ")

# Verifica as condições de maiúsculas/minúsculas exatas
if planta == "Spathiphyllum":
    print("Yes - Spathiphyllum is the best plant ever!")
elif planta == "spathiphyllum":
    print("No, I want a big Spathiphyllum!")
else:
    print("Spathiphyllum! Not " + planta + "!")
