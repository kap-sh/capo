"""Generated from Smithy shape ``com.amazonaws.iotdataplane#NamedShadowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_data_plane.types.shadow_name

NamedShadowList: TypeAlias = list["capo_iot_data_plane.types.shadow_name.ShadowName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NamedShadowList:
    return [item for item in data if item is not None]
