"""Generated from Smithy shape ``com.amazonaws.appmonetization#TierSemantics``."""

from typing import Literal, TypeAlias, cast

"""How a tiered price or overage schedule prices units across its bands."""
TierSemantics: TypeAlias = Literal[
    "GRADUATED",
    "VOLUME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TierSemantics) -> str:
    return value


def _deserialize_json(data: str) -> TierSemantics:
    return cast(TierSemantics, data)
