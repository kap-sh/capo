"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEncryptionControlList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_encryption_control

VpcEncryptionControlList: TypeAlias = list[
    "capo_ec2.types.vpc_encryption_control.VpcEncryptionControl"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcEncryptionControlList:
    import capo_ec2.types.vpc_encryption_control

    out: VpcEncryptionControlList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.vpc_encryption_control._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpcEncryptionControlList:
    import capo_ec2.types.vpc_encryption_control

    out: VpcEncryptionControlList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.vpc_encryption_control._deserialize_ec2_query(child))
    return out
