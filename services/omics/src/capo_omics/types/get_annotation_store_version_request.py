"""Generated from Smithy shape ``com.amazonaws.omics#GetAnnotationStoreVersionRequest``."""

from typing_extensions import TypedDict


class GetAnnotationStoreVersionRequest(TypedDict, closed=True):
    name: "str"
    """<p> The name given to an annotation store version to distinguish it from others. </p>"""
    version_name: "str"
    """<p> The name given to an annotation store version to distinguish it from others. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAnnotationStoreVersionRequest) -> dict:
    out: dict = {}
    return out
