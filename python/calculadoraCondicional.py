print("---**---**---**---")
print("*MI CALCULADORA*")
print("---**---**---**---")
while True:
    print("")
    print("¿Que operacion estas realizando?")
    print("1.Sumar")
    print("2.Restar")
    print("3.Multiplicacion")
    print("4.Divicion") 
    print("Salir")
    print("---**---**---**---")
    opcion=input("Elige una opcion:")
    if opcion=="1":
        num1=input("ingresa el primer numero")
        num1=int(num1)
        num2=input("ingresa el segundo numero")
        num2=int(num2)
        print("El resutado de la suma es:", num1 + num2)

    elif opcion=="2":
        num1=input("ingresa el primer numero")
        num1=int(num1)
        num2=input("ingresa el segundo numero")
        num2=int(num2)
        print ("El resultado de la resta es:",num1-num2)

    elif opcion=="3":
        num1=input("ingresa el primer numero")
        num1=int(num1)
        num2=input("imgresa el segundo numero")
        num2=int(num2)
        print ("El resultado de la multiplicacion es:",num1*num2)

    elif opcion=="4":
        num1=input("ingresa el primer numero")
        num1=int(num1)
        num2=input("ingresa el segundo numero")
        num2=int(num2)     
        print ("El resultado de la divicion es:",num1/num2)

    elif opcion=="5":
        print("¡Gracias por usar la calculadora!")
        break

    else:
        print("Opcion incorrecta. Intenta nuevamente.") 

print("---**---**---**---") 
print("    ¡HASTA PORNTO¡    ")
print("---**---**---**---")
    



