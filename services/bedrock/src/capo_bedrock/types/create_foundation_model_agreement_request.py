"""Generated from Smithy shape ``com.amazonaws.bedrock#CreateFoundationModelAgreementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.bedrock_model_id
    import capo_bedrock.types.offer_token


class CreateFoundationModelAgreementRequest(TypedDict, closed=True):
    offer_token: "capo_bedrock.types.offer_token.OfferToken"
    """<p>An offer token encapsulates the information for an offer.</p>"""
    model_id: "capo_bedrock.types.bedrock_model_id.BedrockModelId"
    """<p>Model Id of the model for the access request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateFoundationModelAgreementRequest) -> dict:
    out: dict = {}
    out["offerToken"] = value["offer_token"]
    out["modelId"] = value["model_id"]
    return out
