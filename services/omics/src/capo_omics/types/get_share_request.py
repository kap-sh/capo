"""Generated from Smithy shape ``com.amazonaws.omics#GetShareRequest``."""

from typing_extensions import TypedDict


class GetShareRequest(TypedDict, closed=True):
    share_id: "str"
    """<p>The ID of the share.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetShareRequest) -> dict:
    out: dict = {}
    return out
