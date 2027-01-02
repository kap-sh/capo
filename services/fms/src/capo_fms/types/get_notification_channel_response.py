"""Generated from Smithy shape ``com.amazonaws.fms#GetNotificationChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.resource_arn


class GetNotificationChannelResponse(TypedDict, closed=True):
    sns_topic_arn: NotRequired["capo_fms.types.resource_arn.ResourceArn"]
    """<p>The SNS topic that records Firewall Manager activity. </p>"""
    sns_role_name: NotRequired["capo_fms.types.resource_arn.ResourceArn"]
    """<p>The IAM role that is used by Firewall Manager to record activity to SNS.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetNotificationChannelResponse:
    out: GetNotificationChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnsTopicArn") is not None:
        out["sns_topic_arn"] = data["SnsTopicArn"]
    if data.get("SnsRoleName") is not None:
        out["sns_role_name"] = data["SnsRoleName"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetNotificationChannelResponse:
    out: GetNotificationChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnsTopicArn") is not None:
        out["sns_topic_arn"] = data["SnsTopicArn"]
    if data.get("SnsRoleName") is not None:
        out["sns_role_name"] = data["SnsRoleName"]
    return out
