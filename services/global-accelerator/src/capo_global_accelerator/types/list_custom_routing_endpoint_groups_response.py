"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListCustomRoutingEndpointGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_endpoint_groups
    import capo_global_accelerator.types.generic_string


class ListCustomRoutingEndpointGroupsResponse(TypedDict, closed=True):
    endpoint_groups: NotRequired[
        "capo_global_accelerator.types.custom_routing_endpoint_groups.CustomRoutingEndpointGroups"
    ]
    """<p>The list of the endpoint groups associated with a listener for a custom routing accelerator.</p>"""
    next_token: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The token for the next set of results. You receive this token from a previous call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCustomRoutingEndpointGroupsResponse:
    out: ListCustomRoutingEndpointGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointGroups") is not None:
        import capo_global_accelerator.types.custom_routing_endpoint_groups

        out["endpoint_groups"] = (
            capo_global_accelerator.types.custom_routing_endpoint_groups._deserialize_aws_json_1_1(
                data["EndpointGroups"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
