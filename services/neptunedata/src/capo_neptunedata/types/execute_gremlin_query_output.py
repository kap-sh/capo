"""Generated from Smithy shape ``com.amazonaws.neptunedata#ExecuteGremlinQueryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.gremlin_query_status_attributes


class ExecuteGremlinQueryOutput(TypedDict, closed=True):
    request_id: NotRequired["str"]
    """<p>The unique identifier of the Gremlin query.</p>"""
    status: NotRequired[
        "capo_neptunedata.types.gremlin_query_status_attributes.GremlinQueryStatusAttributes"
    ]
    """<p>The status of the Gremlin query.</p>"""
    result: NotRequired["object"]
    """<p>The Gremlin query output from the server.</p>"""
    meta: NotRequired["object"]
    """<p>Metadata about the Gremlin query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecuteGremlinQueryOutput:
    out: ExecuteGremlinQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("status") is not None:
        import capo_neptunedata.types.gremlin_query_status_attributes

        out["status"] = (
            capo_neptunedata.types.gremlin_query_status_attributes._deserialize_json(
                data["status"]
            )
        )
    if data.get("result") is not None:
        out["result"] = data["result"]
    if data.get("meta") is not None:
        out["meta"] = data["meta"]
    return out
