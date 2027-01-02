"""Generated from Smithy shape ``com.amazonaws.drs#PutLaunchActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_action_category
    import capo_drs.types.launch_action_description
    import capo_drs.types.launch_action_id
    import capo_drs.types.launch_action_name
    import capo_drs.types.launch_action_order
    import capo_drs.types.launch_action_parameters
    import capo_drs.types.launch_action_resource_id
    import capo_drs.types.launch_action_type
    import capo_drs.types.launch_action_version
    import capo_drs.types.ssm_document_name


class PutLaunchActionResponse(TypedDict, closed=True):
    resource_id: NotRequired[
        "capo_drs.types.launch_action_resource_id.LaunchActionResourceId"
    ]
    action_id: NotRequired["capo_drs.types.launch_action_id.LaunchActionId"]
    action_code: NotRequired["capo_drs.types.ssm_document_name.SsmDocumentName"]
    """<p>Launch action code.</p>"""
    type: NotRequired["capo_drs.types.launch_action_type.LaunchActionType"]
    """<p>Launch action type.</p>"""
    name: NotRequired["capo_drs.types.launch_action_name.LaunchActionName"]
    active: NotRequired["bool"]
    """<p>Whether the launch action is active.</p>"""
    order: NotRequired["capo_drs.types.launch_action_order.LaunchActionOrder"]
    action_version: NotRequired[
        "capo_drs.types.launch_action_version.LaunchActionVersion"
    ]
    optional: NotRequired["bool"]
    """<p>Whether the launch will not be marked as failed if this action fails.</p>"""
    parameters: NotRequired[
        "capo_drs.types.launch_action_parameters.LaunchActionParameters"
    ]
    description: NotRequired[
        "capo_drs.types.launch_action_description.LaunchActionDescription"
    ]
    category: NotRequired["capo_drs.types.launch_action_category.LaunchActionCategory"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutLaunchActionResponse:
    out: PutLaunchActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    if data.get("actionCode") is not None:
        out["action_code"] = data["actionCode"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("active") is not None:
        out["active"] = data["active"]
    if data.get("order") is not None:
        out["order"] = data["order"]
    if data.get("actionVersion") is not None:
        out["action_version"] = data["actionVersion"]
    if data.get("optional") is not None:
        out["optional"] = data["optional"]
    if data.get("parameters") is not None:
        import capo_drs.types.launch_action_parameters

        out["parameters"] = capo_drs.types.launch_action_parameters._deserialize_json(
            data["parameters"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("category") is not None:
        out["category"] = data["category"]
    return out
