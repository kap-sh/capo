"""Generated from Smithy shape ``com.amazonaws.wafv2#BedrockGuardrailsRequestAndResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.iam_role_arn


class BedrockGuardrailsRequestAndResponse(TypedDict, closed=True):
    role_arn: "capo_wafv2.types.iam_role_arn.IAMRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that WAF uses to call Amazon Bedrock Guardrails for the rule group. The role must be in the same Amazon Web Services account as the web ACL. </p> <p>To specify the role, you must have permission to call <code>iam:PassRole</code> on it, to pass it to the WAF service principal <code>wafv2.amazonaws.com</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BedrockGuardrailsRequestAndResponse) -> dict:
    out: dict = {}
    out["RoleArn"] = value["role_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> BedrockGuardrailsRequestAndResponse:
    out: BedrockGuardrailsRequestAndResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    return out
