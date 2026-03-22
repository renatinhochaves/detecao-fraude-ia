# 🛡️ Sistema de Detecção de Fraudes Bancárias com IA

Este projeto utiliza Machine Learning (Algoritmo Isolation Forest) para identificar transações financeiras suspeitas com base em comportamento anômalo de valor e horário.

## 🚀 Como funciona
O modelo analisa o padrão das transações e classifica como "anomalia" aquelas que fogem drasticamente da média (ex: valores muito altos em horários de madrugada).

### Tecnologias Utilizadas:
* **Python 3.10+**
* **Pandas**: Manipulação de dados.
* **Scikit-Learn**: Motor de Inteligência Artificial.
* **Matplotlib**: Geração de gráficos de dispersão.

## 📊 Resultado Visual
O sistema gera um gráfico automático onde os pontos **vermelhos** representam tentativas de fraude detectadas pela IA.

![Resultado da Análise](resultado_fraude.png)

## 🛠️ Como rodar o projeto
1. Clone o repositório
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute o comando: `python app.py`