"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#UpdateScopeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.scope_id
    import capo_networkflowmonitor.types.target_resource_list


class UpdateScopeInput(TypedDict, closed=True):
    scope_id: "capo_networkflowmonitor.types.scope_id.ScopeId"
    """<p>The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account.</p>"""
    resources_to_add: NotRequired[
        "capo_networkflowmonitor.types.target_resource_list.TargetResourceList"
    ]
    """<p>A list of resources to add to a scope.</p>"""
    resources_to_delete: NotRequired[
        "capo_networkflowmonitor.types.target_resource_list.TargetResourceList"
    ]
    """<p>A list of resources to delete from a scope.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateScopeInput) -> dict:
    out: dict = {}
    if "resources_to_add" in value:
        import capo_networkflowmonitor.types.target_resource_list

        out["resourcesToAdd"] = (
            capo_networkflowmonitor.types.target_resource_list._serialize_json(
                value["resources_to_add"]
            )
        )
    if "resources_to_delete" in value:
        import capo_networkflowmonitor.types.target_resource_list

        out["resourcesToDelete"] = (
            capo_networkflowmonitor.types.target_resource_list._serialize_json(
                value["resources_to_delete"]
            )
        )
    return out
