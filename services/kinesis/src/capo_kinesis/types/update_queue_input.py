"""Generated from Smithy shape ``com.amazonaws.kinesis#UpdateQueueInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.queue_arn
    import capo_kinesis.types.queue_attributes


class UpdateQueueInput(TypedDict, closed=True):
    queue_arn: "capo_kinesis.types.queue_arn.QueueARN"
    """<p>The ARN of the queue to update.</p>"""
    queue_attributes: "capo_kinesis.types.queue_attributes.QueueAttributes"
    """<p>The configuration attributes to apply to the queue. Attributes you do not specify are left unchanged.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateQueueInput) -> dict:
    out: dict = {}
    out["QueueARN"] = value["queue_arn"]
    import capo_kinesis.types.queue_attributes

    out["QueueAttributes"] = (
        capo_kinesis.types.queue_attributes._serialize_aws_json_1_1(
            value["queue_attributes"]
        )
    )
    return out
