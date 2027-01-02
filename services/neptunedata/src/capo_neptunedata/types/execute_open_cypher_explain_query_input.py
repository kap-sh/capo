"""Generated from Smithy shape ``com.amazonaws.neptunedata#ExecuteOpenCypherExplainQueryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.open_cypher_explain_mode


class ExecuteOpenCypherExplainQueryInput(TypedDict, closed=True):
    open_cypher_query: "str"
    """<p>The openCypher query string.</p>"""
    parameters: NotRequired["str"]
    """<p>The openCypher query parameters.</p>"""
    explain_mode: (
        "capo_neptunedata.types.open_cypher_explain_mode.OpenCypherExplainMode"
    )
    """<p>The openCypher <code>explain</code> mode. Can be one of: <code>static</code>, <code>dynamic</code>, or <code>details</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExecuteOpenCypherExplainQueryInput) -> dict:
    out: dict = {}
    out["query"] = value["open_cypher_query"]
    if "parameters" in value:
        out["parameters"] = value["parameters"]
    import capo_neptunedata.types.open_cypher_explain_mode

    out["explain"] = capo_neptunedata.types.open_cypher_explain_mode._serialize_json(
        value["explain_mode"]
    )
    return out
