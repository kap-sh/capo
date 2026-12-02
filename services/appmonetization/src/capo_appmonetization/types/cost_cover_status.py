"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostCoverStatus``."""

from typing import Literal, TypeAlias, cast

"""How the recommended price relates to cost to serve."""
CostCoverStatus: TypeAlias = Literal[
    "MODELED",
    "COVERED",
    "ARITHMETIC",
    "NOT_CHECKED",
]


# --- restJson1 ser/de ---
def serialize_json(value: CostCoverStatus) -> str:
    return value


def deserialize_json(data: str) -> CostCoverStatus:
    return cast(CostCoverStatus, data)
