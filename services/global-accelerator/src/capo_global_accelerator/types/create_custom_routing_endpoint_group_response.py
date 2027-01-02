"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CreateCustomRoutingEndpointGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_endpoint_group


class CreateCustomRoutingEndpointGroupResponse(TypedDict, closed=True):
    endpoint_group: NotRequired[
        "capo_global_accelerator.types.custom_routing_endpoint_group.CustomRoutingEndpointGroup"
    ]
    """<p>The information about the endpoint group created for a custom routing accelerator.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCustomRoutingEndpointGroupResponse:
    out: CreateCustomRoutingEndpointGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointGroup") is not None:
        import capo_global_accelerator.types.custom_routing_endpoint_group

        out["endpoint_group"] = (
            capo_global_accelerator.types.custom_routing_endpoint_group._deserialize_aws_json_1_1(
                data["EndpointGroup"]
            )
        )
    return out
