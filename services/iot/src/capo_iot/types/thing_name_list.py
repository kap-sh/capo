"""Generated from Smithy shape ``com.amazonaws.iot#ThingNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_name

ThingNameList: TypeAlias = list["capo_iot.types.thing_name.ThingName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThingNameList:
    return [item for item in data if item is not None]
