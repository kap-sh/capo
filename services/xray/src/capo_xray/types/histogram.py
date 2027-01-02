"""Generated from Smithy shape ``com.amazonaws.xray#Histogram``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.histogram_entry

Histogram: TypeAlias = list["capo_xray.types.histogram_entry.HistogramEntry"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Histogram:
    import capo_xray.types.histogram_entry

    out: Histogram = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.histogram_entry._deserialize_json(item))
    return out
