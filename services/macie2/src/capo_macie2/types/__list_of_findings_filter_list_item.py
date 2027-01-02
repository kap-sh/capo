"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfFindingsFilterListItem``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.findings_filter_list_item

__listOfFindingsFilterListItem: TypeAlias = list[
    "capo_macie2.types.findings_filter_list_item.FindingsFilterListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfFindingsFilterListItem:
    import capo_macie2.types.findings_filter_list_item

    out: __listOfFindingsFilterListItem = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.findings_filter_list_item._deserialize_json(item))
    return out
