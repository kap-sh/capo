"""Generated from Smithy shape ``com.amazonaws.ec2#GroupIdentifierSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.security_group_identifier

GroupIdentifierSet: TypeAlias = list[
    "capo_ec2.types.security_group_identifier.SecurityGroupIdentifier"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GroupIdentifierSet:
    import capo_ec2.types.security_group_identifier

    out: GroupIdentifierSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.security_group_identifier._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> GroupIdentifierSet:
    import capo_ec2.types.security_group_identifier

    out: GroupIdentifierSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.security_group_identifier._deserialize_ec2_query(child)
        )
    return out
