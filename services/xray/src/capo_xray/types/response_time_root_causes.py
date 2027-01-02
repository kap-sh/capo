"""Generated from Smithy shape ``com.amazonaws.xray#ResponseTimeRootCauses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.response_time_root_cause

ResponseTimeRootCauses: TypeAlias = list[
    "capo_xray.types.response_time_root_cause.ResponseTimeRootCause"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResponseTimeRootCauses:
    import capo_xray.types.response_time_root_cause

    out: ResponseTimeRootCauses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.response_time_root_cause._deserialize_json(item))
    return out
