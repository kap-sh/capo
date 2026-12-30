"""Generated from Smithy shape ``com.amazonaws.connect#ContactMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_metric_info

ContactMetrics: TypeAlias = list[
    "capo_connect.types.contact_metric_info.ContactMetricInfo"
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactMetrics) -> list:
    import capo_connect.types.contact_metric_info

    out: list = []
    for item in value:
        out.append(capo_connect.types.contact_metric_info.serialize_json(item))
    return out
