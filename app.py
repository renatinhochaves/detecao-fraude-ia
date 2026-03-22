import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import numpy as np

np.random.seed(42)
normais = np.random.normal(loc=100, scale=20, size=(100, 2))
fraudes = np.random.uniform(low=200, high=300, size=(5, 2))

dados = np.vstack([normais, fraudes])
df = pd.DataFrame(dados, columns=['Valor_Transacao', 'Hora_do_Dia'])

modelo = IsolationForest(contamination=0.05)
df['resultado'] = modelo.fit_predict(df)

plt.figure(figsize=(10, 6))
cores = {1: 'blue', -1: 'red'}
plt.scatter(df['Valor_Transacao'], df['Hora_do_Dia'], c=df['resultado'].map(cores))

plt.title('Detector de Fraude Bancaria - IA')
plt.xlabel('Valor (R$)')
plt.ylabel('Hora (0-24h)')

plt.savefig('resultado_fraude.png')
plt.show()

print("Imagem salva como 'resultado_fraude.png'")

fraudes_detectadas = df[df['resultado'] == -1]
fraudes_detectadas.to_csv('relatorio_fraudes.csv', index=False)
print("Relatorio gerado: relatorio_fraudes.csv")