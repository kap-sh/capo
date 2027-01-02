"""Generated from Smithy shape ``com.amazonaws.lightsail#InstancePlatformList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.instance_platform

InstancePlatformList: TypeAlias = list[
    "capo_lightsail.types.instance_platform.InstancePlatform"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstancePlatformList:
    import capo_lightsail.types.instance_platform

    out: InstancePlatformList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.instance_platform._deserialize_aws_json_1_1(item)
        )
    return out
