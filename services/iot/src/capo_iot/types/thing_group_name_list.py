"""Generated from Smithy shape ``com.amazonaws.iot#ThingGroupNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_group_name

ThingGroupNameList: TypeAlias = list["capo_iot.types.thing_group_name.ThingGroupName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThingGroupNameList:
    return [item for item in data if item is not None]
