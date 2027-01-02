"""Generated from Smithy shape ``com.amazonaws.ec2#UnsuccessfulSuppressionResponseSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.unsuccessful_suppression_response_object

UnsuccessfulSuppressionResponseSet: TypeAlias = list[
    "capo_ec2.types.unsuccessful_suppression_response_object.UnsuccessfulSuppressionResponseObject"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> UnsuccessfulSuppressionResponseSet:
    import capo_ec2.types.unsuccessful_suppression_response_object

    out: UnsuccessfulSuppressionResponseSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.unsuccessful_suppression_response_object._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> UnsuccessfulSuppressionResponseSet:
    import capo_ec2.types.unsuccessful_suppression_response_object

    out: UnsuccessfulSuppressionResponseSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.unsuccessful_suppression_response_object._deserialize_ec2_query(
                child
            )
        )
    return out
