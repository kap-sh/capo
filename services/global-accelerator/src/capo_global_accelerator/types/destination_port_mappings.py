"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#DestinationPortMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.destination_port_mapping

DestinationPortMappings: TypeAlias = list[
    "capo_global_accelerator.types.destination_port_mapping.DestinationPortMapping"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DestinationPortMappings:
    import capo_global_accelerator.types.destination_port_mapping

    out: DestinationPortMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.destination_port_mapping._deserialize_aws_json_1_1(
                item
            )
        )
    return out
