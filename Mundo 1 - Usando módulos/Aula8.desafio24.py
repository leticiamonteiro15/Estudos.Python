#crie unm programa que leia o nome da cidade, e ele vai te dizer se começa ou não com a palavra "santo"
cidade= str(input('Digite uma cidade: ')).strip()
print(cidade[0:5].upper() == 'SANTO')
