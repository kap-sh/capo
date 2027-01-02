"""Generated from Smithy shape ``com.amazonaws.lightsail#PortInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.port_info

PortInfoList: TypeAlias = list["capo_lightsail.types.port_info.PortInfo"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PortInfoList) -> list:
    import capo_lightsail.types.port_info

    out: list = []
    for item in value:
        out.append(capo_lightsail.types.port_info._serialize_aws_json_1_1(item))
    return out
