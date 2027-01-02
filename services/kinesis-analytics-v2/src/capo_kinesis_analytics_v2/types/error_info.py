"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.error_string


class ErrorInfo(TypedDict, closed=True):
    error_string: NotRequired[
        "capo_kinesis_analytics_v2.types.error_string.ErrorString"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("ErrorString") is not None:
        out["error_string"] = data["ErrorString"]
    return out
