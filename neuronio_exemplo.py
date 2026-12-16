"""Um neurônio artificial, igual ao do reel: z = soma(w*x) + b, y = sigmoide(z).

Exemplo: decidir se uma entrega vai atrasar, com 3 sinais de entrada.
Os pesos dizem quanto cada sinal importa. A saída y fica entre 0 e 1:
perto de 1 = provavelmente atrasa; perto de 0 = provavelmente chega no prazo.
"""

import math


def sigmoide(z):
    """Comprime qualquer número para o intervalo entre 0 e 1."""
    return 1 / (1 + math.exp(-z))


def neuronio(entradas, pesos, bias):
    z = sum(x * w for x, w in zip(entradas, pesos)) + bias
    return sigmoide(z)


# Entradas (0 = não, 1 = sim): [chuva forte, trânsito pesado, muitos volumes]
# Pesos: trânsito pesa mais (2.0), chuva pesa 1.5, volumes pesam 1.0.
# Bias negativo (-2.5) = o neurônio começa "otimista": precisa de sinais
# fortes para concluir que vai atrasar.
pesos = [1.5, 2.0, 1.0]
bias = -2.5

cenarios = [
    ("Dia tranquilo", [0, 0, 0]),
    ("Só chuva", [1, 0, 0]),
    ("Chuva + trânsito", [1, 1, 0]),
    ("Tudo contra", [1, 1, 1]),
]

for nome, entradas in cenarios:
    y = neuronio(entradas, pesos, bias)
    print(f"{nome:16} entradas={entradas} -> chance de atraso: {y:.1%}")
