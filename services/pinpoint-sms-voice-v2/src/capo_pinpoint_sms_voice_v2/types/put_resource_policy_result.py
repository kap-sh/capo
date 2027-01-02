"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#PutResourcePolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_pinpoint_sms_voice_v2.types.amazon_resource_name
    import capo_pinpoint_sms_voice_v2.types.resource_policy


class PutResourcePolicyResult(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the End User Messaging SMS resource attached to the resource-based policy.</p>"""
    policy: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.resource_policy.ResourcePolicy"
    ]
    """<p>The JSON formatted Resource Policy.</p>"""
    created_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the resource-based policy was created, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> PutResourcePolicyResult:
    out: PutResourcePolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    if data.get("CreatedTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["created_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["CreatedTimestamp"]
            )
        )
    return out
