"""Generated from Smithy shape ``com.amazonaws.xray#TraceInstanceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.instance_id_detail

TraceInstanceIds: TypeAlias = list[
    "capo_xray.types.instance_id_detail.InstanceIdDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TraceInstanceIds:
    import capo_xray.types.instance_id_detail

    out: TraceInstanceIds = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.instance_id_detail._deserialize_json(item))
    return out
