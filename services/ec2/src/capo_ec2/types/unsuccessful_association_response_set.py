"""Generated from Smithy shape ``com.amazonaws.ec2#UnsuccessfulAssociationResponseSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.unsuccessful_association_response_object

UnsuccessfulAssociationResponseSet: TypeAlias = list[
    "capo_ec2.types.unsuccessful_association_response_object.UnsuccessfulAssociationResponseObject"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> UnsuccessfulAssociationResponseSet:
    import capo_ec2.types.unsuccessful_association_response_object

    out: UnsuccessfulAssociationResponseSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.unsuccessful_association_response_object._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> UnsuccessfulAssociationResponseSet:
    import capo_ec2.types.unsuccessful_association_response_object

    out: UnsuccessfulAssociationResponseSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.unsuccessful_association_response_object._deserialize_ec2_query(
                child
            )
        )
    return out
