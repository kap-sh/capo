"""Generated from Smithy shape ``com.amazonaws.iot#RemoveThingFromThingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.thing_arn
    import capo_iot.types.thing_group_arn
    import capo_iot.types.thing_group_name
    import capo_iot.types.thing_name


class RemoveThingFromThingGroupRequest(TypedDict, closed=True):
    thing_group_name: NotRequired["capo_iot.types.thing_group_name.ThingGroupName"]
    """<p>The group name.</p>"""
    thing_group_arn: NotRequired["capo_iot.types.thing_group_arn.ThingGroupArn"]
    """<p>The group ARN.</p>"""
    thing_name: NotRequired["capo_iot.types.thing_name.ThingName"]
    """<p>The name of the thing to remove from the group.</p>"""
    thing_arn: NotRequired["capo_iot.types.thing_arn.ThingArn"]
    """<p>The ARN of the thing to remove from the group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoveThingFromThingGroupRequest) -> dict:
    out: dict = {}
    if "thing_group_name" in value:
        out["thingGroupName"] = value["thing_group_name"]
    if "thing_group_arn" in value:
        out["thingGroupArn"] = value["thing_group_arn"]
    if "thing_name" in value:
        out["thingName"] = value["thing_name"]
    if "thing_arn" in value:
        out["thingArn"] = value["thing_arn"]
    return out
