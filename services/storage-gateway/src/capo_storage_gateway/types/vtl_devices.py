"""Generated from Smithy shape ``com.amazonaws.storagegateway#VTLDevices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.vtl_device

VTLDevices: TypeAlias = list["capo_storage_gateway.types.vtl_device.VTLDevice"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VTLDevices:
    import capo_storage_gateway.types.vtl_device

    out: VTLDevices = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.vtl_device._deserialize_aws_json_1_1(item)
        )
    return out
