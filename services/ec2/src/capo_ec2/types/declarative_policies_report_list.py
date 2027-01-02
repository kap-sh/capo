"""Generated from Smithy shape ``com.amazonaws.ec2#DeclarativePoliciesReportList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.declarative_policies_report

DeclarativePoliciesReportList: TypeAlias = list[
    "capo_ec2.types.declarative_policies_report.DeclarativePoliciesReport"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeclarativePoliciesReportList:
    import capo_ec2.types.declarative_policies_report

    out: DeclarativePoliciesReportList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.declarative_policies_report._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> DeclarativePoliciesReportList:
    import capo_ec2.types.declarative_policies_report

    out: DeclarativePoliciesReportList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.declarative_policies_report._deserialize_ec2_query(child)
        )
    return out
