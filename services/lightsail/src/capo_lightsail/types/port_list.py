"""Generated from Smithy shape ``com.amazonaws.lightsail#PortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.port

PortList: TypeAlias = list["capo_lightsail.types.port.Port"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PortList:
    return [item for item in data if item is not None]
