"""Generated from Smithy shape ``com.amazonaws.ecs#GpuDevices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.gpu_device

GpuDevices: TypeAlias = list["capo_ecs.types.gpu_device.GpuDevice"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GpuDevices:
    import capo_ecs.types.gpu_device

    out: GpuDevices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.gpu_device._deserialize_aws_json_1_1(item))
    return out
