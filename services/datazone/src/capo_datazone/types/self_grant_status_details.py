"""Generated from Smithy shape ``com.amazonaws.datazone#SelfGrantStatusDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.self_grant_status_detail

SelfGrantStatusDetails: TypeAlias = list[
    "capo_datazone.types.self_grant_status_detail.SelfGrantStatusDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SelfGrantStatusDetails:
    import capo_datazone.types.self_grant_status_detail

    out: SelfGrantStatusDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.self_grant_status_detail._deserialize_json(item))
    return out
