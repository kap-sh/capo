"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateServiceFunctionResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.entity_id
    import capo_resiliencehubv2.types.resource_list


class CreateServiceFunctionResourcesRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    service_function_id: "capo_resiliencehubv2.types.entity_id.EntityId"
    """<p>The identifier of the service function to associate resources with.</p>"""
    resources: "capo_resiliencehubv2.types.resource_list.ResourceList"
    """<p>The list of resources to associate with the service function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateServiceFunctionResourcesRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    out["serviceFunctionId"] = value["service_function_id"]
    import capo_resiliencehubv2.types.resource_list

    out["resources"] = capo_resiliencehubv2.types.resource_list._serialize_json(
        value["resources"]
    )
    return out
