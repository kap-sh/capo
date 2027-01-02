"""Generated from Smithy shape ``com.amazonaws.connect#MetricResultType``."""

from typing import Literal, TypeAlias, cast

MetricResultType: TypeAlias = Literal[
    "INTERVAL",
    "SNAPSHOT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> MetricResultType:
    return cast(MetricResultType, data)
