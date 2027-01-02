"""Generated from Smithy shape ``com.amazonaws.ec2#CoipPoolIdSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.ipv4_pool_coip_id

CoipPoolIdSet: TypeAlias = list["capo_ec2.types.ipv4_pool_coip_id.Ipv4PoolCoipId"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CoipPoolIdSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
