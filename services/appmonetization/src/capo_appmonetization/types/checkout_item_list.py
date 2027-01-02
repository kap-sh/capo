"""Generated from Smithy shape ``com.amazonaws.appmonetization#CheckoutItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.checkout_item

CheckoutItemList: TypeAlias = list[
    "capo_appmonetization.types.checkout_item.CheckoutItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CheckoutItemList) -> list:
    import capo_appmonetization.types.checkout_item

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.checkout_item._serialize_json(item))
    return out
