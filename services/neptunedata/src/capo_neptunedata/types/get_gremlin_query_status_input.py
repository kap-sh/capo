"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetGremlinQueryStatusInput``."""

from typing_extensions import TypedDict


class GetGremlinQueryStatusInput(TypedDict, closed=True):
    query_id: "str"
    """<p>The unique identifier that identifies the Gremlin query.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetGremlinQueryStatusInput) -> dict:
    out: dict = {}
    return out
