#Função que retorna mais de um valor
def operações(n1,n2):
    return n1*n2,n1+n2,n1-n2,n2-n1

a=float(input('Entre com um valor: '))
b=float(input('Entre com um valor: '))
resultado = operações(a,b)
print(resultado)