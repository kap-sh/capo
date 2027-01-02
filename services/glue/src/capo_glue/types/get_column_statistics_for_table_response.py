"""Generated from Smithy shape ``com.amazonaws.glue#GetColumnStatisticsForTableResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.column_errors
    import capo_glue.types.column_statistics_list


class GetColumnStatisticsForTableResponse(TypedDict, closed=True):
    column_statistics_list: NotRequired[
        "capo_glue.types.column_statistics_list.ColumnStatisticsList"
    ]
    """<p>List of ColumnStatistics.</p>"""
    errors: NotRequired["capo_glue.types.column_errors.ColumnErrors"]
    """<p>List of ColumnStatistics that failed to be retrieved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetColumnStatisticsForTableResponse:
    out: GetColumnStatisticsForTableResponse = {}  # type: ignore[typeddict-item]
    if data.get("ColumnStatisticsList") is not None:
        import capo_glue.types.column_statistics_list

        out["column_statistics_list"] = (
            capo_glue.types.column_statistics_list._deserialize_aws_json_1_1(
                data["ColumnStatisticsList"]
            )
        )
    if data.get("Errors") is not None:
        import capo_glue.types.column_errors

        out["errors"] = capo_glue.types.column_errors._deserialize_aws_json_1_1(
            data["Errors"]
        )
    return out
