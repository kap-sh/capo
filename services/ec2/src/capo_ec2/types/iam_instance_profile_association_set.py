"""Generated from Smithy shape ``com.amazonaws.ec2#IamInstanceProfileAssociationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.iam_instance_profile_association

IamInstanceProfileAssociationSet: TypeAlias = list[
    "capo_ec2.types.iam_instance_profile_association.IamInstanceProfileAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IamInstanceProfileAssociationSet:
    import capo_ec2.types.iam_instance_profile_association

    out: IamInstanceProfileAssociationSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.iam_instance_profile_association._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> IamInstanceProfileAssociationSet:
    import capo_ec2.types.iam_instance_profile_association

    out: IamInstanceProfileAssociationSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.iam_instance_profile_association._deserialize_ec2_query(
                child
            )
        )
    return out
