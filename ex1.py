
import string

nome = string.capwords(input("Qual é o teu nome? "))      
idade = int(input("Quantos anos tens? "))
               
numero1 = int(input("Introduz um número: "))
numero2 = int(input("Introduz outro número: "))
resultado = numero1 / numero2

print("\nOlá,", nome + "!")
print("Tens", idade, "anos.")
print("O resultado da divisão é:", resultado)
print("Foi um prazer falar contigo!")