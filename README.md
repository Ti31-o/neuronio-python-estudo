# Neurônio artificial em Python (projeto de estudo)

Projeto de estudo para entender, sem bibliotecas de machine learning, como funciona um neurônio artificial: entradas ponderadas, bias e função de ativação sigmoide.

z = soma(w * x) + b
y = sigmoide(z) = 1 / (1 + e^-z)

## Arquivos

- `neuronio_exemplo.py` — neurônio com pesos escolhidos à mão, estimando a chance de uma entrega atrasar (chuva, trânsito, muitos volumes).
- `neuronio_treinamento.py` — o mesmo neurônio aprendendo sozinho: começa com pesos zerados, vê 200 entregas fictícias e ajusta pesos e bias por gradiente descendente. Ao final, aprende que trânsito pesa mais que chuva, que pesa mais que volumes.

## Como rodar

python3 neuronio_exemplo.py
python3 neuronio_treinamento.py

Dados fictícios, apenas para estudo — não é um modelo de produção nem experiência profissional com machine learning.
