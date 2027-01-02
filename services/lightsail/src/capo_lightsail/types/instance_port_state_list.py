"""Generated from Smithy shape ``com.amazonaws.lightsail#InstancePortStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.instance_port_state

InstancePortStateList: TypeAlias = list[
    "capo_lightsail.types.instance_port_state.InstancePortState"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstancePortStateList:
    import capo_lightsail.types.instance_port_state

    out: InstancePortStateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.instance_port_state._deserialize_aws_json_1_1(item)
        )
    return out
