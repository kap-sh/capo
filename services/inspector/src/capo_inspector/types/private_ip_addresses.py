"""Generated from Smithy shape ``com.amazonaws.inspector#PrivateIpAddresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.private_ip

PrivateIpAddresses: TypeAlias = list["capo_inspector.types.private_ip.PrivateIp"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PrivateIpAddresses:
    import capo_inspector.types.private_ip

    out: PrivateIpAddresses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.private_ip._deserialize_aws_json_1_1(item))
    return out
