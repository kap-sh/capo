"""Generated from Smithy shape ``com.amazonaws.bedrock#ListFoundationModelAgreementOffersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.bedrock_model_id
    import capo_bedrock.types.offer_type


class ListFoundationModelAgreementOffersRequest(TypedDict, closed=True):
    model_id: "capo_bedrock.types.bedrock_model_id.BedrockModelId"
    """<p>Model Id of the foundation model.</p>"""
    offer_type: NotRequired["capo_bedrock.types.offer_type.OfferType"]
    """<p>Type of offer associated with the model.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListFoundationModelAgreementOffersRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListFoundationModelAgreementOffersRequest:
    out: ListFoundationModelAgreementOffersRequest = {}  # type: ignore[typeddict-item]
    if data.get("modelId") is not None:
        out["model_id"] = data["modelId"]
    else:
        out["model_id"] = ""
    if data.get("offerType") is not None:
        import capo_bedrock.types.offer_type

        out["offer_type"] = capo_bedrock.types.offer_type.deserialize_json(
            data["offerType"]
        )
    return out
