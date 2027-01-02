"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetLogRecordResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_record


class GetLogRecordResponse(TypedDict, closed=True):
    log_record: NotRequired["capo_cloudwatch_logs.types.log_record.LogRecord"]
    """<p>The requested log event, as a JSON string.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLogRecordResponse:
    out: GetLogRecordResponse = {}  # type: ignore[typeddict-item]
    if data.get("logRecord") is not None:
        import capo_cloudwatch_logs.types.log_record

        out["log_record"] = (
            capo_cloudwatch_logs.types.log_record._deserialize_aws_json_1_1(
                data["logRecord"]
            )
        )
    return out
