import numpy as np

#Funcion para calcular el retorno procetnual diario.
#  Ej (Si ayer BTC valía 100, Hoy vale 105 ) -- (105/100)−1=0.05=5%
def calculate_returns(df):
    df['returns'] = df['price'].pct_change()
    #primer valor NaN porque no tiene con que compararlo.
    return df 


#Calculamos el producto acumalado 
#Ej: Invirtiendo 1usd si los retornos fueron [5% ,-2% ,3%].
# Dia 1 [1*1.05 = 1.05] Dia 2 [1.05*0.98 = 1.029] Dia3 [1.029*1.03 = 1.059 aprox] 

def cumulative_returns(df):
    df['cumulative'] = (1 + df['returns']).cumprod()

    # NOTA : Si cumulative termina en 1.30 serian +30% retorno acumulado.
    # Si termina en 0.80 reflejaria -20% pérdida acumulada.
    return df


#Desviacion estandar de los retornos 
def calculate_volatility(df):
    #Si volatilidad anual = 0.60 -- El activo puede moverse ±60% anual típico.
    return df['returns'].std() * np.sqrt(252) # el mercado tiene 252 dias

#Caida maxima desde un pico anterior
def calculate_max_drawdown(df):
    cumulative = df['cumulative']
    peak = cumulative.cummax() #Calculamos maximo acumulado
    drawdown = (cumulative - peak) / peak
    #SI Max Drawdown = -0.45 quiere decir En algún momento perdió 45% desde su máximo. 
    return drawdown.min()