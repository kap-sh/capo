"""Generated from Smithy shape ``com.amazonaws.s3control#GetMultiRegionAccessPointResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.multi_region_access_point_report


class GetMultiRegionAccessPointResult(TypedDict, closed=True):
    access_point: NotRequired[
        "capo_s3_control.types.multi_region_access_point_report.MultiRegionAccessPointReport"
    ]
    """<p>A container element containing the details of the requested Multi-Region Access Point.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetMultiRegionAccessPointResult:
    out: GetMultiRegionAccessPointResult = {}  # type: ignore[typeddict-item]
    child_access_point = el.find("AccessPoint")
    if child_access_point is not None:
        import capo_s3_control.types.multi_region_access_point_report

        out["access_point"] = (
            capo_s3_control.types.multi_region_access_point_report._deserialize_xml(
                child_access_point
            )
        )
    return out
