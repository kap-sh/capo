"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAssociatedEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.offer_information
    import capo_marketplace_discovery.types.product_information


class ListingAssociatedEntity(TypedDict, closed=True):
    product: NotRequired[
        "capo_marketplace_discovery.types.product_information.ProductInformation"
    ]
    """<p>Information about the product associated with the listing.</p>"""
    offer: NotRequired[
        "capo_marketplace_discovery.types.offer_information.OfferInformation"
    ]
    """<p>Information about the default offer associated with the listing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListingAssociatedEntity:
    out: ListingAssociatedEntity = {}  # type: ignore[typeddict-item]
    if data.get("product") is not None:
        import capo_marketplace_discovery.types.product_information

        out["product"] = (
            capo_marketplace_discovery.types.product_information._deserialize_json(
                data["product"]
            )
        )
    if data.get("offer") is not None:
        import capo_marketplace_discovery.types.offer_information

        out["offer"] = (
            capo_marketplace_discovery.types.offer_information._deserialize_json(
                data["offer"]
            )
        )
    return out
