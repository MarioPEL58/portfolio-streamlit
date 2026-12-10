from __future__ import annotations

import numpy as np
import pandas as pd
# import streamlit as st


TRADING_DAYS = 252


def calculate_efficient_frontier(
    closes: pd.DataFrame,
    current_weights: pd.Series,
    num_portfolios: int = 50_000,
    use_risk_free: bool = False,
    risk_free_rate: float = 0.0,
    seed: int = 42,
):
    """
    Simulazione Monte Carlo rischio/rendimento.

    Parameters
    ----------
    closes:
        Prezzi storici degli asset.
        Devono essere già convertiti in EUR.

    current_weights:
        Series indicizzata per ticker contenente
        i pesi del portafoglio corrente.

    num_portfolios:
        Numero di portafogli casuali da simulare.

    use_risk_free:
        Se True, lo Sharpe viene calcolato sottraendo
        il risk free rate.

    risk_free_rate:
        Tasso risk free annualizzato espresso
        in forma decimale.
        Esempio: 0.02 = 2%.

    seed:
        Seed della simulazione Monte Carlo.

    Returns
    -------
    dict oppure None
    """

    # ========================================================
    # Controlli iniziali
    # ========================================================

    if closes is None or closes.empty:
        return None

    if current_weights is None or current_weights.empty:
        return None

    if num_portfolios <= 0:
        return None

    # ========================================================
    # Asset utilizzabili
    # ========================================================

    assets = [
        ticker
        for ticker in current_weights.index
        if (
            ticker in closes.columns
            and current_weights[ticker] > 0
        )
    ]

    if len(assets) < 2:
        return None

    # ========================================================
    # Prezzi
    # ========================================================

    prices = (
        closes[assets]
        .copy()
        .replace(
            [np.inf, -np.inf],
            np.nan,
        )
    )

    # Periodo comune a tutti gli asset
    prices = prices.dropna(
        how="any"
    )

    
    if prices.empty or len(prices) < 2:
        return None

    # ========================================================
    # Rendimenti giornalieri
    # ========================================================

    returns = (
        prices
        .pct_change(fill_method=None)
        .dropna(how="any")
    )
    
    if returns.empty:
        return None

    # ========================================================
    # Parametri annualizzati
    # ========================================================

    mean_returns = (
        returns.mean()
        * TRADING_DAYS
    )

    cov_matrix = (
        returns.cov()
        * TRADING_DAYS
    )
    
    # ========================================================
    # Single asset stats
    # ========================================================
    asset_stats = pd.DataFrame(
        {
            "Return": mean_returns,
            "Volatility": np.sqrt(
                np.diag(cov_matrix)
            ),
        }
    )
    
    asset_stats["Sharpe"] = (
        asset_stats["Return"]
        / asset_stats["Volatility"]
    )
    # ========================================================
    # Monte Carlo
    # ========================================================

    num_assets = len(assets)

    rng = np.random.default_rng(
        seed
    )

    weights_matrix = rng.random(
        (
            num_portfolios,
            num_assets,
        )
    )

    weights_matrix /= (
        weights_matrix.sum(
            axis=1,
            keepdims=True,
        )
    )

    # ========================================================
    # Rendimento portafogli simulati
    # ========================================================

    portfolio_returns = (
        weights_matrix
        @ mean_returns.values
    )

    # ========================================================
    # Volatilità portafogli simulati
    # ========================================================

    portfolio_variances = np.einsum(
        "ij,jk,ik->i",
        weights_matrix,
        cov_matrix.values,
        weights_matrix,
    )

    portfolio_volatility = np.sqrt(
        portfolio_variances
    )

    # ========================================================
    # Sharpe Ratio
    # ========================================================

    if (use_risk_free and pd.notna(risk_free_rate)):
        excess_returns = (
            portfolio_returns
            - risk_free_rate
        )
    else:
        excess_returns = (
            portfolio_returns
        )

    sharpe_ratios = np.divide(
        excess_returns,
        portfolio_volatility,
        out=np.full(
            num_portfolios,
            np.nan,
        ),
        where=portfolio_volatility > 0,
    )
    
    # ========================================================
    # Portafogli speciali
    # ========================================================

    min_vol_idx = int(
        np.nanargmin(
            portfolio_volatility
        )
    )

    max_return_idx = int(
        np.nanargmax(
            portfolio_returns
        )
    )

    max_sharpe_idx = int(
        np.nanargmax(
            sharpe_ratios
        )
    )

    # ========================================================
    # Portafoglio corrente
    # ========================================================

    my_weights = (
        current_weights
        .reindex(assets)
        .fillna(0.0)
        .astype(float)
    )

    my_weight_total = float(
        my_weights.sum()
    )

    if my_weight_total <= 0:
        return None

    my_weights = (
        my_weights
        / my_weight_total
    )

    my_weights_array = (
        my_weights.values
    )

    my_return = float(
        my_weights_array
        @ mean_returns.values
    )

    my_variance = float(
        my_weights_array.T
        @ cov_matrix.values
        @ my_weights_array
    )

    my_volatility = float(
        np.sqrt(my_variance)
    )

    if my_volatility > 0:

        if use_risk_free:
            my_excess_return = (
                my_return
                - risk_free_rate
            )
        else:
            my_excess_return = (
                my_return
            )

        my_sharpe = (
            my_excess_return
            / my_volatility
        )

    else:
        my_sharpe = np.nan

    # ========================================================
    # DataFrame simulazioni
    # ========================================================

    simulations = pd.DataFrame(
        {
            "Return":
                portfolio_returns,

            "Volatility":
                portfolio_volatility,

            "Sharpe":
                sharpe_ratios,
        }
    )

    # ========================================================
    # Helper portafoglio
    # ========================================================

    def build_portfolio_result(
        index: int,
    ) -> dict:

        weights = pd.Series(
            weights_matrix[index],
            index=assets,
            name="Weight",
        )

        return {
            "return":
                float(
                    portfolio_returns[index]
                ),

            "volatility":
                float(
                    portfolio_volatility[index]
                ),

            "sharpe":
                float(
                    sharpe_ratios[index]
                ),

            "weights":
                weights,
        }

    # ========================================================
    # Risultato
    # ========================================================

    return {
        "assets":
            assets,
        
        "asset_stats": asset_stats,
        
        "start_date":
            prices.index.min(),

        "end_date":
            prices.index.max(),

        "mean_returns":
            mean_returns,

        "cov_matrix":
            cov_matrix,

        "simulations":
            simulations,
        
        "weights_matrix":
            weights_matrix,
        
        "min_volatility":
            build_portfolio_result(
                min_vol_idx
            ),

        "max_return":
            build_portfolio_result(
                max_return_idx
            ),

        "max_sharpe":
            build_portfolio_result(
                max_sharpe_idx
            ),

        "current_portfolio": {
            "return":
                my_return,

            "volatility":
                my_volatility,

            "sharpe":
                float(my_sharpe),

            "weights":
                my_weights,
        },

        "use_risk_free":
            use_risk_free,

        "risk_free_rate":
            (
                float(risk_free_rate)
                if use_risk_free
                else 0.0
            ),

        "num_portfolios":
            num_portfolios,
    }
    
