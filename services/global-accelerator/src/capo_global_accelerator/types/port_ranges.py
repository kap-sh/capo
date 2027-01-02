"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#PortRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.port_range

PortRanges: TypeAlias = list["capo_global_accelerator.types.port_range.PortRange"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PortRanges) -> list:
    import capo_global_accelerator.types.port_range

    out: list = []
    for item in value:
        out.append(
            capo_global_accelerator.types.port_range._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PortRanges:
    import capo_global_accelerator.types.port_range

    out: PortRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.port_range._deserialize_aws_json_1_1(item)
        )
    return out
