"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DimensionDiscount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.bounded_string
    import capo_marketplace_discovery.types.non_empty_string


class DimensionDiscount(TypedDict, closed=True):
    dimension_key: "capo_marketplace_discovery.types.bounded_string.BoundedString"
    """<p>The key of the dimension that the discount applies to.</p>"""
    display_name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The human-readable name of the dimension.</p>"""
    discount_percentage: "capo_marketplace_discovery.types.bounded_string.BoundedString"
    """<p>The discount percentage, from <code>0.00</code> to <code>100.00</code>, with up to two decimal places.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DimensionDiscount) -> dict:
    out: dict = {}
    out["dimensionKey"] = value["dimension_key"]
    out["displayName"] = value["display_name"]
    out["discountPercentage"] = value["discount_percentage"]
    return out


def deserialize_json(data: dict) -> DimensionDiscount:
    out: DimensionDiscount = {}  # type: ignore[typeddict-item]
    if data.get("dimensionKey") is not None:
        out["dimension_key"] = data["dimensionKey"]
    else:
        out["dimension_key"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("discountPercentage") is not None:
        out["discount_percentage"] = data["discountPercentage"]
    else:
        out["discount_percentage"] = ""
    return out
