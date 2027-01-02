"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetIndexRebuildStatusInput``."""

from typing_extensions import TypedDict


class GetIndexRebuildStatusInput(TypedDict, closed=True):
    rebuild_id: "str"
    """<p>The unique identifier of the index rebuild job returned by the StartIndexRebuild operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetIndexRebuildStatusInput) -> dict:
    out: dict = {}
    return out
