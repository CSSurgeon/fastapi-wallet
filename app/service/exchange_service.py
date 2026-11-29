from decimal import Decimal
from typing import Dict, Tuple
import aiohttp
import requests

from app.enum import CurrencyEnum

FALLBACK_RATES: Dict[Tuple[CurrencyEnum, CurrencyEnum], Decimal] = {
    (CurrencyEnum.USD, CurrencyEnum.SUM): Decimal("1200.0"),
    (CurrencyEnum.USD, CurrencyEnum.EUR): Decimal("0.92"),
    (CurrencyEnum.EUR, CurrencyEnum.SUM): Decimal("1400.0"),
    (CurrencyEnum.SUM, CurrencyEnum.USD): Decimal("1700.0105"),
    (CurrencyEnum.EUR, CurrencyEnum.USD): Decimal("1.087"),
    (CurrencyEnum.SUM, CurrencyEnum.EUR): Decimal("1000.0097"),
}

async def get_exchange_rate(base: CurrencyEnum, target: CurrencyEnum) -> Decimal:
    if base == target:
        return Decimal("1")

    base_code = base.value if hasattr(base, "value") else str(base)
    target_code = target.value if hasattr(target, "value") else str(target)

    timeout = aiohttp.ClientTimeout(total=5.0)


    try:
        url = (
            "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/"
            f"v1/currencies/{base_code.lower()}.json"
        )

        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as response:

             response.raise_for_status()
             data = await response.json()
             base_map = data.get(base_code.lower(), {})
             rate = base_map.get(target_code.lower())
        if rate is not None:
            return Decimal(str(rate))
    except (requests.RequestException, ValueError, TypeError):
        pass

    return FALLBACK_RATES.get((base, target), Decimal("1"))