"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiRegistrationWithSellerConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.url


class ApiRegistrationWithSellerConfiguration(TypedDict, closed=True):
    fulfillment_url: "capo_marketplace_discovery.types.url.URL"
    """<p>The URL of the seller's software registration landing page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiRegistrationWithSellerConfiguration) -> dict:
    out: dict = {}
    out["fulfillmentUrl"] = value["fulfillment_url"]
    return out


def deserialize_json(data: dict) -> ApiRegistrationWithSellerConfiguration:
    out: ApiRegistrationWithSellerConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("fulfillmentUrl") is not None:
        out["fulfillment_url"] = data["fulfillmentUrl"]
    else:
        out["fulfillment_url"] = ""
    return out
