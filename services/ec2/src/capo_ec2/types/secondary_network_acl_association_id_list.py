"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclAssociationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_association_id

SecondaryNetworkAclAssociationIdList: TypeAlias = list[
    "capo_ec2.types.secondary_network_acl_association_id.SecondaryNetworkAclAssociationId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecondaryNetworkAclAssociationIdList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
