"""Generated from Smithy shape ``com.amazonaws.sqs#GetQueueUrlResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sqs.types.string


class GetQueueUrlResult(TypedDict, closed=True):
    queue_url: NotRequired["capo_sqs.types.string.String"]
    """<p>The URL of the queue.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetQueueUrlResult:
    out: GetQueueUrlResult = {}  # type: ignore[typeddict-item]
    if data.get("QueueUrl") is not None:
        out["queue_url"] = data["QueueUrl"]
    return out
