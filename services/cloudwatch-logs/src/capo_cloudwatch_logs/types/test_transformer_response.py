"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#TestTransformerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.transformed_logs


class TestTransformerResponse(TypedDict, closed=True):
    transformed_logs: NotRequired[
        "capo_cloudwatch_logs.types.transformed_logs.TransformedLogs"
    ]
    """<p>An array where each member of the array includes both the original version and the transformed version of one of the log events that you input.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TestTransformerResponse:
    out: TestTransformerResponse = {}  # type: ignore[typeddict-item]
    if data.get("transformedLogs") is not None:
        import capo_cloudwatch_logs.types.transformed_logs

        out["transformed_logs"] = (
            capo_cloudwatch_logs.types.transformed_logs._deserialize_aws_json_1_1(
                data["transformedLogs"]
            )
        )
    return out
