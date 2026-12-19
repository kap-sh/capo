"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiFulfillmentOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_marketplace_discovery.types.api_access_configuration_list
    import capo_marketplace_discovery.types.api_endpoint_list
    import capo_marketplace_discovery.types.api_quick_launch_status
    import capo_marketplace_discovery.types.api_type
    import capo_marketplace_discovery.types.aws_supported_service_list
    import capo_marketplace_discovery.types.fulfillment_option_type


class ApiFulfillmentOption(TypedDict, closed=True):
    fulfillment_option_id: "str"
    """<p>The unique identifier of the fulfillment option.</p>"""
    fulfillment_option_type: (
        "capo_marketplace_discovery.types.fulfillment_option_type.FulfillmentOptionType"
    )
    """<p>The category of the fulfillment option.</p>"""
    fulfillment_option_display_name: "str"
    """<p>A human-readable name for the fulfillment option type.</p>"""
    usage_instructions: NotRequired["str"]
    """<p>Instructions on how to integrate with and use this API.</p>"""
    aws_supported_services: "capo_marketplace_discovery.types.aws_supported_service_list.AwsSupportedServiceList"
    """<p>The AWS services supported by this API integration.</p>"""
    available_from_time: NotRequired["datetime.datetime"]
    """<p>The date and time when the fulfillment option became available.</p>"""
    api_type: NotRequired["capo_marketplace_discovery.types.api_type.ApiType"]
    """<p>The type of API, such as an agent, an MCP server, or a knowledge base.</p>"""
    quick_launch: NotRequired[
        "capo_marketplace_discovery.types.api_quick_launch_status.ApiQuickLaunchStatus"
    ]
    """<p>Specifies whether the fulfillment option supports Quick Launch.</p>"""
    endpoints: "capo_marketplace_discovery.types.api_endpoint_list.ApiEndpointList"
    """<p>The endpoints for this API fulfillment option.</p>"""
    access_models: "capo_marketplace_discovery.types.api_access_configuration_list.ApiAccessConfigurationList"
    """<p>The ways that you can access this fulfillment option.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiFulfillmentOption) -> dict:
    out: dict = {}
    out["fulfillmentOptionId"] = value["fulfillment_option_id"]
    import capo_marketplace_discovery.types.fulfillment_option_type

    out["fulfillmentOptionType"] = (
        capo_marketplace_discovery.types.fulfillment_option_type.serialize_json(
            value["fulfillment_option_type"]
        )
    )
    out["fulfillmentOptionDisplayName"] = value["fulfillment_option_display_name"]
    if "usage_instructions" in value:
        out["usageInstructions"] = value["usage_instructions"]
    import capo_marketplace_discovery.types.aws_supported_service_list

    out["awsSupportedServices"] = (
        capo_marketplace_discovery.types.aws_supported_service_list.serialize_json(
            value["aws_supported_services"]
        )
    )
    if "available_from_time" in value:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["availableFromTime"] = (
            capo_marketplace_discovery.types._prelude.timestamp.serialize_json(
                value["available_from_time"]
            )
        )
    if "api_type" in value:
        import capo_marketplace_discovery.types.api_type

        out["apiType"] = capo_marketplace_discovery.types.api_type.serialize_json(
            value["api_type"]
        )
    if "quick_launch" in value:
        import capo_marketplace_discovery.types.api_quick_launch_status

        out["quickLaunch"] = (
            capo_marketplace_discovery.types.api_quick_launch_status.serialize_json(
                value["quick_launch"]
            )
        )
    import capo_marketplace_discovery.types.api_endpoint_list

    out["endpoints"] = (
        capo_marketplace_discovery.types.api_endpoint_list.serialize_json(
            value.get("endpoints", [])
        )
    )
    import capo_marketplace_discovery.types.api_access_configuration_list

    out["accessModels"] = (
        capo_marketplace_discovery.types.api_access_configuration_list.serialize_json(
            value.get("access_models", [])
        )
    )
    return out


def deserialize_json(data: dict) -> ApiFulfillmentOption:
    out: ApiFulfillmentOption = {}  # type: ignore[typeddict-item]
    if data.get("fulfillmentOptionId") is not None:
        out["fulfillment_option_id"] = data["fulfillmentOptionId"]
    else:
        out["fulfillment_option_id"] = ""
    if data.get("fulfillmentOptionType") is not None:
        import capo_marketplace_discovery.types.fulfillment_option_type

        out["fulfillment_option_type"] = (
            capo_marketplace_discovery.types.fulfillment_option_type.deserialize_json(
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
    if data.get("usageInstructions") is not None:
        out["usage_instructions"] = data["usageInstructions"]
    if data.get("awsSupportedServices") is not None:
        import capo_marketplace_discovery.types.aws_supported_service_list

        out["aws_supported_services"] = (
            capo_marketplace_discovery.types.aws_supported_service_list.deserialize_json(
                data["awsSupportedServices"]
            )
        )
    else:
        out["aws_supported_services"] = []
    if data.get("availableFromTime") is not None:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["available_from_time"] = (
            capo_marketplace_discovery.types._prelude.timestamp.deserialize_json(
                data["availableFromTime"]
            )
        )
    if data.get("apiType") is not None:
        import capo_marketplace_discovery.types.api_type

        out["api_type"] = capo_marketplace_discovery.types.api_type.deserialize_json(
            data["apiType"]
        )
    if data.get("quickLaunch") is not None:
        import capo_marketplace_discovery.types.api_quick_launch_status

        out["quick_launch"] = (
            capo_marketplace_discovery.types.api_quick_launch_status.deserialize_json(
                data["quickLaunch"]
            )
        )
    if data.get("endpoints") is not None:
        import capo_marketplace_discovery.types.api_endpoint_list

        out["endpoints"] = (
            capo_marketplace_discovery.types.api_endpoint_list.deserialize_json(
                data["endpoints"]
            )
        )
    else:
        out["endpoints"] = []
    if data.get("accessModels") is not None:
        import capo_marketplace_discovery.types.api_access_configuration_list

        out["access_models"] = (
            capo_marketplace_discovery.types.api_access_configuration_list.deserialize_json(
                data["accessModels"]
            )
        )
    else:
        out["access_models"] = []
    return out
