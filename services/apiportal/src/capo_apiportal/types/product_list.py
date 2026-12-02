"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.product_summary

ProductList: TypeAlias = list["capo_apiportal.types.product_summary.ProductSummary"]


# --- restJson1 ser/de ---
def serialize_json(value: ProductList) -> list:
    import capo_apiportal.types.product_summary

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.product_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ProductList:
    import capo_apiportal.types.product_summary

    out: ProductList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.product_summary.deserialize_json(item))
    return out
