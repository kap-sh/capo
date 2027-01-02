"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDescribeUserLimitsRequestUsersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.user_limits_entry

BatchDescribeUserLimitsRequestUsersList: TypeAlias = list[
    "capo_quicksight.types.user_limits_entry.UserLimitsEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDescribeUserLimitsRequestUsersList) -> list:
    import capo_quicksight.types.user_limits_entry

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.user_limits_entry._serialize_json(item))
    return out
