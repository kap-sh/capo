"""Generated from Smithy shape ``com.amazonaws.ec2#PricingDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.pricing_detail

PricingDetailsList: TypeAlias = list["capo_ec2.types.pricing_detail.PricingDetail"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PricingDetailsList:
    import capo_ec2.types.pricing_detail

    out: PricingDetailsList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.pricing_detail._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PricingDetailsList:
    import capo_ec2.types.pricing_detail

    out: PricingDetailsList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.pricing_detail._deserialize_ec2_query(child))
    return out
