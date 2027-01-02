"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CallingRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.calling_region

CallingRegionList: TypeAlias = list[
    "capo_chime_sdk_voice.types.calling_region.CallingRegion"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CallingRegionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CallingRegionList:
    return [item for item in data if item is not None]
