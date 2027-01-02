"""Generated from Smithy shape ``com.amazonaws.ec2#AttributeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.attribute_summary

AttributeSummaryList: TypeAlias = list[
    "capo_ec2.types.attribute_summary.AttributeSummary"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AttributeSummaryList:
    import capo_ec2.types.attribute_summary

    out: AttributeSummaryList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.attribute_summary._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> AttributeSummaryList:
    import capo_ec2.types.attribute_summary

    out: AttributeSummaryList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.attribute_summary._deserialize_ec2_query(child))
    return out
