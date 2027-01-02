"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#QueryCompileError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.message
    import capo_cloudwatch_logs.types.query_compile_error_location


class QueryCompileError(TypedDict, closed=True):
    location: NotRequired[
        "capo_cloudwatch_logs.types.query_compile_error_location.QueryCompileErrorLocation"
    ]
    """<p>Reserved.</p>"""
    message: NotRequired["capo_cloudwatch_logs.types.message.Message"]
    """<p>Reserved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QueryCompileError:
    out: QueryCompileError = {}  # type: ignore[typeddict-item]
    if data.get("location") is not None:
        import capo_cloudwatch_logs.types.query_compile_error_location

        out["location"] = (
            capo_cloudwatch_logs.types.query_compile_error_location._deserialize_aws_json_1_1(
                data["location"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
