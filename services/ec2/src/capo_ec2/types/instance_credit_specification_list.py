"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceCreditSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_credit_specification

InstanceCreditSpecificationList: TypeAlias = list[
    "capo_ec2.types.instance_credit_specification.InstanceCreditSpecification"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceCreditSpecificationList:
    import capo_ec2.types.instance_credit_specification

    out: InstanceCreditSpecificationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.instance_credit_specification._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> InstanceCreditSpecificationList:
    import capo_ec2.types.instance_credit_specification

    out: InstanceCreditSpecificationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.instance_credit_specification._deserialize_ec2_query(child)
        )
    return out
