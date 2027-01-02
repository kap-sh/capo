"""Generated from Smithy shape ``com.amazonaws.ec2#AssociatedKmsKeySet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.associated_kms_key

AssociatedKmsKeySet: TypeAlias = list[
    "capo_ec2.types.associated_kms_key.AssociatedKmsKey"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssociatedKmsKeySet:
    import capo_ec2.types.associated_kms_key

    out: AssociatedKmsKeySet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.associated_kms_key._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> AssociatedKmsKeySet:
    import capo_ec2.types.associated_kms_key

    out: AssociatedKmsKeySet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.associated_kms_key._deserialize_ec2_query(child))
    return out
