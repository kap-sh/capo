"""Generated from Smithy shape ``com.amazonaws.wellarchitected#MetricType``."""

from typing import Literal, TypeAlias, cast

MetricType: TypeAlias = Literal["WORKLOAD",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> MetricType:
    return cast(MetricType, data)
