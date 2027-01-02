"""Generated from Smithy shape ``com.amazonaws.outposts#LineItemListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.line_item

LineItemListDefinition: TypeAlias = list["capo_outposts.types.line_item.LineItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LineItemListDefinition:
    import capo_outposts.types.line_item

    out: LineItemListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.line_item._deserialize_json(item))
    return out
