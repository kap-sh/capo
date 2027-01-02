"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.entity_id
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.service_resource_list


class ListResourcesResponse(TypedDict, closed=True):
    service_function_id: NotRequired["capo_resiliencehubv2.types.entity_id.EntityId"]
    """<p>The service function identifier for the returned resources.</p>"""
    service_resources: NotRequired[
        "capo_resiliencehubv2.types.service_resource_list.ServiceResourceList"
    ]
    """<p>The list of service resources.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourcesResponse:
    out: ListResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceFunctionId") is not None:
        out["service_function_id"] = data["serviceFunctionId"]
    if data.get("serviceResources") is not None:
        import capo_resiliencehubv2.types.service_resource_list

        out["service_resources"] = (
            capo_resiliencehubv2.types.service_resource_list._deserialize_json(
                data["serviceResources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
