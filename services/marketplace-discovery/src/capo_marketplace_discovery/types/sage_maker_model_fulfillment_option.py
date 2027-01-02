"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SageMakerModelFulfillmentOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.fulfillment_option_type
    import capo_marketplace_discovery.types.sage_maker_model_content_type_list
    import capo_marketplace_discovery.types.sage_maker_model_recommendation
    import capo_marketplace_discovery.types.sage_maker_model_response_mime_type_list


class SageMakerModelFulfillmentOption(TypedDict, closed=True):
    fulfillment_option_id: "str"
    """<p>The unique identifier of the fulfillment option.</p>"""
    fulfillment_option_type: (
        "capo_marketplace_discovery.types.fulfillment_option_type.FulfillmentOptionType"
    )
    """<p>The category of the fulfillment option.</p>"""
    fulfillment_option_display_name: "str"
    """<p>A human-readable name for the fulfillment option type.</p>"""
    fulfillment_option_version: NotRequired["str"]
    """<p>The version identifier of the fulfillment option.</p>"""
    release_notes: NotRequired["str"]
    """<p>Release notes that describe the changes in this version of the fulfillment option.</p>"""
    usage_instructions: NotRequired["str"]
    """<p>Instructions on how to use this SageMaker model.</p>"""
    recommendation: NotRequired[
        "capo_marketplace_discovery.types.sage_maker_model_recommendation.SageMakerModelRecommendation"
    ]
    """<p>The recommended instance types for inference with this model.</p>"""
    supported_content_types: NotRequired[
        "capo_marketplace_discovery.types.sage_maker_model_content_type_list.SageMakerModelContentTypeList"
    ]
    """<p>The Multipurpose Internet Mail Extensions (MIME) types that this model accepts as input.</p>"""
    supported_response_mime_types: NotRequired[
        "capo_marketplace_discovery.types.sage_maker_model_response_mime_type_list.SageMakerModelResponseMimeTypeList"
    ]
    """<p>The MIME types that this model returns as output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SageMakerModelFulfillmentOption:
    out: SageMakerModelFulfillmentOption = {}  # type: ignore[typeddict-item]
    if data.get("fulfillmentOptionId") is not None:
        out["fulfillment_option_id"] = data["fulfillmentOptionId"]
    else:
        out["fulfillment_option_id"] = ""
    if data.get("fulfillmentOptionType") is not None:
        import capo_marketplace_discovery.types.fulfillment_option_type

        out["fulfillment_option_type"] = (
            capo_marketplace_discovery.types.fulfillment_option_type._deserialize_json(
                data["fulfillmentOptionType"]
            )
        )
    else:
        import typing

        out["fulfillment_option_type"] = typing.cast(
            "capo_marketplace_discovery.types.fulfillment_option_type.FulfillmentOptionType",
            "",
        )
    if data.get("fulfillmentOptionDisplayName") is not None:
        out["fulfillment_option_display_name"] = data["fulfillmentOptionDisplayName"]
    else:
        out["fulfillment_option_display_name"] = ""
    if data.get("fulfillmentOptionVersion") is not None:
        out["fulfillment_option_version"] = data["fulfillmentOptionVersion"]
    if data.get("releaseNotes") is not None:
        out["release_notes"] = data["releaseNotes"]
    if data.get("usageInstructions") is not None:
        out["usage_instructions"] = data["usageInstructions"]
    if data.get("recommendation") is not None:
        import capo_marketplace_discovery.types.sage_maker_model_recommendation

        out["recommendation"] = (
            capo_marketplace_discovery.types.sage_maker_model_recommendation._deserialize_json(
                data["recommendation"]
            )
        )
    if data.get("supportedContentTypes") is not None:
        import capo_marketplace_discovery.types.sage_maker_model_content_type_list

        out["supported_content_types"] = (
            capo_marketplace_discovery.types.sage_maker_model_content_type_list._deserialize_json(
                data["supportedContentTypes"]
            )
        )
    if data.get("supportedResponseMimeTypes") is not None:
        import capo_marketplace_discovery.types.sage_maker_model_response_mime_type_list

        out["supported_response_mime_types"] = (
            capo_marketplace_discovery.types.sage_maker_model_response_mime_type_list._deserialize_json(
                data["supportedResponseMimeTypes"]
            )
        )
    return out
