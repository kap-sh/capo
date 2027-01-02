"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#CreateScheduledQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.scheduled_query_state


class CreateScheduledQueryResponse(TypedDict, closed=True):
    scheduled_query_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the created scheduled query.</p>"""
    state: NotRequired[
        "capo_cloudwatch_logs.types.scheduled_query_state.ScheduledQueryState"
    ]
    """<p>The current state of the scheduled query.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateScheduledQueryResponse:
    out: CreateScheduledQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("scheduledQueryArn") is not None:
        out["scheduled_query_arn"] = data["scheduledQueryArn"]
    if data.get("state") is not None:
        import capo_cloudwatch_logs.types.scheduled_query_state

        out["state"] = (
            capo_cloudwatch_logs.types.scheduled_query_state._deserialize_aws_json_1_1(
                data["state"]
            )
        )
    return out
