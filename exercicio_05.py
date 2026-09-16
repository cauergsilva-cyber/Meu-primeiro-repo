numero = int(input("Digite o número para a tabuada: "))

#para i de 1 ate 10 faca
# Repeir 10 vezes as instruçoes dentro do para-faca
#FIMPARA

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")

    # i = para contar passos, que vai de 1 a 10
    # o i ele funciona como passo, como uma tabuada, ele vai multiplicando o numero que o usuario digitou por 1, depois por 2, depois por 3 e assim por diante até 10.
    # ele vai repetir 10 vezes, e cada vez que ele repete ele vai multiplicando o numero digitado pelo usuario por i, que vai de 1 a 10.
    # a cada vez que ele anda ele muda o seu valor, passo 1 ele vez 1x1 depois o i vira 2 e fica 1x2, esse (1) é o numero que o usuario digitou, e o (i) é o passo que ele vai multiplicando, e assim por diante até 10.
    