"""Generated from Smithy shape ``com.amazonaws.sesv2#MetricValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.counter

MetricValueList: TypeAlias = list["capo_sesv2.types.counter.Counter"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricValueList:
    return [item for item in data if item is not None]
