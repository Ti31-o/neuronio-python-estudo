"""Parte 2 do neurônio do reel: o treinamento.

Aqui ninguém escolhe os pesos na mão. O neurônio começa zerado,
prevê entregas fictícias, erra, e ajusta pesos e bias sozinho
(gradiente descendente) até aprender que trânsito é o sinal
que mais pesa no atraso.
"""
import math, random

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

random.seed(42)
# 200 entregas fictícias: [chuva, trânsito, muitos volumes] -> atrasou?
# Regra escondida (o neurônio não sabe): trânsito pesa mais.
dados = []
for _ in range(200):
    x = [random.randint(0,1) for _ in range(3)]
    risco = 1.5*x[0] + 2.5*x[1] + 1.0*x[2] - 2.5
    y = 1 if random.random() < sigmoide(risco) else 0
    dados.append((x, y))

pesos, bias, lr = [0.0, 0.0, 0.0], 0.0, 0.5
for epoca in range(301):
    for x, y in dados:
        prev = sigmoide(sum(a*b for a,b in zip(x,pesos)) + bias)
        erro = prev - y
        for i in range(3):
            pesos[i] -= lr * erro * x[i] / len(dados)
        bias -= lr * erro / len(dados)
    if epoca in (0, 49, 299):
        acertos = sum((sigmoide(sum(a*b for a,b in zip(x,pesos))+bias) > .5) == bool(y) for x,y in dados)
        print(f"após {epoca+1:3} época(s)  pesos={[round(p,2) for p in pesos]}  bias={bias:.2f}  acertos={acertos}/200")

print("\nO que ele aprendeu sozinho: trânsito (peso maior) > chuva > volumes.")
for nome, x in [("Dia tranquilo",[0,0,0]),("Só trânsito",[0,1,0]),("Tudo contra",[1,1,1])]:
    print(f"{nome:15} -> chance de atraso: {sigmoide(sum(a*b for a,b in zip(x,pesos))+bias):.1%}")
