"""Generated from Smithy shape ``com.amazonaws.securityhub#VpcInfoIpv6CidrBlockSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.vpc_info_ipv6_cidr_block_set_details

VpcInfoIpv6CidrBlockSetList: TypeAlias = list[
    "capo_securityhub.types.vpc_info_ipv6_cidr_block_set_details.VpcInfoIpv6CidrBlockSetDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VpcInfoIpv6CidrBlockSetList) -> list:
    import capo_securityhub.types.vpc_info_ipv6_cidr_block_set_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.vpc_info_ipv6_cidr_block_set_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> VpcInfoIpv6CidrBlockSetList:
    import capo_securityhub.types.vpc_info_ipv6_cidr_block_set_details

    out: VpcInfoIpv6CidrBlockSetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.vpc_info_ipv6_cidr_block_set_details._deserialize_json(
                item
            )
        )
    return out
