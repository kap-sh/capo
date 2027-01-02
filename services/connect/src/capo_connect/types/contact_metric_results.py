"""Generated from Smithy shape ``com.amazonaws.connect#ContactMetricResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_metric_result

ContactMetricResults: TypeAlias = list[
    "capo_connect.types.contact_metric_result.ContactMetricResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactMetricResults:
    import capo_connect.types.contact_metric_result

    out: ContactMetricResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.contact_metric_result._deserialize_json(item))
    return out
