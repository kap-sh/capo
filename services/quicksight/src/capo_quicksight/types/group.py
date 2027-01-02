"""Generated from Smithy shape ``com.amazonaws.quicksight#Group``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.group_description
    import capo_quicksight.types.group_name
    import capo_quicksight.types.string


class Group(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the group.</p>"""
    group_name: NotRequired["capo_quicksight.types.group_name.GroupName"]
    """<p>The name of the group.</p>"""
    description: NotRequired["capo_quicksight.types.group_description.GroupDescription"]
    """<p>The group description.</p>"""
    principal_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The principal ID of the group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Group:
    out: Group = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("PrincipalId") is not None:
        out["principal_id"] = data["PrincipalId"]
    return out
