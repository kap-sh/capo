"""Generated from Smithy shape ``com.amazonaws.appmonetization#OveragePolicy``."""

from typing import Literal, TypeAlias, cast

"""How usage beyond a plan's included allowance for a metric is handled."""
OveragePolicy: TypeAlias = Literal[
    "NO_OVERAGE_THROTTLE",
    "APPLY_FIXED_OVERAGE",
    "APPLY_TIERED_OVERAGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OveragePolicy) -> str:
    return value


def _deserialize_json(data: str) -> OveragePolicy:
    return cast(OveragePolicy, data)
