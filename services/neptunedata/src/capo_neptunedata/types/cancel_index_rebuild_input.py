"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelIndexRebuildInput``."""

from typing_extensions import TypedDict


class CancelIndexRebuildInput(TypedDict, closed=True):
    rebuild_id: "str"
    """<p>The unique identifier of the index rebuild job to cancel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelIndexRebuildInput) -> dict:
    out: dict = {}
    return out
