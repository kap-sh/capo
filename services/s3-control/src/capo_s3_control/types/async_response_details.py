"""Generated from Smithy shape ``com.amazonaws.s3control#AsyncResponseDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.async_error_details
    import capo_s3_control.types.multi_region_access_points_async_response


class AsyncResponseDetails(TypedDict, closed=True):
    multi_region_access_point_details: NotRequired[
        "capo_s3_control.types.multi_region_access_points_async_response.MultiRegionAccessPointsAsyncResponse"
    ]
    """<p>The details for the Multi-Region Access Point.</p>"""
    error_details: NotRequired[
        "capo_s3_control.types.async_error_details.AsyncErrorDetails"
    ]
    """<p>Error details for an asynchronous request.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AsyncResponseDetails:
    out: AsyncResponseDetails = {}  # type: ignore[typeddict-item]
    child_multi_region_access_point_details = el.find("MultiRegionAccessPointDetails")
    if child_multi_region_access_point_details is not None:
        import capo_s3_control.types.multi_region_access_points_async_response

        out["multi_region_access_point_details"] = (
            capo_s3_control.types.multi_region_access_points_async_response._deserialize_xml(
                child_multi_region_access_point_details
            )
        )
    child_error_details = el.find("ErrorDetails")
    if child_error_details is not None:
        import capo_s3_control.types.async_error_details

        out["error_details"] = (
            capo_s3_control.types.async_error_details._deserialize_xml(
                child_error_details
            )
        )
    return out
