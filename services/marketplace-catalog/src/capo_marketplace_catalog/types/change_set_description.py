"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ChangeSetDescription``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.change_summary

ChangeSetDescription: TypeAlias = list[
    "capo_marketplace_catalog.types.change_summary.ChangeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeSetDescription:
    import capo_marketplace_catalog.types.change_summary

    out: ChangeSetDescription = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.change_summary._deserialize_json(item)
        )
    return out
