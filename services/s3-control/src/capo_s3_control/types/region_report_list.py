"""Generated from Smithy shape ``com.amazonaws.s3control#RegionReportList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.region_report

RegionReportList: TypeAlias = list["capo_s3_control.types.region_report.RegionReport"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> RegionReportList:
    import capo_s3_control.types.region_report

    out: RegionReportList = []
    for child in el.findall("Region"):
        out.append(capo_s3_control.types.region_report._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> RegionReportList:
    import capo_s3_control.types.region_report

    out: RegionReportList = []
    for child in parent.findall(tag):
        out.append(capo_s3_control.types.region_report._deserialize_xml(child))
    return out
