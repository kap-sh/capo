"""Generated from Smithy shape ``com.amazonaws.datazone#ListingSummaryItems``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.listing_summary_item

ListingSummaryItems: TypeAlias = list[
    "capo_datazone.types.listing_summary_item.ListingSummaryItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListingSummaryItems:
    import capo_datazone.types.listing_summary_item

    out: ListingSummaryItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.listing_summary_item._deserialize_json(item))
    return out


def _redact_sensitive(value: ListingSummaryItems) -> list[Any]:
    import capo_datazone.types.listing_summary_item

    return [
        capo_datazone.types.listing_summary_item._redact_sensitive(item)
        for item in value
    ]
