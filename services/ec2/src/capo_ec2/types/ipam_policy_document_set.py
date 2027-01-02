"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPolicyDocumentSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_policy_document

IpamPolicyDocumentSet: TypeAlias = list[
    "capo_ec2.types.ipam_policy_document.IpamPolicyDocument"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamPolicyDocumentSet:
    import capo_ec2.types.ipam_policy_document

    out: IpamPolicyDocumentSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_policy_document._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamPolicyDocumentSet:
    import capo_ec2.types.ipam_policy_document

    out: IpamPolicyDocumentSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_policy_document._deserialize_ec2_query(child))
    return out
