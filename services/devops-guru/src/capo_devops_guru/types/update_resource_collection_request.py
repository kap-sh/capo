"""Generated from Smithy shape ``com.amazonaws.devopsguru#UpdateResourceCollectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.update_resource_collection_action
    import capo_devops_guru.types.update_resource_collection_filter


class UpdateResourceCollectionRequest(TypedDict, closed=True):
    action: "capo_devops_guru.types.update_resource_collection_action.UpdateResourceCollectionAction"
    """<p> Specifies if the resource collection in the request is added or deleted to the resource collection. </p>"""
    resource_collection: "capo_devops_guru.types.update_resource_collection_filter.UpdateResourceCollectionFilter"


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateResourceCollectionRequest) -> dict:
    out: dict = {}
    import capo_devops_guru.types.update_resource_collection_action

    out["Action"] = (
        capo_devops_guru.types.update_resource_collection_action._serialize_json(
            value["action"]
        )
    )
    import capo_devops_guru.types.update_resource_collection_filter

    out["ResourceCollection"] = (
        capo_devops_guru.types.update_resource_collection_filter._serialize_json(
            value["resource_collection"]
        )
    )
    return out
