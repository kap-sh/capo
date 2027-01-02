"""Generated from Smithy shape ``com.amazonaws.billingconductor#CustomLineItemAssociationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.custom_line_item_association_element

CustomLineItemAssociationsList: TypeAlias = list[
    "capo_billingconductor.types.custom_line_item_association_element.CustomLineItemAssociationElement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomLineItemAssociationsList) -> list:
    return list(value)
