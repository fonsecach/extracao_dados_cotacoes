import httpx
from datetime import datetime
import pandas as pd

def get_bitcon_data():
    url = "https://api.coinbase.com/v2/prices/spot"

    response = httpx.get(url)

    data = response.json()


    df = pd.DataFrame(
        {
            "preco": data["data"]["amount"],
            "ativo": data["data"]["base"],
            "moeda": data["data"]["currency"],
            "horario_coleta": [datetime.now()],
        }
    )

    return df
