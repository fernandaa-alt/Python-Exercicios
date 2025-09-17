a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))
c = float(input("Terceiro número: "))

if a < b and a < c:
    print(f"Menor número: {a}")
elif b < a and b < c:
    print(f"Menir número: {b}")
elif c < a and c < b:
    print(f"Menor número: {c}")
elif a == b == c:
    print("Números iguais")