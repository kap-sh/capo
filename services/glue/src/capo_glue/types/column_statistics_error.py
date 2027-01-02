"""Generated from Smithy shape ``com.amazonaws.glue#ColumnStatisticsError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.column_statistics
    import capo_glue.types.error_detail


class ColumnStatisticsError(TypedDict, closed=True):
    column_statistics: NotRequired["capo_glue.types.column_statistics.ColumnStatistics"]
    """<p>The <code>ColumnStatistics</code> of the column.</p>"""
    error: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>An error message with the reason for the failure of an operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ColumnStatisticsError:
    out: ColumnStatisticsError = {}  # type: ignore[typeddict-item]
    if data.get("ColumnStatistics") is not None:
        import capo_glue.types.column_statistics

        out["column_statistics"] = (
            capo_glue.types.column_statistics._deserialize_aws_json_1_1(
                data["ColumnStatistics"]
            )
        )
    if data.get("Error") is not None:
        import capo_glue.types.error_detail

        out["error"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["Error"]
        )
    return out
