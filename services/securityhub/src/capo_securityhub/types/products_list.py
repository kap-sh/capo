"""Generated from Smithy shape ``com.amazonaws.securityhub#ProductsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.product

ProductsList: TypeAlias = list["capo_securityhub.types.product.Product"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProductsList:
    import capo_securityhub.types.product

    out: ProductsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.product._deserialize_json(item))
    return out
