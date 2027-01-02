"""Generated from Smithy shape ``com.amazonaws.neptunedata#ExecuteGremlinExplainQueryInput``."""

from typing_extensions import TypedDict


class ExecuteGremlinExplainQueryInput(TypedDict, closed=True):
    gremlin_query: "str"
    """<p>The Gremlin explain query string.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExecuteGremlinExplainQueryInput) -> dict:
    out: dict = {}
    out["gremlin"] = value["gremlin_query"]
    return out
