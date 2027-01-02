"""Generated from Smithy shape ``com.amazonaws.xray#TraceResourceARNs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.resource_arn_detail

TraceResourceARNs: TypeAlias = list[
    "capo_xray.types.resource_arn_detail.ResourceARNDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TraceResourceARNs:
    import capo_xray.types.resource_arn_detail

    out: TraceResourceARNs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.resource_arn_detail._deserialize_json(item))
    return out
