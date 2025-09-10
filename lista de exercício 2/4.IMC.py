P= float(input("informe o seu peso: "))
A=  float(input("informe a sua altura em metros:"))
IMC = P/ (A * A)
if IMC < 26:
    print("Seu IMC é: ", IMC, "Você está com o peso normal")
elif IMC >= 26 and IMC < 30:
    print("Seu IMC é: ", IMC, "Você está obeso")
elif IMC >= 30:
    print("Seu IMC é: ", IMC, "Você está com obesidade mórbida")
     
