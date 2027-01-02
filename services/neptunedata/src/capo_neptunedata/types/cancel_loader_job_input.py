"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelLoaderJobInput``."""

from typing_extensions import TypedDict


class CancelLoaderJobInput(TypedDict, closed=True):
    load_id: "str"
    """<p>The ID of the load job to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelLoaderJobInput) -> dict:
    out: dict = {}
    return out
