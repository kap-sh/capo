"""Generated from Smithy shape ``com.amazonaws.s3control#MultiRegionAccessPointReportList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.multi_region_access_point_report

MultiRegionAccessPointReportList: TypeAlias = list[
    "capo_s3_control.types.multi_region_access_point_report.MultiRegionAccessPointReport"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> MultiRegionAccessPointReportList:
    import capo_s3_control.types.multi_region_access_point_report

    out: MultiRegionAccessPointReportList = []
    for child in el.findall("AccessPoint"):
        out.append(
            capo_s3_control.types.multi_region_access_point_report._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> MultiRegionAccessPointReportList:
    import capo_s3_control.types.multi_region_access_point_report

    out: MultiRegionAccessPointReportList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.multi_region_access_point_report._deserialize_xml(
                child
            )
        )
    return out
