"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ChangeSetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.change_set_summary_list_item

ChangeSetSummaryList: TypeAlias = list[
    "capo_marketplace_catalog.types.change_set_summary_list_item.ChangeSetSummaryListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeSetSummaryList:
    import capo_marketplace_catalog.types.change_set_summary_list_item

    out: ChangeSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.change_set_summary_list_item._deserialize_json(
                item
            )
        )
    return out
