"""Generated from Smithy shape ``com.amazonaws.batch#PlatformCapabilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.platform_capability

PlatformCapabilityList: TypeAlias = list[
    "capo_batch.types.platform_capability.PlatformCapability"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PlatformCapabilityList) -> list:
    import capo_batch.types.platform_capability

    out: list = []
    for item in value:
        out.append(capo_batch.types.platform_capability._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PlatformCapabilityList:
    import capo_batch.types.platform_capability

    out: PlatformCapabilityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.platform_capability._deserialize_json(item))
    return out
