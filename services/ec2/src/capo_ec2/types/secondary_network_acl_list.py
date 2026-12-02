"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl

SecondaryNetworkAclList: TypeAlias = list[
    "capo_ec2.types.secondary_network_acl.SecondaryNetworkAcl"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAclList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.secondary_network_acl

        capo_ec2.types.secondary_network_acl.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclList:
    import capo_ec2.types.secondary_network_acl

    out: SecondaryNetworkAclList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.secondary_network_acl.deserialize_ec2_query(child))
    return out


def deserialize_ec2_query_flat(parent: Element, tag: str) -> SecondaryNetworkAclList:
    import capo_ec2.types.secondary_network_acl

    out: SecondaryNetworkAclList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.secondary_network_acl.deserialize_ec2_query(child))
    return out
