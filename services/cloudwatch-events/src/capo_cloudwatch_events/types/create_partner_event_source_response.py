"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#CreatePartnerEventSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.string


class CreatePartnerEventSourceResponse(TypedDict, closed=True):
    event_source_arn: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The ARN of the partner event source.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePartnerEventSourceResponse:
    out: CreatePartnerEventSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventSourceArn") is not None:
        out["event_source_arn"] = data["EventSourceArn"]
    return out
