"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#RegionalPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.bounded_string


class RegionalPrice(TypedDict, closed=True):
    region: "str"
    """<p>The AWS Region the override applies to.</p>"""
    display_name: "capo_marketplace_discovery.types.bounded_string.BoundedString"
    """<p>The human-readable display name of the Region.</p>"""
    price: "capo_marketplace_discovery.types.bounded_string.BoundedString"
    """<p>The per-unit price for the dimension in this Region.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RegionalPrice) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    out["displayName"] = value["display_name"]
    out["price"] = value["price"]
    return out


def deserialize_json(data: dict) -> RegionalPrice:
    out: RegionalPrice = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("price") is not None:
        out["price"] = data["price"]
    else:
        out["price"] = ""
    return out
