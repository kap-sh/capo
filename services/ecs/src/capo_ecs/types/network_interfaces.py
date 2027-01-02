"""Generated from Smithy shape ``com.amazonaws.ecs#NetworkInterfaces``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.network_interface

NetworkInterfaces: TypeAlias = list["capo_ecs.types.network_interface.NetworkInterface"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NetworkInterfaces:
    import capo_ecs.types.network_interface

    out: NetworkInterfaces = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.network_interface._deserialize_aws_json_1_1(item))
    return out
