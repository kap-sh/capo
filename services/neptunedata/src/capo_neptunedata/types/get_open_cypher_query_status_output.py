"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetOpenCypherQueryStatusOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.query_eval_stats


class GetOpenCypherQueryStatusOutput(TypedDict, closed=True):
    query_id: NotRequired["str"]
    """<p>The unique ID of the query for which status is being returned.</p>"""
    query_string: NotRequired["str"]
    """<p>The openCypher query string.</p>"""
    query_eval_stats: NotRequired[
        "capo_neptunedata.types.query_eval_stats.QueryEvalStats"
    ]
    """<p>The openCypher query evaluation status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOpenCypherQueryStatusOutput:
    out: GetOpenCypherQueryStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("queryId") is not None:
        out["query_id"] = data["queryId"]
    if data.get("queryString") is not None:
        out["query_string"] = data["queryString"]
    if data.get("queryEvalStats") is not None:
        import capo_neptunedata.types.query_eval_stats

        out["query_eval_stats"] = (
            capo_neptunedata.types.query_eval_stats._deserialize_json(
                data["queryEvalStats"]
            )
        )
    return out
