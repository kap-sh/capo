"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DiscountProduct``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.product_id


class DiscountProduct(TypedDict, closed=True):
    id: "capo_marketplace_discovery.types.product_id.ProductId"
    """<p>The unique identifier of the product.</p>"""
    product_name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The display name of the product.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DiscountProduct) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["productName"] = value["product_name"]
    return out


def deserialize_json(data: dict) -> DiscountProduct:
    out: DiscountProduct = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("productName") is not None:
        out["product_name"] = data["productName"]
    else:
        out["product_name"] = ""
    return out
