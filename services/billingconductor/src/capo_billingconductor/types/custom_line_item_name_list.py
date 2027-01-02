"""Generated from Smithy shape ``com.amazonaws.billingconductor#CustomLineItemNameList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.custom_line_item_name

CustomLineItemNameList: TypeAlias = list[
    "capo_billingconductor.types.custom_line_item_name.CustomLineItemName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomLineItemNameList) -> list:
    return list(value)


def _redact_sensitive(value: CustomLineItemNameList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
