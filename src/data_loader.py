#Improtamos librerias necesarias para la extracion de Datos.
import pandas as pd
from pycoingecko import CoinGeckoAPI
import yfinance as yf
from datetime import datetime, timedelta

#Creamos las Funciones de Extracion de Datos

#Queremos obtener los precios de bitcoin en los ultimos 365 dias (Api - coinGecko)
def get_bitcoin_data(days=365):

    #Realizamos Resquest a la API
    cg = CoinGeckoAPI()
    data = cg.get_coin_market_chart_by_id('bitcoin','usd',days)

    #Creamos los dataframes correspondientes.
    prices = data['prices'] # Extraemos solo los precios.
    df = pd.DataFrame(prices, columns=['timestamp','price'])
    df['date'] = pd.to_datetime(df['timestamp'], unit='ms') # Formateamos las fechas de ms a Fecha real
    df = df[['date','price']]
    df.set_index('date',inplace=True)

    return df


#Queremos obtener los precios de S&P500 en los ultimos 365 dias (Api - yFinance)

def get_sp500_data(days=365):

    end_date = datetime.today()
    start_date = end_date - timedelta(days=days)
    sp500 = yf.download("^GSPC",start=start_date, end=end_date)

    df = sp500['Close']

    #si viene con multiIndex
    if isinstance(df, pd.DataFrame):
        df = df.iloc[:, 0]
    df = df.to_frame(name='price')
    df.index.name = 'date'
    


    return df