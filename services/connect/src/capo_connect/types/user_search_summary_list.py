"""Generated from Smithy shape ``com.amazonaws.connect#UserSearchSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.user_search_summary

UserSearchSummaryList: TypeAlias = list[
    "capo_connect.types.user_search_summary.UserSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserSearchSummaryList:
    import capo_connect.types.user_search_summary

    out: UserSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.user_search_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: UserSearchSummaryList) -> list[Any]:
    import capo_connect.types.user_search_summary

    return [
        capo_connect.types.user_search_summary._redact_sensitive(item) for item in value
    ]
