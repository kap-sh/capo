"""Generated from Smithy shape ``com.amazonaws.qbusiness#ActionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.string


class ActionSummary(TypedDict, closed=True):
    action_identifier: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The identifier of an Amazon Q Business plugin action.</p>"""
    display_name: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The display name assigned by Amazon Q Business to a plugin action. You can't modify this value.</p>"""
    instruction_example: NotRequired["capo_qbusiness.types.string.String"]
    """<p>An Amazon Q Business suggested prompt and end user can use to invoke a plugin action. This value can be modified and sent as input to initiate an action. For example:</p> <ul> <li> <p>Create a Jira task</p> </li> <li> <p>Create a chat assistant task to find the root cause of a specific incident</p> </li> </ul>"""
    description: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The description of an Amazon Q Business plugin action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionSummary:
    out: ActionSummary = {}  # type: ignore[typeddict-item]
    if data.get("actionIdentifier") is not None:
        out["action_identifier"] = data["actionIdentifier"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("instructionExample") is not None:
        out["instruction_example"] = data["instructionExample"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