def build_ef_portfolios(
    closes: pd.DataFrame,
    current_weights: pd.Series,
    min_vol_weights: pd.Series,
    max_sharpe_weights: pd.Series,
    start_date,
    end_date,
    selected_weights: pd.Series | None = None,
) -> dict[str, pd.Series]:

    def _build_curve(
        prices: pd.DataFrame,
        weights: pd.Series,
    ) -> pd.Series:

        weights = weights.dropna()

        portfolio_prices = (
            prices[weights.index]
            .copy()
        )

        returns = (
            portfolio_prices
            .pct_change()
            .fillna(0.0)
        )

        portfolio_returns = (
            returns
            .mul(weights, axis=1)
            .sum(axis=1)
        )

        curve = (
            (1.0 + portfolio_returns)
            .cumprod()
            * 100.0
        )

        return curve

    prices = (
        closes
        .loc[start_date:end_date]
        .copy()
    )

    curves = {
        "current": _build_curve(
            prices,
            current_weights,
        ),
        "min_vol": _build_curve(
            prices,
            min_vol_weights,
        ),
        "max_sharpe": _build_curve(
            prices,
            max_sharpe_weights,
        ),
    }

    if selected_weights is not None:

        curves["selected"] = _build_curve(
            prices,
            selected_weights,
        )

    return curves
    
def build_ef_portfolio_metrics(
    curves: dict[str, pd.Series],
    risk_free_rate: float = 0.0,
) -> pd.DataFrame:
    
    if risk_free_rate is None:
        risk_free_rate = 0.0
    
    rows = []

    for name, curve in curves.items():

        curve = curve.dropna()

        if len(curve) < 2:
            continue

        returns = curve.pct_change().dropna()

        total_return = (
            curve.iloc[-1] / curve.iloc[0]
        ) - 1.0

        years = (
            (curve.index[-1] - curve.index[0]).days
            / 365.25
        )

        cagr = (
            (curve.iloc[-1] / curve.iloc[0])
            ** (1 / years)
            - 1.0
            if years > 0
            else np.nan
        )

        volatility = (
            returns.std()
            * np.sqrt(252)
        )

        sharpe = (
            (returns.mean() * 252 - risk_free_rate)
            / volatility
            if volatility > 0
            else np.nan
        )

        rolling_max = curve.cummax()

        drawdown = (
            curve / rolling_max
            - 1.0
        )

        max_drawdown = drawdown.min()

        rows.append(
            {
                "Portfolio": name,
                "Performance": total_return,
                "CAGR": cagr,
                "Volatility": volatility,
                "Max Drawdown": max_drawdown,
                "Sharpe": sharpe,
            }
        )

    return (
        pd.DataFrame(rows)
        .set_index("Portfolio")
    )
