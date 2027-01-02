"""Generated from Smithy shape ``com.amazonaws.guardduty#ContainerUids``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.container_uid

ContainerUids: TypeAlias = list["capo_guardduty.types.container_uid.ContainerUid"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContainerUids:
    return [item for item in data if item is not None]
