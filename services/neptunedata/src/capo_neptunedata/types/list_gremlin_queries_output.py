"""Generated from Smithy shape ``com.amazonaws.neptunedata#ListGremlinQueriesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.gremlin_queries


class ListGremlinQueriesOutput(TypedDict, closed=True):
    accepted_query_count: NotRequired["int"]
    """<p>The number of queries that have been accepted but not yet completed, including queries in the queue.</p>"""
    running_query_count: NotRequired["int"]
    """<p>The number of Gremlin queries currently running.</p>"""
    queries: NotRequired["capo_neptunedata.types.gremlin_queries.GremlinQueries"]
    """<p>A list of the current queries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListGremlinQueriesOutput:
    out: ListGremlinQueriesOutput = {}  # type: ignore[typeddict-item]
    if data.get("acceptedQueryCount") is not None:
        out["accepted_query_count"] = data["acceptedQueryCount"]
    if data.get("runningQueryCount") is not None:
        out["running_query_count"] = data["runningQueryCount"]
    if data.get("queries") is not None:
        import capo_neptunedata.types.gremlin_queries

        out["queries"] = capo_neptunedata.types.gremlin_queries._deserialize_json(
            data["queries"]
        )
    return out
