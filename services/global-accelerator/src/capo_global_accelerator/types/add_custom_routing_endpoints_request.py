"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#AddCustomRoutingEndpointsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_endpoint_configurations
    import capo_global_accelerator.types.generic_string


class AddCustomRoutingEndpointsRequest(TypedDict, closed=True):
    endpoint_configurations: "capo_global_accelerator.types.custom_routing_endpoint_configurations.CustomRoutingEndpointConfigurations"
    """<p>The list of endpoint objects to add to a custom routing accelerator.</p>"""
    endpoint_group_arn: "capo_global_accelerator.types.generic_string.GenericString"
    """<p>The Amazon Resource Name (ARN) of the endpoint group for the custom routing endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddCustomRoutingEndpointsRequest) -> dict:
    out: dict = {}
    import capo_global_accelerator.types.custom_routing_endpoint_configurations

    out["EndpointConfigurations"] = (
        capo_global_accelerator.types.custom_routing_endpoint_configurations._serialize_aws_json_1_1(
            value["endpoint_configurations"]
        )
    )
    out["EndpointGroupArn"] = value["endpoint_group_arn"]
    return out
