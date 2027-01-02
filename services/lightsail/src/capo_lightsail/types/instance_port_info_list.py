"""Generated from Smithy shape ``com.amazonaws.lightsail#InstancePortInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.instance_port_info

InstancePortInfoList: TypeAlias = list[
    "capo_lightsail.types.instance_port_info.InstancePortInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstancePortInfoList:
    import capo_lightsail.types.instance_port_info

    out: InstancePortInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.instance_port_info._deserialize_aws_json_1_1(item)
        )
    return out
