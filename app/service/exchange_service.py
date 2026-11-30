import asyncio
from decimal import Decimal, InvalidOperation
from typing import Dict, Tuple
import aiohttp
import requests
from uvicorn import logging

from app.enum import CurrencyEnum

FALLBACK_RATES: Dict[Tuple[CurrencyEnum, CurrencyEnum], Decimal] = {
    (CurrencyEnum.USD, CurrencyEnum.EUR): Decimal("0.92"),
    (CurrencyEnum.EUR, CurrencyEnum.UZS): Decimal("1") / Decimal("14000.0"),
    (CurrencyEnum.UZS, CurrencyEnum.USD): Decimal("1") / Decimal("12000"),    
    (CurrencyEnum.EUR, CurrencyEnum.USD): Decimal("1.087"),
    (CurrencyEnum.UZS, CurrencyEnum.EUR): Decimal("1000.0097"),
}

async def get_exchange_rate(base: CurrencyEnum, target: CurrencyEnum) -> Decimal:
    if base == target:
        return Decimal("1")

    base_code = base.value if hasattr(base, "value") else str(base)
    target_code = target.value if hasattr(target, "value") else str(target)

    timeout = aiohttp.ClientTimeout(total=5.0) #тут должен быть Decimal? 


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
    except (aiohttp.ClientError,asyncio.TimeoutError,InvalidOperation, ValueError, TypeError) as e:
     logging.warning("Курс %s→%s из API не получен: %s. Беру запасной.", base, target, e)

    return FALLBACK_RATES.get((base, target), Decimal("1"))