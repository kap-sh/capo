"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#IamIdentityCenterConfigOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.iam_identity_center_application_arn
    import capo_opensearchserverless.types.iam_identity_center_group_attribute
    import capo_opensearchserverless.types.iam_identity_center_instance_arn
    import capo_opensearchserverless.types.iam_identity_center_user_attribute


class IamIdentityCenterConfigOptions(TypedDict, closed=True):
    instance_arn: NotRequired[
        "capo_opensearchserverless.types.iam_identity_center_instance_arn.IamIdentityCenterInstanceArn"
    ]
    """<p>The ARN of the IAM Identity Center instance used to integrate with OpenSearch Serverless.</p>"""
    application_arn: NotRequired[
        "capo_opensearchserverless.types.iam_identity_center_application_arn.IamIdentityCenterApplicationArn"
    ]
    """<p>The ARN of the IAM Identity Center application used to integrate with OpenSearch Serverless.</p>"""
    application_name: NotRequired["str"]
    """<p>The name of the IAM Identity Center application used to integrate with OpenSearch Serverless.</p>"""
    application_description: NotRequired["str"]
    """<p>The description of the IAM Identity Center application used to integrate with OpenSearch Serverless.</p>"""
    user_attribute: NotRequired[
        "capo_opensearchserverless.types.iam_identity_center_user_attribute.IamIdentityCenterUserAttribute"
    ]
    """<p>The user attribute for this IAM Identity Center integration. Defaults to <code>UserId</code> </p>"""
    group_attribute: NotRequired[
        "capo_opensearchserverless.types.iam_identity_center_group_attribute.IamIdentityCenterGroupAttribute"
    ]
    """<p>The group attribute for this IAM Identity Center integration. Defaults to <code>GroupId</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> IamIdentityCenterConfigOptions:
    out: IamIdentityCenterConfigOptions = {}  # type: ignore[typeddict-item]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    if data.get("applicationArn") is not None:
        out["application_arn"] = data["applicationArn"]
    if data.get("applicationName") is not None:
        out["application_name"] = data["applicationName"]
    if data.get("applicationDescription") is not None:
        out["application_description"] = data["applicationDescription"]
    if data.get("userAttribute") is not None:
        out["user_attribute"] = data["userAttribute"]
    if data.get("groupAttribute") is not None:
        out["group_attribute"] = data["groupAttribute"]
    return out
