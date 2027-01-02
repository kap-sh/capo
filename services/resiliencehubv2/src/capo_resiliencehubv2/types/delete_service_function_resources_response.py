"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeleteServiceFunctionResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.entity_id
    import capo_resiliencehubv2.types.resource_list


class DeleteServiceFunctionResourcesResponse(TypedDict, closed=True):
    service_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    service_function_id: NotRequired["capo_resiliencehubv2.types.entity_id.EntityId"]
    """<p>The identifier of the service function.</p>"""
    resources: NotRequired["capo_resiliencehubv2.types.resource_list.ResourceList"]
    """<p>The list of resources that were removed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteServiceFunctionResourcesResponse:
    out: DeleteServiceFunctionResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("serviceFunctionId") is not None:
        out["service_function_id"] = data["serviceFunctionId"]
    if data.get("resources") is not None:
        import capo_resiliencehubv2.types.resource_list

        out["resources"] = capo_resiliencehubv2.types.resource_list._deserialize_json(
            data["resources"]
        )
    return out
