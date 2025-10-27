
numero_secreto = 27


tentativas = 5


for tentativa in range(1, tentativas + 1):
   
    palpite = int(input(f"Tentativa {tentativa} de {tentativas}. Tente adivinhar o número: "))
    
    
    if palpite == numero_secreto:
        print("Parabéns! Você acertou o número secreto!")
        break  
    elif palpite < numero_secreto:
        print("O número secreto é maior. Tente novamente!")
    else:
        print("O número secreto é menor. Tente novamente!")

if palpite != numero_secreto:
    print(f"Você perdeu! O número secreto era {numero_secreto}.")
