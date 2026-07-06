nome = 'Thais'
altura = 1.55
peso = 70.2
imc = peso / altura**2
magreza = imc <= 18.5
normal = imc >= 18.5
sobrepeso = imc >=25 
obesidade_I = imc >= 30
obesidade_II = imc >= 35
obesidade_III = imc >= 40

print('Nome:', nome)
print('Altura:', altura)
print('Peso:', peso)
print('IMC', imc)
print('Magreza', magreza)
print('Sobrepeso', sobrepeso)
print('Obesidade I', obesidade_I)
print('Obesidade II', obesidade_II)
print('Obesidade III', obesidade_III)