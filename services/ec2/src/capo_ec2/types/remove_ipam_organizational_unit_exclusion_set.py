"""Generated from Smithy shape ``com.amazonaws.ec2#RemoveIpamOrganizationalUnitExclusionSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.remove_ipam_organizational_unit_exclusion

RemoveIpamOrganizationalUnitExclusionSet: TypeAlias = list[
    "capo_ec2.types.remove_ipam_organizational_unit_exclusion.RemoveIpamOrganizationalUnitExclusion"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RemoveIpamOrganizationalUnitExclusionSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.remove_ipam_organizational_unit_exclusion

        capo_ec2.types.remove_ipam_organizational_unit_exclusion._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
