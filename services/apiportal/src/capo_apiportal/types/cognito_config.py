"""Generated from Smithy shape ``com.amazonaws.apiportal#CognitoConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.app_client_id
    import capo_apiportal.types.identity_pool_id
    import capo_apiportal.types.user_pool_arn
    import capo_apiportal.types.user_pool_domain


class CognitoConfig(TypedDict, closed=True):
    user_pool_arn: "capo_apiportal.types.user_pool_arn.UserPoolArn"
    """The ARN of the Cognito user pool."""
    app_client_id: "capo_apiportal.types.app_client_id.AppClientId"
    """The ID of the user pool app client the portal uses."""
    user_pool_domain: "capo_apiportal.types.user_pool_domain.UserPoolDomain"
    """The domain of the user pool's hosted sign-in pages."""
    identity_pool_id: NotRequired[
        "capo_apiportal.types.identity_pool_id.IdentityPoolId"
    ]
    """The ID of the Cognito identity pool. Required only for fine-grained access control."""


# --- restJson1 ser/de ---
def _serialize_json(value: CognitoConfig) -> dict:
    out: dict = {}
    out["userPoolArn"] = value["user_pool_arn"]
    out["appClientId"] = value["app_client_id"]
    out["userPoolDomain"] = value["user_pool_domain"]
    if "identity_pool_id" in value:
        out["identityPoolId"] = value["identity_pool_id"]
    return out


def _deserialize_json(data: dict) -> CognitoConfig:
    out: CognitoConfig = {}  # type: ignore[typeddict-item]
    if data.get("userPoolArn") is not None:
        out["user_pool_arn"] = data["userPoolArn"]
    else:
        out["user_pool_arn"] = ""
    if data.get("appClientId") is not None:
        out["app_client_id"] = data["appClientId"]
    else:
        out["app_client_id"] = ""
    if data.get("userPoolDomain") is not None:
        out["user_pool_domain"] = data["userPoolDomain"]
    else:
        out["user_pool_domain"] = ""
    if data.get("identityPoolId") is not None:
        out["identity_pool_id"] = data["identityPoolId"]
    return out
