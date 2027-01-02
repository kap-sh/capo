"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListCustomRoutingPortMappingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.generic_string
    import capo_global_accelerator.types.port_mappings


class ListCustomRoutingPortMappingsResponse(TypedDict, closed=True):
    port_mappings: NotRequired[
        "capo_global_accelerator.types.port_mappings.PortMappings"
    ]
    """<p>The port mappings for a custom routing accelerator.</p>"""
    next_token: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The token for the next set of results. You receive this token from a previous call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCustomRoutingPortMappingsResponse:
    out: ListCustomRoutingPortMappingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PortMappings") is not None:
        import capo_global_accelerator.types.port_mappings

        out["port_mappings"] = (
            capo_global_accelerator.types.port_mappings._deserialize_aws_json_1_1(
                data["PortMappings"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
