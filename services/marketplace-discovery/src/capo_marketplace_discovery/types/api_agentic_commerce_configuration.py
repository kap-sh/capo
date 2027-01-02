"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiAgenticCommerceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_payment_protocol_list
    import capo_marketplace_discovery.types.api_public_key_source


class ApiAgenticCommerceConfiguration(TypedDict, closed=True):
    payment_protocols: "capo_marketplace_discovery.types.api_payment_protocol_list.ApiPaymentProtocolList"
    """<p>The payment protocols that the endpoints of this fulfillment option accept.</p>"""
    public_key_source: (
        "capo_marketplace_discovery.types.api_public_key_source.ApiPublicKeySource"
    )
    """<p>The public key that verifies the seller's signed payment quotes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiAgenticCommerceConfiguration:
    out: ApiAgenticCommerceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("paymentProtocols") is not None:
        import capo_marketplace_discovery.types.api_payment_protocol_list

        out["payment_protocols"] = (
            capo_marketplace_discovery.types.api_payment_protocol_list._deserialize_json(
                data["paymentProtocols"]
            )
        )
    else:
        out["payment_protocols"] = []
    if data.get("publicKeySource") is not None:
        import capo_marketplace_discovery.types.api_public_key_source

        out["public_key_source"] = (
            capo_marketplace_discovery.types.api_public_key_source._deserialize_json(
                data["publicKeySource"]
            )
        )
    else:
        out["public_key_source"] = {"$unknown": {"name": ""}}
    return out
