"""Generated from Smithy shape ``com.amazonaws.ec2#UnsuccessfulInstanceCreditSpecificationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.unsuccessful_instance_credit_specification_item

UnsuccessfulInstanceCreditSpecificationSet: TypeAlias = list[
    "capo_ec2.types.unsuccessful_instance_credit_specification_item.UnsuccessfulInstanceCreditSpecificationItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> UnsuccessfulInstanceCreditSpecificationSet:
    import capo_ec2.types.unsuccessful_instance_credit_specification_item

    out: UnsuccessfulInstanceCreditSpecificationSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.unsuccessful_instance_credit_specification_item._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> UnsuccessfulInstanceCreditSpecificationSet:
    import capo_ec2.types.unsuccessful_instance_credit_specification_item

    out: UnsuccessfulInstanceCreditSpecificationSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.unsuccessful_instance_credit_specification_item._deserialize_ec2_query(
                child
            )
        )
    return out
