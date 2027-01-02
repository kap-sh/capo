"""Generated from Smithy shape ``com.amazonaws.ec2#AllowedPrincipalSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.allowed_principal

AllowedPrincipalSet: TypeAlias = list[
    "capo_ec2.types.allowed_principal.AllowedPrincipal"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AllowedPrincipalSet:
    import capo_ec2.types.allowed_principal

    out: AllowedPrincipalSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.allowed_principal._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> AllowedPrincipalSet:
    import capo_ec2.types.allowed_principal

    out: AllowedPrincipalSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.allowed_principal._deserialize_ec2_query(child))
    return out
