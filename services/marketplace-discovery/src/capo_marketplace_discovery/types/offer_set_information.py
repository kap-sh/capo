"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#OfferSetInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.offer_set_id
    import capo_marketplace_discovery.types.seller_information


class OfferSetInformation(TypedDict, closed=True):
    offer_set_id: "capo_marketplace_discovery.types.offer_set_id.OfferSetId"
    """<p>The unique identifier of the offer set.</p>"""
    seller_of_record: (
        "capo_marketplace_discovery.types.seller_information.SellerInformation"
    )
    """<p>The entity responsible for selling the products under this offer set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OfferSetInformation:
    out: OfferSetInformation = {}  # type: ignore[typeddict-item]
    if data.get("offerSetId") is not None:
        out["offer_set_id"] = data["offerSetId"]
    else:
        out["offer_set_id"] = ""
    if data.get("sellerOfRecord") is not None:
        import capo_marketplace_discovery.types.seller_information

        out["seller_of_record"] = (
            capo_marketplace_discovery.types.seller_information._deserialize_json(
                data["sellerOfRecord"]
            )
        )
    else:
        raise DeserializationError("OfferSetInformation.seller_of_record required")
    return out
