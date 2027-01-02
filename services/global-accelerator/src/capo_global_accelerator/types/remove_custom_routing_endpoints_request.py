"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#RemoveCustomRoutingEndpointsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.endpoint_ids
    import capo_global_accelerator.types.generic_string


class RemoveCustomRoutingEndpointsRequest(TypedDict, closed=True):
    endpoint_ids: "capo_global_accelerator.types.endpoint_ids.EndpointIds"
    """<p>The IDs for the endpoints. For custom routing accelerators, endpoint IDs are the virtual private cloud (VPC) subnet IDs. </p>"""
    endpoint_group_arn: "capo_global_accelerator.types.generic_string.GenericString"
    """<p>The Amazon Resource Name (ARN) of the endpoint group to remove endpoints from.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveCustomRoutingEndpointsRequest) -> dict:
    out: dict = {}
    import capo_global_accelerator.types.endpoint_ids

    out["EndpointIds"] = (
        capo_global_accelerator.types.endpoint_ids._serialize_aws_json_1_1(
            value["endpoint_ids"]
        )
    )
    out["EndpointGroupArn"] = value["endpoint_group_arn"]
    return out
