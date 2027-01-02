"""Generated from Smithy shape ``com.amazonaws.s3control#MultiRegionAccessPointsAsyncResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.multi_region_access_point_regional_response_list


class MultiRegionAccessPointsAsyncResponse(TypedDict, closed=True):
    regions: NotRequired[
        "capo_s3_control.types.multi_region_access_point_regional_response_list.MultiRegionAccessPointRegionalResponseList"
    ]
    """<p>A collection of status information for the different Regions that a Multi-Region Access Point supports.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> MultiRegionAccessPointsAsyncResponse:
    out: MultiRegionAccessPointsAsyncResponse = {}  # type: ignore[typeddict-item]
    child_regions = el.find("Regions")
    if child_regions is not None:
        import capo_s3_control.types.multi_region_access_point_regional_response_list

        out["regions"] = (
            capo_s3_control.types.multi_region_access_point_regional_response_list._deserialize_xml(
                child_regions
            )
        )
    return out
