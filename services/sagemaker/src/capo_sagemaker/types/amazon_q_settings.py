"""Generated from Smithy shape ``com.amazonaws.sagemaker#AmazonQSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_status
    import capo_sagemaker.types.q_profile_arn


class AmazonQSettings(TypedDict, closed=True):
    status: NotRequired["capo_sagemaker.types.feature_status.FeatureStatus"]
    """<p>Whether Amazon Q has been enabled within the domain.</p>"""
    q_profile_arn: NotRequired["capo_sagemaker.types.q_profile_arn.QProfileArn"]
    """<p>The ARN of the Amazon Q profile used within the domain.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AmazonQSettings) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sagemaker.types.feature_status

        out["Status"] = capo_sagemaker.types.feature_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "q_profile_arn" in value:
        out["QProfileArn"] = value["q_profile_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AmazonQSettings:
    out: AmazonQSettings = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.feature_status

        out["status"] = capo_sagemaker.types.feature_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("QProfileArn") is not None:
        out["q_profile_arn"] = data["QProfileArn"]
    return out
