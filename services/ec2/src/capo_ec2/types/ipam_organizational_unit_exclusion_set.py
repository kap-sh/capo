"""Generated from Smithy shape ``com.amazonaws.ec2#IpamOrganizationalUnitExclusionSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_organizational_unit_exclusion

IpamOrganizationalUnitExclusionSet: TypeAlias = list[
    "capo_ec2.types.ipam_organizational_unit_exclusion.IpamOrganizationalUnitExclusion"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamOrganizationalUnitExclusionSet:
    import capo_ec2.types.ipam_organizational_unit_exclusion

    out: IpamOrganizationalUnitExclusionSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipam_organizational_unit_exclusion._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> IpamOrganizationalUnitExclusionSet:
    import capo_ec2.types.ipam_organizational_unit_exclusion

    out: IpamOrganizationalUnitExclusionSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipam_organizational_unit_exclusion._deserialize_ec2_query(
                child
            )
        )
    return out
