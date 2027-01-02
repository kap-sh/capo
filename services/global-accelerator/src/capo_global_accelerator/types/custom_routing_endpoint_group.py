"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CustomRoutingEndpointGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_destination_descriptions
    import capo_global_accelerator.types.custom_routing_endpoint_descriptions
    import capo_global_accelerator.types.generic_string


class CustomRoutingEndpointGroup(TypedDict, closed=True):
    endpoint_group_arn: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The Amazon Resource Name (ARN) of the endpoint group.</p>"""
    endpoint_group_region: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The Amazon Web Services Region where the endpoint group is located.</p>"""
    destination_descriptions: NotRequired[
        "capo_global_accelerator.types.custom_routing_destination_descriptions.CustomRoutingDestinationDescriptions"
    ]
    """<p>For a custom routing accelerator, describes the port range and protocol for all endpoints (virtual private cloud subnets) in an endpoint group to accept client traffic on.</p>"""
    endpoint_descriptions: NotRequired[
        "capo_global_accelerator.types.custom_routing_endpoint_descriptions.CustomRoutingEndpointDescriptions"
    ]
    """<p>For a custom routing accelerator, describes the endpoints (virtual private cloud subnets) in an endpoint group to accept client traffic on.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomRoutingEndpointGroup:
    out: CustomRoutingEndpointGroup = {}  # type: ignore[typeddict-item]
    if data.get("EndpointGroupArn") is not None:
        out["endpoint_group_arn"] = data["EndpointGroupArn"]
    if data.get("EndpointGroupRegion") is not None:
        out["endpoint_group_region"] = data["EndpointGroupRegion"]
    if data.get("DestinationDescriptions") is not None:
        import capo_global_accelerator.types.custom_routing_destination_descriptions

        out["destination_descriptions"] = (
            capo_global_accelerator.types.custom_routing_destination_descriptions._deserialize_aws_json_1_1(
                data["DestinationDescriptions"]
            )
        )
    if data.get("EndpointDescriptions") is not None:
        import capo_global_accelerator.types.custom_routing_endpoint_descriptions

        out["endpoint_descriptions"] = (
            capo_global_accelerator.types.custom_routing_endpoint_descriptions._deserialize_aws_json_1_1(
                data["EndpointDescriptions"]
            )
        )
    return out
