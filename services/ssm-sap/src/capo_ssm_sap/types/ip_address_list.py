"""Generated from Smithy shape ``com.amazonaws.ssmsap#IpAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.ip_address_member

IpAddressList: TypeAlias = list["capo_ssm_sap.types.ip_address_member.IpAddressMember"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IpAddressList:
    import capo_ssm_sap.types.ip_address_member

    out: IpAddressList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.ip_address_member._deserialize_json(item))
    return out
