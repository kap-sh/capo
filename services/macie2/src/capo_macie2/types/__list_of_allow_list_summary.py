"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfAllowListSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.allow_list_summary

__listOfAllowListSummary: TypeAlias = list[
    "capo_macie2.types.allow_list_summary.AllowListSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfAllowListSummary:
    import capo_macie2.types.allow_list_summary

    out: __listOfAllowListSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.allow_list_summary._deserialize_json(item))
    return out
