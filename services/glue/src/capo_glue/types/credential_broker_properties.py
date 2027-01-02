"""Generated from Smithy shape ``com.amazonaws.glue#CredentialBrokerProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.credential_provider_arn
    import capo_glue.types.o_auth2_grant_type
    import capo_glue.types.scopes


class CredentialBrokerProperties(TypedDict, closed=True):
    credential_provider_arn: NotRequired[
        "capo_glue.types.credential_provider_arn.CredentialProviderArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the credential broker OAuth credential provider used to obtain credentials for this connection.</p>"""
    o_auth2_grant_type: NotRequired[
        "capo_glue.types.o_auth2_grant_type.OAuth2GrantType"
    ]
    """<p>The OAuth2 grant type the credential broker uses to obtain tokens. Must be one of <code>CLIENT_CREDENTIALS</code>, <code>TOKEN_EXCHANGE</code>, <code>JWT_BEARER</code>, or <code>AUTHORIZATION_CODE</code>.</p>"""
    scopes: NotRequired["capo_glue.types.scopes.Scopes"]
    """<p>The list of OAuth scopes requested from the credential broker. If omitted, the credential provider's default scopes are used.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CredentialBrokerProperties) -> dict:
    out: dict = {}
    if "credential_provider_arn" in value:
        out["CredentialProviderArn"] = value["credential_provider_arn"]
    if "o_auth2_grant_type" in value:
        import capo_glue.types.o_auth2_grant_type

        out["OAuth2GrantType"] = (
            capo_glue.types.o_auth2_grant_type._serialize_aws_json_1_1(
                value["o_auth2_grant_type"]
            )
        )
    if "scopes" in value:
        import capo_glue.types.scopes

        out["Scopes"] = capo_glue.types.scopes._serialize_aws_json_1_1(value["scopes"])
    return out


def _deserialize_aws_json_1_1(data: dict) -> CredentialBrokerProperties:
    out: CredentialBrokerProperties = {}  # type: ignore[typeddict-item]
    if data.get("CredentialProviderArn") is not None:
        out["credential_provider_arn"] = data["CredentialProviderArn"]
    if data.get("OAuth2GrantType") is not None:
        import capo_glue.types.o_auth2_grant_type

        out["o_auth2_grant_type"] = (
            capo_glue.types.o_auth2_grant_type._deserialize_aws_json_1_1(
                data["OAuth2GrantType"]
            )
        )
    if data.get("Scopes") is not None:
        import capo_glue.types.scopes

        out["scopes"] = capo_glue.types.scopes._deserialize_aws_json_1_1(data["Scopes"])
    return out
