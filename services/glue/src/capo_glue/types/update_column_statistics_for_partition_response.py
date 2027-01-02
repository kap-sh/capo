"""Generated from Smithy shape ``com.amazonaws.glue#UpdateColumnStatisticsForPartitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.column_statistics_errors


class UpdateColumnStatisticsForPartitionResponse(TypedDict, closed=True):
    errors: NotRequired[
        "capo_glue.types.column_statistics_errors.ColumnStatisticsErrors"
    ]
    """<p>Error occurred during updating column statistics data.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateColumnStatisticsForPartitionResponse:
    out: UpdateColumnStatisticsForPartitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_glue.types.column_statistics_errors

        out["errors"] = (
            capo_glue.types.column_statistics_errors._deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    return out
