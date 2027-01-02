"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListCustomRoutingPortMappingsByDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.destination_port_mappings
    import capo_global_accelerator.types.generic_string


class ListCustomRoutingPortMappingsByDestinationResponse(TypedDict, closed=True):
    destination_port_mappings: NotRequired[
        "capo_global_accelerator.types.destination_port_mappings.DestinationPortMappings"
    ]
    """<p>The port mappings for the endpoint IP address that you specified in the request.</p>"""
    next_token: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The token for the next set of results. You receive this token from a previous call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListCustomRoutingPortMappingsByDestinationResponse:
    out: ListCustomRoutingPortMappingsByDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("DestinationPortMappings") is not None:
        import capo_global_accelerator.types.destination_port_mappings

        out["destination_port_mappings"] = (
            capo_global_accelerator.types.destination_port_mappings._deserialize_aws_json_1_1(
                data["DestinationPortMappings"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
