"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DiscountAppliesTo``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.product_list


class DiscountAppliesTo(TypedDict, closed=True):
    products: "capo_marketplace_discovery.types.product_list.ProductList"
    """<p>The products that the discount rule applies to.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DiscountAppliesTo) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.product_list

    out["products"] = capo_marketplace_discovery.types.product_list.serialize_json(
        value["products"]
    )
    return out


def deserialize_json(data: dict) -> DiscountAppliesTo:
    out: DiscountAppliesTo = {}  # type: ignore[typeddict-item]
    if data.get("products") is not None:
        import capo_marketplace_discovery.types.product_list

        out["products"] = (
            capo_marketplace_discovery.types.product_list.deserialize_json(
                data["products"]
            )
        )
    else:
        out["products"] = []
    return out
