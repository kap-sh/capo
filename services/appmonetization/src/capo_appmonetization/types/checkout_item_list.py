"""Generated from Smithy shape ``com.amazonaws.appmonetization#CheckoutItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.checkout_item

CheckoutItemList: TypeAlias = list[
    "capo_appmonetization.types.checkout_item.CheckoutItem"
]


# --- restJson1 ser/de ---
def serialize_json(value: CheckoutItemList) -> list:
    import capo_appmonetization.types.checkout_item

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.checkout_item.serialize_json(item))
    return out


def deserialize_json(data: list) -> CheckoutItemList:
    import capo_appmonetization.types.checkout_item

    out: CheckoutItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.checkout_item.deserialize_json(item))
    return out
