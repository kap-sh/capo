"""Generated from Smithy shape ``com.amazonaws.ec2#ImageUsageReportList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_usage_report

ImageUsageReportList: TypeAlias = list[
    "capo_ec2.types.image_usage_report.ImageUsageReport"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImageUsageReportList:
    import capo_ec2.types.image_usage_report

    out: ImageUsageReportList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.image_usage_report._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ImageUsageReportList:
    import capo_ec2.types.image_usage_report

    out: ImageUsageReportList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.image_usage_report._deserialize_ec2_query(child))
    return out
