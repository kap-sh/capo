"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#OrderByList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.order_by

OrderByList: TypeAlias = list["capo_iottwinmaker.types.order_by.OrderBy"]


# --- restJson1 ser/de ---
def _serialize_json(value: OrderByList) -> list:
    import capo_iottwinmaker.types.order_by

    out: list = []
    for item in value:
        out.append(capo_iottwinmaker.types.order_by._serialize_json(item))
    return out
