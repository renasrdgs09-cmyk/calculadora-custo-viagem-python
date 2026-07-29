distancia = float(input('Qual a distância da viagem: '))

if distancia <= 200:
    preço = distancia * 0.50
    print('Você esta começando uma viagem de \033[36m{}KM\033[m. \nO preço da sua passagem é de \033[32mR${:.2f}'.format(distancia, preço))
else:
    preço = distancia * 0.45
    print('Você esta começando uma viagem de \033[36m{}KM\033[m. \nO preço da sua passagem é de \033[32mR${:.2f}'.format(distancia, preço))
