"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_association

SecondaryNetworkAclAssociationList: TypeAlias = list[
    "capo_ec2.types.secondary_network_acl_association.SecondaryNetworkAclAssociation"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAclAssociationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.secondary_network_acl_association

        capo_ec2.types.secondary_network_acl_association.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclAssociationList:
    import capo_ec2.types.secondary_network_acl_association

    out: SecondaryNetworkAclAssociationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.secondary_network_acl_association.deserialize_ec2_query(
                child
            )
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> SecondaryNetworkAclAssociationList:
    import capo_ec2.types.secondary_network_acl_association

    out: SecondaryNetworkAclAssociationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.secondary_network_acl_association.deserialize_ec2_query(
                child
            )
        )
    return out
