"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServicePowerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_power

ContainerServicePowerList: TypeAlias = list[
    "capo_lightsail.types.container_service_power.ContainerServicePower"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerServicePowerList:
    import capo_lightsail.types.container_service_power

    out: ContainerServicePowerList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.container_service_power._deserialize_aws_json_1_1(item)
        )
    return out
