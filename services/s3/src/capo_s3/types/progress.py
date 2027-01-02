"""Generated from Smithy shape ``com.amazonaws.s3#Progress``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.bytes_processed
    import capo_s3.types.bytes_returned
    import capo_s3.types.bytes_scanned


class Progress(TypedDict, closed=True):
    bytes_scanned: NotRequired["capo_s3.types.bytes_scanned.BytesScanned"]
    """<p>The current number of object bytes scanned.</p>"""
    bytes_processed: NotRequired["capo_s3.types.bytes_processed.BytesProcessed"]
    """<p>The current number of uncompressed object bytes processed.</p>"""
    bytes_returned: NotRequired["capo_s3.types.bytes_returned.BytesReturned"]
    """<p>The current number of bytes of records payload data returned.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> Progress:
    out: Progress = {}  # type: ignore[typeddict-item]
    child_bytes_scanned = el.find("BytesScanned")
    if child_bytes_scanned is not None:
        out["bytes_scanned"] = int(child_bytes_scanned.text or "")
    child_bytes_processed = el.find("BytesProcessed")
    if child_bytes_processed is not None:
        out["bytes_processed"] = int(child_bytes_processed.text or "")
    child_bytes_returned = el.find("BytesReturned")
    if child_bytes_returned is not None:
        out["bytes_returned"] = int(child_bytes_returned.text or "")
    return out
