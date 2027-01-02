"""Generated from Smithy shape ``com.amazonaws.devicefarm#InstanceProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.instance_profile

InstanceProfiles: TypeAlias = list[
    "capo_device_farm.types.instance_profile.InstanceProfile"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceProfiles:
    import capo_device_farm.types.instance_profile

    out: InstanceProfiles = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.instance_profile._deserialize_aws_json_1_1(item)
        )
    return out
