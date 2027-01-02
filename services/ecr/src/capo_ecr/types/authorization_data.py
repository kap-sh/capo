"""Generated from Smithy shape ``com.amazonaws.ecr#AuthorizationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.base64
    import capo_ecr.types.expiration_timestamp
    import capo_ecr.types.proxy_endpoint


class AuthorizationData(TypedDict, closed=True):
    authorization_token: NotRequired["capo_ecr.types.base64.Base64"]
    """<p>A base64-encoded string that contains authorization data for the specified Amazon ECR registry. When the string is decoded, it is presented in the format <code>user:password</code> for private registry authentication using <code>docker login</code>.</p>"""
    expires_at: NotRequired["capo_ecr.types.expiration_timestamp.ExpirationTimestamp"]
    """<p>The Unix time in seconds and milliseconds when the authorization token expires. Authorization tokens are valid for 12 hours.</p>"""
    proxy_endpoint: NotRequired["capo_ecr.types.proxy_endpoint.ProxyEndpoint"]
    """<p>The registry URL to use for this authorization token in a <code>docker login</code> command. The Amazon ECR registry URL format is <code>https://aws_account_id.dkr.ecr.region.amazonaws.com</code>. For example, <code>https://012345678910.dkr.ecr.us-east-1.amazonaws.com</code>.. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AuthorizationData:
    out: AuthorizationData = {}  # type: ignore[typeddict-item]
    if data.get("authorizationToken") is not None:
        out["authorization_token"] = data["authorizationToken"]
    if data.get("expiresAt") is not None:
        import capo_ecr.types.expiration_timestamp

        out["expires_at"] = (
            capo_ecr.types.expiration_timestamp._deserialize_aws_json_1_1(
                data["expiresAt"]
            )
        )
    if data.get("proxyEndpoint") is not None:
        out["proxy_endpoint"] = data["proxyEndpoint"]
    return out
