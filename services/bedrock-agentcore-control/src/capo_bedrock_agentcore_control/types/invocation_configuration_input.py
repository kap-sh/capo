"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#InvocationConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.arn


class InvocationConfigurationInput(TypedDict, closed=True):
    topic_arn: "capo_bedrock_agentcore_control.types.arn.Arn"
    """<p>The ARN of the SNS topic for job notifications.</p>"""
    payload_delivery_bucket_name: "str"
    """<p>The S3 bucket name for event payload delivery.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InvocationConfigurationInput) -> dict:
    out: dict = {}
    out["topicArn"] = value["topic_arn"]
    out["payloadDeliveryBucketName"] = value["payload_delivery_bucket_name"]
    return out
