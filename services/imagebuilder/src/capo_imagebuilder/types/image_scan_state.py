"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageScanState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_scan_status
    import capo_imagebuilder.types.non_empty_string


class ImageScanState(TypedDict, closed=True):
    status: NotRequired["capo_imagebuilder.types.image_scan_status.ImageScanStatus"]
    """<p>The current state of vulnerability scans for the image. The scan starts as <code>PENDING</code> and moves through <code>SCANNING</code> and <code>COLLECTING</code> to <code>COMPLETED</code>. Image Builder sets the status to <code>ABANDONED</code> if the image reaches a terminal state before the scan finding collection completes. A scan can also end as <code>FAILED</code> or <code>TIMED_OUT</code>.</p>"""
    reason: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The reason for the scan status for the image.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImageScanState:
    out: ImageScanState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_imagebuilder.types.image_scan_status

        out["status"] = capo_imagebuilder.types.image_scan_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
