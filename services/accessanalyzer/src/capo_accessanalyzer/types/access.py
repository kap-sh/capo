"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#Access``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.actions_list
    import capo_accessanalyzer.types.resources_list


class Access(TypedDict, closed=True):
    actions: "capo_accessanalyzer.types.actions_list.ActionsList"
    """<p>A list of actions for the access permissions. Any strings that can be used as an action in an IAM policy can be used in the list of actions to check.</p>"""
    resources: "capo_accessanalyzer.types.resources_list.ResourcesList"
    """<p>A list of resources for the access permissions. Any strings that can be used as an Amazon Resource Name (ARN) in an IAM policy can be used in the list of resources to check. You can only use a wildcard in the portion of the ARN that specifies the resource ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Access) -> dict:
    out: dict = {}
    import capo_accessanalyzer.types.actions_list

    out["actions"] = capo_accessanalyzer.types.actions_list._serialize_json(
        value.get("actions", [])
    )
    import capo_accessanalyzer.types.resources_list

    out["resources"] = capo_accessanalyzer.types.resources_list._serialize_json(
        value.get("resources", [])
    )
    return out
