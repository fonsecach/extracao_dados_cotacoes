import yfinance as yf
import pandas as pd
from datetime import datetime

def get_commodities_data():
    tickers = {
        'GC=F': 'Gold',
        'CL=F': 'Oil', 
        'SI=F': 'Silver'
    }
    
    all_data = []
    
    for ticker, name in tickers.items():
        ticker_data = yf.Ticker(ticker).history(period='1d', interval='1m')
        if not ticker_data.empty:
            latest_price = ticker_data['Close'].iloc[-1]
                
        # Adiciona os dados no formato esperado
        all_data.append(
            {
                "preco": latest_price,
                "ativo": name,
                "moeda": "USD",  # Commodities geralmente são em USD
                "horario_coleta": datetime.now(),
            }
        )

    
    # Cria o DataFrame com a estrutura esperada
    df = pd.DataFrame(all_data)
    
    return df