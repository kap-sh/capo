"""Generated from Smithy shape ``com.amazonaws.connect#UserSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.user_summary

UserSummaryList: TypeAlias = list["capo_connect.types.user_summary.UserSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserSummaryList:
    import capo_connect.types.user_summary

    out: UserSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.user_summary._deserialize_json(item))
    return out
