"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#IdentityPoolShortDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.identity_pool_id
    import capo_cognito_identity.types.identity_pool_name


class IdentityPoolShortDescription(TypedDict, closed=True):
    identity_pool_id: NotRequired[
        "capo_cognito_identity.types.identity_pool_id.IdentityPoolId"
    ]
    """<p>An identity pool ID in the format REGION:GUID.</p>"""
    identity_pool_name: NotRequired[
        "capo_cognito_identity.types.identity_pool_name.IdentityPoolName"
    ]
    """<p>A string that you provide.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IdentityPoolShortDescription:
    out: IdentityPoolShortDescription = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolId") is not None:
        out["identity_pool_id"] = data["IdentityPoolId"]
    if data.get("IdentityPoolName") is not None:
        out["identity_pool_name"] = data["IdentityPoolName"]
    return out
