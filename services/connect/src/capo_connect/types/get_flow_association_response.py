"""Generated from Smithy shape ``com.amazonaws.connect#GetFlowAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.flow_association_resource_type


class GetFlowAssociationResponse(TypedDict, closed=True):
    resource_id: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The identifier of the resource.</p>"""
    flow_id: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The identifier of the flow.</p>"""
    resource_type: NotRequired[
        "capo_connect.types.flow_association_resource_type.FlowAssociationResourceType"
    ]
    """<p>A valid resource type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFlowAssociationResponse:
    out: GetFlowAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("FlowId") is not None:
        out["flow_id"] = data["FlowId"]
    if data.get("ResourceType") is not None:
        import capo_connect.types.flow_association_resource_type

        out["resource_type"] = (
            capo_connect.types.flow_association_resource_type._deserialize_json(
                data["ResourceType"]
            )
        )
    return out
