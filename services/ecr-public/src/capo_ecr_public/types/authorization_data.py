"""Generated from Smithy shape ``com.amazonaws.ecrpublic#AuthorizationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.base64
    import capo_ecr_public.types.expiration_timestamp


class AuthorizationData(TypedDict, closed=True):
    authorization_token: NotRequired["capo_ecr_public.types.base64.Base64"]
    """<p>A base64-encoded string that contains authorization data for a public Amazon ECR registry. When the string is decoded, it's presented in the format <code>user:password</code> for public registry authentication using <code>docker login</code>.</p>"""
    expires_at: NotRequired[
        "capo_ecr_public.types.expiration_timestamp.ExpirationTimestamp"
    ]
    """<p>The Unix time in seconds and milliseconds when the authorization token expires. Authorization tokens are valid for 12 hours.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AuthorizationData:
    out: AuthorizationData = {}  # type: ignore[typeddict-item]
    if data.get("authorizationToken") is not None:
        out["authorization_token"] = data["authorizationToken"]
    if data.get("expiresAt") is not None:
        import capo_ecr_public.types.expiration_timestamp

        out["expires_at"] = (
            capo_ecr_public.types.expiration_timestamp._deserialize_aws_json_1_1(
                data["expiresAt"]
            )
        )
    return out
