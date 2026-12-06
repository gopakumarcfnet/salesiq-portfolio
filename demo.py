"""Run the synthetic SalesIQ acceptance example without a cloud account."""
import argparse
import json
from decimal import Decimal, ROUND_HALF_UP

ALIASES = {"UK": "GB", "UAE": "AE"}
MARKETS = {"US", "DE", "GB", "IN", "JP", "AE"}
ACTUALS = {"DE": 7800, "US": 13000}
FORECASTS = {("DE", "V1"): 9000}


def compare(market, version):
    """Compare available synthetic data; never substitute zero for missing data."""
    market, version = market.strip().upper(), version.strip().upper()
    market = ALIASES.get(market, market)
    result = {"market": market, "version": version}
    if market not in MARKETS:
        return dict(result, status="unsupported_market")
    actual, forecast = ACTUALS.get(market), FORECASTS.get((market, version))
    if actual is None and forecast is None:
        return dict(result, status="no_data")
    if actual is None or forecast is None:
        return dict(result, status="incomplete_data", actual_units=actual, forecast_units=forecast)
    attainment = None
    if forecast:
        attainment = str((Decimal(actual) * 100 / Decimal(forecast)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP))
    return dict(result, status="success", actual_units=actual, forecast_units=forecast,
                variance_units=actual - forecast, attainment_pct=attainment)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--market", default="DE")
    parser.add_argument("--version", default="V1")
    args = parser.parse_args()
    print(json.dumps(compare(args.market, args.version), indent=2))
