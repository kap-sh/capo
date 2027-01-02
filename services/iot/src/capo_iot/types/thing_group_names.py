"""Generated from Smithy shape ``com.amazonaws.iot#ThingGroupNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_group_name

ThingGroupNames: TypeAlias = list["capo_iot.types.thing_group_name.ThingGroupName"]


# --- restJson1 ser/de ---
def _serialize_json(value: ThingGroupNames) -> list:
    return list(value)


def _deserialize_json(data: list) -> ThingGroupNames:
    return [item for item in data if item is not None]
