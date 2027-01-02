"""Generated from Smithy shape ``com.amazonaws.ec2#PublicIpv4PoolIdStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.ipv4_pool_ec2_id

PublicIpv4PoolIdStringList: TypeAlias = list[
    "capo_ec2.types.ipv4_pool_ec2_id.Ipv4PoolEc2Id"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PublicIpv4PoolIdStringList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
