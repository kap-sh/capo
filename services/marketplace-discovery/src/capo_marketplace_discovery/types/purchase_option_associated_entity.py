"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseOptionAssociatedEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_marketplace_discovery.errors import DeserializationError

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.offer_information
    import capo_marketplace_discovery.types.offer_set_information
    import capo_marketplace_discovery.types.product_information


class PurchaseOptionAssociatedEntity(TypedDict, closed=True):
    product: "capo_marketplace_discovery.types.product_information.ProductInformation"
    """<p>Information about the product associated with the purchase option.</p>"""
    offer: "capo_marketplace_discovery.types.offer_information.OfferInformation"
    """<p>Information about the offer associated with the purchase option.</p>"""
    offer_set: NotRequired[
        "capo_marketplace_discovery.types.offer_set_information.OfferSetInformation"
    ]
    """<p>Information about the offer set, if the purchase option is part of a bundled offer set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PurchaseOptionAssociatedEntity:
    out: PurchaseOptionAssociatedEntity = {}  # type: ignore[typeddict-item]
    if data.get("product") is not None:
        import capo_marketplace_discovery.types.product_information

        out["product"] = (
            capo_marketplace_discovery.types.product_information._deserialize_json(
                data["product"]
            )
        )
    else:
        raise DeserializationError("PurchaseOptionAssociatedEntity.product required")
    if data.get("offer") is not None:
        import capo_marketplace_discovery.types.offer_information

        out["offer"] = (
            capo_marketplace_discovery.types.offer_information._deserialize_json(
                data["offer"]
            )
        )
    else:
        raise DeserializationError("PurchaseOptionAssociatedEntity.offer required")
    if data.get("offerSet") is not None:
        import capo_marketplace_discovery.types.offer_set_information

        out["offer_set"] = (
            capo_marketplace_discovery.types.offer_set_information._deserialize_json(
                data["offerSet"]
            )
        )
    return out
