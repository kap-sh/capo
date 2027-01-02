"""Generated from Smithy shape ``com.amazonaws.startups#CurrencyUnit``."""

from typing import Literal, TypeAlias, cast

"""Three-character ISO-4217 codes representing which currency a given value is expressed as"""
CurrencyUnit: TypeAlias = Literal["USD",]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> CurrencyUnit:
    return cast(CurrencyUnit, data)
