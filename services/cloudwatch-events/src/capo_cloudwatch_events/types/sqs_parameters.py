"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#SqsParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.message_group_id


class SqsParameters(TypedDict, closed=True):
    message_group_id: NotRequired[
        "capo_cloudwatch_events.types.message_group_id.MessageGroupId"
    ]
    """<p>The FIFO message group ID to use as the target.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SqsParameters) -> dict:
    out: dict = {}
    if "message_group_id" in value:
        out["MessageGroupId"] = value["message_group_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SqsParameters:
    out: SqsParameters = {}  # type: ignore[typeddict-item]
    if data.get("MessageGroupId") is not None:
        out["message_group_id"] = data["MessageGroupId"]
    return out
