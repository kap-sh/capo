"""Generated from Smithy shape ``com.amazonaws.s3control#GetMultiRegionAccessPointRoutesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.multi_region_access_point_id
    import capo_s3_control.types.route_list


class GetMultiRegionAccessPointRoutesResult(TypedDict, closed=True):
    mrap: NotRequired[
        "capo_s3_control.types.multi_region_access_point_id.MultiRegionAccessPointId"
    ]
    """<p>The Multi-Region Access Point ARN.</p>"""
    routes: NotRequired["capo_s3_control.types.route_list.RouteList"]
    """<p>The different routes that make up the route configuration. Active routes return a value of <code>100</code>, and passive routes return a value of <code>0</code>.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetMultiRegionAccessPointRoutesResult:
    out: GetMultiRegionAccessPointRoutesResult = {}  # type: ignore[typeddict-item]
    child_mrap = el.find("Mrap")
    if child_mrap is not None:
        out["mrap"] = str(child_mrap.text or "")
    child_routes = el.find("Routes")
    if child_routes is not None:
        import capo_s3_control.types.route_list

        out["routes"] = capo_s3_control.types.route_list._deserialize_xml(child_routes)
    return out
