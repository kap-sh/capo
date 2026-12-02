"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#Merchant``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.merchant_name
    import capo_bedrock_agentcore.types.merchant_website


class Merchant(TypedDict, closed=True):
    name: "capo_bedrock_agentcore.types.merchant_name.MerchantName"
    """The merchant name. The widget shows it to the buyer on the Trusted Surface."""
    website: NotRequired[
        "capo_bedrock_agentcore.types.merchant_website.MerchantWebsite"
    ]
    """The optional website URL. The widget shows it so the buyer can confirm the payee."""


# --- restJson1 ser/de ---
def serialize_json(value: Merchant) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "website" in value:
        out["website"] = value["website"]
    return out


def deserialize_json(data: dict) -> Merchant:
    out: Merchant = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("website") is not None:
        out["website"] = data["website"]
    return out
