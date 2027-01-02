"""Generated from Smithy shape ``com.amazonaws.guardduty#ItemPaths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.item_path

ItemPaths: TypeAlias = list["capo_guardduty.types.item_path.ItemPath"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ItemPaths:
    import capo_guardduty.types.item_path

    out: ItemPaths = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.item_path._deserialize_json(item))
    return out
