"""Generated from Smithy shape ``com.amazonaws.guardduty#Ec2NetworkInterfaceUids``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

Ec2NetworkInterfaceUids: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Ec2NetworkInterfaceUids:
    return [item for item in data if item is not None]
