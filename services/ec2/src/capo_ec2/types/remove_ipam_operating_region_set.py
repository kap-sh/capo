"""Generated from Smithy shape ``com.amazonaws.ec2#RemoveIpamOperatingRegionSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.remove_ipam_operating_region

RemoveIpamOperatingRegionSet: TypeAlias = list[
    "capo_ec2.types.remove_ipam_operating_region.RemoveIpamOperatingRegion"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RemoveIpamOperatingRegionSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.remove_ipam_operating_region

        capo_ec2.types.remove_ipam_operating_region._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
