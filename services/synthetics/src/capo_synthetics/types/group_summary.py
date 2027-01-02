"""Generated from Smithy shape ``com.amazonaws.synthetics#GroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.group_arn
    import capo_synthetics.types.group_name
    import capo_synthetics.types.string


class GroupSummary(TypedDict, closed=True):
    id: NotRequired["capo_synthetics.types.string.String"]
    """<p>The unique ID of the group.</p>"""
    name: NotRequired["capo_synthetics.types.group_name.GroupName"]
    """<p>The name of the group.</p>"""
    arn: NotRequired["capo_synthetics.types.group_arn.GroupArn"]
    """<p>The ARN of the group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupSummary:
    out: GroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
