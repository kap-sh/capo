"""Generated from Smithy shape ``com.amazonaws.lightsail#StaticIpList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.static_ip

StaticIpList: TypeAlias = list["capo_lightsail.types.static_ip.StaticIp"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StaticIpList:
    import capo_lightsail.types.static_ip

    out: StaticIpList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.static_ip._deserialize_aws_json_1_1(item))
    return out
