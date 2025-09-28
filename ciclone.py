# Sistema de Controle de Acesso a um Parque de Diversões

altura = float(input("qual sua altura: "))
creditos = int(input("Digite seus creditos: "))

if altura > 1.37 and creditos > 10:
  print("Aproveite o passeio!")

elif altura < 1.37 and creditos > 10:
  print("Voce nao e alto o suficiente para andar")

elif altura > 1.37 and creditos < 10:
  print("Voce nao tem creditos suficientes")

else:
  print("Voce nao tem nenhum dos requisitos")