"""Generated from Smithy shape ``com.amazonaws.qbusiness#GroupStatusDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.group_status_detail

GroupStatusDetails: TypeAlias = list[
    "capo_qbusiness.types.group_status_detail.GroupStatusDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupStatusDetails:
    import capo_qbusiness.types.group_status_detail

    out: GroupStatusDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.group_status_detail._deserialize_json(item))
    return out
