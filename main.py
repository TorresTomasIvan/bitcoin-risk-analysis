from src.data_loader import get_bitcoin_data, get_sp500_data
from src.metrics import (
    calculate_returns,
    cumulative_returns,
    calculate_volatility,
    calculate_max_drawdown
)

def main():
    btc = get_bitcoin_data()
    sp500 = get_sp500_data()

    # Calcular métricas BTC
    btc = calculate_returns(btc)
    btc = cumulative_returns(btc)

    # Calcular métricas SP500
    sp500 = calculate_returns(sp500)
    sp500 = cumulative_returns(sp500)

    print("\n--- BITCOIN ---")
    print("Volatility:", calculate_volatility(btc))
    print("Max Drawdown:", calculate_max_drawdown(btc))

    print("\n--- S&P 500 ---")
    print("Volatility:", calculate_volatility(sp500))
    print("Max Drawdown:", calculate_max_drawdown(sp500))


if __name__ == "__main__":
    main()