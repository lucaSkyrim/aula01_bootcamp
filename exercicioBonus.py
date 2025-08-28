print ("\t\t\tQuestão: Cálculo de Bônus com Entrada do Usuário");

nome = input("Insira o seu nome: \n")

salario = float(input("Insira o valor do seu salário: \n"));

bonus = float(input("Insira o valor do seu bônus: \n"));

kpi = (1000 + salario * bonus)

message = "Olá " + nome + " O seu bônus foi de: " + str(kpi)

print (message)





