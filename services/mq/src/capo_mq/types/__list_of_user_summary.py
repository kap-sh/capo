"""Generated from Smithy shape ``com.amazonaws.mq#__listOfUserSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.user_summary

__listOfUserSummary: TypeAlias = list["capo_mq.types.user_summary.UserSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfUserSummary:
    import capo_mq.types.user_summary

    out: __listOfUserSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.user_summary._deserialize_json(item))
    return out
