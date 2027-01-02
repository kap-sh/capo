"""Generated from Smithy shape ``com.amazonaws.appmonetization#ThirdPartyCostFrequency``."""

from typing import Literal, TypeAlias, cast

"""How often a third-party cost recurs. MONTHLY is the only value today."""
ThirdPartyCostFrequency: TypeAlias = Literal["MONTHLY",]


# --- restJson1 ser/de ---
def _serialize_json(value: ThirdPartyCostFrequency) -> str:
    return value


def _deserialize_json(data: str) -> ThirdPartyCostFrequency:
    return cast(ThirdPartyCostFrequency, data)
