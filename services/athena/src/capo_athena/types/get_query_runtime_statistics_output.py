"""Generated from Smithy shape ``com.amazonaws.athena#GetQueryRuntimeStatisticsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_runtime_statistics


class GetQueryRuntimeStatisticsOutput(TypedDict, closed=True):
    query_runtime_statistics: NotRequired[
        "capo_athena.types.query_runtime_statistics.QueryRuntimeStatistics"
    ]
    """<p>Runtime statistics about the query execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetQueryRuntimeStatisticsOutput:
    out: GetQueryRuntimeStatisticsOutput = {}  # type: ignore[typeddict-item]
    if data.get("QueryRuntimeStatistics") is not None:
        import capo_athena.types.query_runtime_statistics

        out["query_runtime_statistics"] = (
            capo_athena.types.query_runtime_statistics._deserialize_json(
                data["QueryRuntimeStatistics"]
            )
        )
    return out
