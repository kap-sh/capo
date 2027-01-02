"""Generated from Smithy shape ``com.amazonaws.ec2#VpcBlockPublicAccessExclusionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.vpc_block_public_access_exclusion_id

VpcBlockPublicAccessExclusionIdList: TypeAlias = list[
    "capo_ec2.types.vpc_block_public_access_exclusion_id.VpcBlockPublicAccessExclusionId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VpcBlockPublicAccessExclusionIdList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
