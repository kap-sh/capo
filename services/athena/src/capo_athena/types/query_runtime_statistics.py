"""Generated from Smithy shape ``com.amazonaws.athena#QueryRuntimeStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_runtime_statistics_rows
    import capo_athena.types.query_runtime_statistics_timeline
    import capo_athena.types.query_stage


class QueryRuntimeStatistics(TypedDict, closed=True):
    timeline: NotRequired[
        "capo_athena.types.query_runtime_statistics_timeline.QueryRuntimeStatisticsTimeline"
    ]
    rows: NotRequired[
        "capo_athena.types.query_runtime_statistics_rows.QueryRuntimeStatisticsRows"
    ]
    output_stage: NotRequired["capo_athena.types.query_stage.QueryStage"]
    """<p>Stage statistics such as input and output rows and bytes, execution time, and stage state. This information also includes substages and the query stage plan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueryRuntimeStatistics:
    out: QueryRuntimeStatistics = {}  # type: ignore[typeddict-item]
    if data.get("Timeline") is not None:
        import capo_athena.types.query_runtime_statistics_timeline

        out["timeline"] = (
            capo_athena.types.query_runtime_statistics_timeline._deserialize_json(
                data["Timeline"]
            )
        )
    if data.get("Rows") is not None:
        import capo_athena.types.query_runtime_statistics_rows

        out["rows"] = capo_athena.types.query_runtime_statistics_rows._deserialize_json(
            data["Rows"]
        )
    if data.get("OutputStage") is not None:
        import capo_athena.types.query_stage

        out["output_stage"] = capo_athena.types.query_stage._deserialize_json(
            data["OutputStage"]
        )
    return out
