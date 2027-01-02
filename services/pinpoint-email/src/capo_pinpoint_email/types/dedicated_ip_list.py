"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DedicatedIpList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.dedicated_ip

DedicatedIpList: TypeAlias = list["capo_pinpoint_email.types.dedicated_ip.DedicatedIp"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DedicatedIpList:
    import capo_pinpoint_email.types.dedicated_ip

    out: DedicatedIpList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint_email.types.dedicated_ip._deserialize_json(item))
    return out
