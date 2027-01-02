"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#DestinationPorts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.port_number

DestinationPorts: TypeAlias = list[
    "capo_global_accelerator.types.port_number.PortNumber"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DestinationPorts) -> list:
    return list(value)
