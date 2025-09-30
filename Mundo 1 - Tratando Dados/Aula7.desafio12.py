#Lleia preço e mostre o preço com 5 % de desocnto também
preco = float(input("Digite o preço do produto: "))
desconto = (5 * preco)/ 100
precofinal= preco - desconto

print("O valor original é {}, e com 5% de desconto fica R${}" .format(preco, precofinal))
