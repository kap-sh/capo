"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#PortMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.port_mapping

PortMappings: TypeAlias = list["capo_global_accelerator.types.port_mapping.PortMapping"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PortMappings:
    import capo_global_accelerator.types.port_mapping

    out: PortMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.port_mapping._deserialize_aws_json_1_1(item)
        )
    return out
