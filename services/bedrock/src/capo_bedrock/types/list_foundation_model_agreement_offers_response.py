"""Generated from Smithy shape ``com.amazonaws.bedrock#ListFoundationModelAgreementOffersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.bedrock_model_id
    import capo_bedrock.types.offers


class ListFoundationModelAgreementOffersResponse(TypedDict, closed=True):
    model_id: "capo_bedrock.types.bedrock_model_id.BedrockModelId"
    """<p>Model Id of the foundation model.</p>"""
    offers: "capo_bedrock.types.offers.Offers"
    """<p>List of the offers associated with the specified model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFoundationModelAgreementOffersResponse:
    out: ListFoundationModelAgreementOffersResponse = {}  # type: ignore[typeddict-item]
    if data.get("modelId") is not None:
        out["model_id"] = data["modelId"]
    else:
        out["model_id"] = ""
    if data.get("offers") is not None:
        import capo_bedrock.types.offers

        out["offers"] = capo_bedrock.types.offers._deserialize_json(data["offers"])
    else:
        out["offers"] = []
    return out
