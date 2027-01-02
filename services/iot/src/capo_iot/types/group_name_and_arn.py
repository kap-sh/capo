"""Generated from Smithy shape ``com.amazonaws.iot#GroupNameAndArn``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.thing_group_arn
    import capo_iot.types.thing_group_name


class GroupNameAndArn(TypedDict, closed=True):
    group_name: NotRequired["capo_iot.types.thing_group_name.ThingGroupName"]
    """<p>The group name.</p>"""
    group_arn: NotRequired["capo_iot.types.thing_group_arn.ThingGroupArn"]
    """<p>The group ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupNameAndArn:
    out: GroupNameAndArn = {}  # type: ignore[typeddict-item]
    if data.get("groupName") is not None:
        out["group_name"] = data["groupName"]
    if data.get("groupArn") is not None:
        out["group_arn"] = data["groupArn"]
    return out
