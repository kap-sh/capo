"""Generated from Smithy shape ``com.amazonaws.glue#GetColumnStatisticsTaskSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.column_statistics_task_settings


class GetColumnStatisticsTaskSettingsResponse(TypedDict, closed=True):
    column_statistics_task_settings: NotRequired[
        "capo_glue.types.column_statistics_task_settings.ColumnStatisticsTaskSettings"
    ]
    """<p>A <code>ColumnStatisticsTaskSettings</code> object representing the settings for the column statistics task.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetColumnStatisticsTaskSettingsResponse:
    out: GetColumnStatisticsTaskSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ColumnStatisticsTaskSettings") is not None:
        import capo_glue.types.column_statistics_task_settings

        out["column_statistics_task_settings"] = (
            capo_glue.types.column_statistics_task_settings._deserialize_aws_json_1_1(
                data["ColumnStatisticsTaskSettings"]
            )
        )
    return out
