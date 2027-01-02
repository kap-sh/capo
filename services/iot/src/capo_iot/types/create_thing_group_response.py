"""Generated from Smithy shape ``com.amazonaws.iot#CreateThingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.thing_group_arn
    import capo_iot.types.thing_group_id
    import capo_iot.types.thing_group_name


class CreateThingGroupResponse(TypedDict, closed=True):
    thing_group_name: NotRequired["capo_iot.types.thing_group_name.ThingGroupName"]
    """<p>The thing group name.</p>"""
    thing_group_arn: NotRequired["capo_iot.types.thing_group_arn.ThingGroupArn"]
    """<p>The thing group ARN.</p>"""
    thing_group_id: NotRequired["capo_iot.types.thing_group_id.ThingGroupId"]
    """<p>The thing group ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateThingGroupResponse:
    out: CreateThingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("thingGroupName") is not None:
        out["thing_group_name"] = data["thingGroupName"]
    if data.get("thingGroupArn") is not None:
        out["thing_group_arn"] = data["thingGroupArn"]
    if data.get("thingGroupId") is not None:
        out["thing_group_id"] = data["thingGroupId"]
    return out
