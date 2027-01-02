"""Generated from Smithy shape ``com.amazonaws.sagemaker#CognitoMemberDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.client_id
    import capo_sagemaker.types.cognito_user_group
    import capo_sagemaker.types.cognito_user_pool


class CognitoMemberDefinition(TypedDict, closed=True):
    user_pool: NotRequired["capo_sagemaker.types.cognito_user_pool.CognitoUserPool"]
    """<p>An identifier for a user pool. The user pool must be in the same region as the service that you are calling.</p>"""
    user_group: NotRequired["capo_sagemaker.types.cognito_user_group.CognitoUserGroup"]
    """<p>An identifier for a user group.</p>"""
    client_id: NotRequired["capo_sagemaker.types.client_id.ClientId"]
    """<p>An identifier for an application client. You must create the app client ID using Amazon Cognito.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CognitoMemberDefinition) -> dict:
    out: dict = {}
    if "user_pool" in value:
        out["UserPool"] = value["user_pool"]
    if "user_group" in value:
        out["UserGroup"] = value["user_group"]
    if "client_id" in value:
        out["ClientId"] = value["client_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> CognitoMemberDefinition:
    out: CognitoMemberDefinition = {}  # type: ignore[typeddict-item]
    if data.get("UserPool") is not None:
        out["user_pool"] = data["UserPool"]
    if data.get("UserGroup") is not None:
        out["user_group"] = data["UserGroup"]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    return out
