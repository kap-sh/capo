"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CoinbaseCdpSecret``."""

from typing import Literal, TypeAlias

CoinbaseCdpSecret: TypeAlias = Literal[
    "API_KEY",
    "WALLET_SECRET",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoinbaseCdpSecret) -> str:
    return value
