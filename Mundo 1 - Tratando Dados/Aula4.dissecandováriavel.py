#Dissecando uma váriavel

a= input("Digite algo: ")
print('Você digitou "\033[1;31m{}\033[m" ' . format(a))
print('O tipo é : ' , type(a))
print('Só tem espaço?  ' , a.isspace()) 
print('É número?  ' , a.isnumeric()) 
print('É alfabetico? ', a.isalpha())
print('É alfanumérico? ', a.isalnum())
print('Está em MAIÚSCULO? ', a.isupper())
print('Está em minúsculo? ', a.islower())
print('Está captalizada? ', a.istitle())