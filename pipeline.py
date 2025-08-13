from get_bitcon import get_bitcon_data
from get_commodities import get_commodities_data
import pandas as pd

def consolidate_data():

    df = pd.concat([get_bitcon_data(), get_commodities_data()], ignore_index=True)
    return df

print(consolidate_data())