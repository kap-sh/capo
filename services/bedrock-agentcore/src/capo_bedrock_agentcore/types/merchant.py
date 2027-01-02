"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#Merchant``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.merchant_name
    import capo_bedrock_agentcore.types.merchant_website


class Merchant(TypedDict, closed=True):
    name: "capo_bedrock_agentcore.types.merchant_name.MerchantName"
    """<p>The name of the merchant. The buyer approval widget shows it to the buyer.</p>"""
    website: NotRequired[
        "capo_bedrock_agentcore.types.merchant_website.MerchantWebsite"
    ]
    """<p>The website URL of the merchant. The buyer approval widget shows it so that the buyer can confirm who they are paying.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Merchant) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "website" in value:
        out["website"] = value["website"]
    return out


def _deserialize_json(data: dict) -> Merchant:
    out: Merchant = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("website") is not None:
        out["website"] = data["website"]
    return out
