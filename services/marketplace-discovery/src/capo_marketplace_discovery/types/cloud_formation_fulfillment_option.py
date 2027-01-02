"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CloudFormationFulfillmentOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_marketplace_discovery.types.fulfillment_option_type


class CloudFormationFulfillmentOption(TypedDict, closed=True):
    fulfillment_option_id: "str"
    """<p>The unique identifier of the fulfillment option.</p>"""
    fulfillment_option_name: "str"
    """<p>The display name of the fulfillment option version.</p>"""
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
    """<p>Instructions on how to deploy and use this CloudFormation template.</p>"""
    available_from_time: NotRequired["datetime.datetime"]
    """<p>The date and time when the CloudFormation fulfillment option became available for fulfillment.</p>"""
    architecture_diagram_url: NotRequired["str"]
    """<p>The URL of the architecture diagram for the CloudFormation template.</p>"""
    deployment_template_url: NotRequired["str"]
    """<p>The URL of the CloudFormation template.</p>"""
    short_description: NotRequired["str"]
    """<p>A short description of the fulfillment option.</p>"""
    long_description: NotRequired["str"]
    """<p>A detailed description of the fulfillment option.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CloudFormationFulfillmentOption:
    out: CloudFormationFulfillmentOption = {}  # type: ignore[typeddict-item]
    if data.get("fulfillmentOptionId") is not None:
        out["fulfillment_option_id"] = data["fulfillmentOptionId"]
    else:
        out["fulfillment_option_id"] = ""
    if data.get("fulfillmentOptionName") is not None:
        out["fulfillment_option_name"] = data["fulfillmentOptionName"]
    else:
        out["fulfillment_option_name"] = ""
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
    if data.get("availableFromTime") is not None:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["available_from_time"] = (
            capo_marketplace_discovery.types._prelude.timestamp._deserialize_json(
                data["availableFromTime"]
            )
        )
    if data.get("architectureDiagramUrl") is not None:
        out["architecture_diagram_url"] = data["architectureDiagramUrl"]
    if data.get("deploymentTemplateUrl") is not None:
        out["deployment_template_url"] = data["deploymentTemplateUrl"]
    if data.get("shortDescription") is not None:
        out["short_description"] = data["shortDescription"]
    if data.get("longDescription") is not None:
        out["long_description"] = data["longDescription"]
    return out
