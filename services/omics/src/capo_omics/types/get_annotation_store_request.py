"""Generated from Smithy shape ``com.amazonaws.omics#GetAnnotationStoreRequest``."""

from typing_extensions import TypedDict


class GetAnnotationStoreRequest(TypedDict, closed=True):
    name: "str"
    """<p>The store's name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAnnotationStoreRequest) -> dict:
    out: dict = {}
    return out
