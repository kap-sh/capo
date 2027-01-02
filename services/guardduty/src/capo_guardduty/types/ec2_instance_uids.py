"""Generated from Smithy shape ``com.amazonaws.guardduty#Ec2InstanceUids``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.ec2_instance_uid

Ec2InstanceUids: TypeAlias = list[
    "capo_guardduty.types.ec2_instance_uid.Ec2InstanceUid"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Ec2InstanceUids:
    return [item for item in data if item is not None]
