from flask import Flask, render_template, request, jsonify
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)

# Dados de exemplo - depois você substitui pelos seus dados reais
dados_exemplo = [
    {'Nome': 'João Silva', 'Tema': 'Informática', 'Tipo Teste': 'Teórico', 'Porcentagem': 85, 'Data': '2024-01-15', 'Tempo': 120},
    {'Nome': 'Maria Santos', 'Tema': 'Digitação', 'Tipo Teste': 'Digitação', 'Porcentagem': 92, 'Data': '2024-01-15', 'Tempo': 60},
    {'Nome': 'Pedro Costa', 'Tema': 'Controle de Acesso', 'Tipo Teste': 'Teórico', 'Porcentagem': 78, 'Data': '2024-01-16', 'Tempo': 150},
    {'Nome': 'Ana Oliveira', 'Tema': 'Monitoramento', 'Tipo Teste': 'Teórico', 'Porcentagem': 88, 'Data': '2024-01-16', 'Tempo': 140},
    {'Nome': 'Carlos Souza', 'Tema': 'Digitação', 'Tipo Teste': 'Digitação', 'Porcentagem': 95, 'Data': '2024-01-17', 'Tempo': 55},
    {'Nome': 'Fernanda Lima', 'Tema': 'Informática', 'Tipo Teste': 'Teórico', 'Porcentagem': 82, 'Data': '2024-01-17', 'Tempo': 130}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/dados')
def get_dados():
    return jsonify(dados_exemplo)

@app.route('/api/estatisticas')
def get_estatisticas():
    df = pd.DataFrame(dados_exemplo)
    
    estatisticas = {
        'total_colaboradores': df['Nome'].nunique(),
        'total_testes': len(df),
        'media_geral': df['Porcentagem'].mean(),
        'melhor_nota': df['Porcentagem'].max(),
        'menor_nota': df['Porcentagem'].min()
    }
    
    return jsonify(estatisticas)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)