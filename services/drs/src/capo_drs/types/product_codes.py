"""Generated from Smithy shape ``com.amazonaws.drs#ProductCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.product_code

ProductCodes: TypeAlias = list["capo_drs.types.product_code.ProductCode"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ProductCodes:
    import capo_drs.types.product_code

    out: ProductCodes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.product_code.deserialize_json(item))
    return out
