"""Generated from Smithy shape ``com.amazonaws.omics#GetVariantStoreRequest``."""

from typing_extensions import TypedDict


class GetVariantStoreRequest(TypedDict, closed=True):
    name: "str"
    """<p>The store's name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetVariantStoreRequest) -> dict:
    out: dict = {}
    return out
