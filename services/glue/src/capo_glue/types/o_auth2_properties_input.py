"""Generated from Smithy shape ``com.amazonaws.glue#OAuth2PropertiesInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.authorization_code_properties
    import capo_glue.types.o_auth2_client_application
    import capo_glue.types.o_auth2_credentials
    import capo_glue.types.o_auth2_grant_type
    import capo_glue.types.token_url
    import capo_glue.types.token_url_parameters_map


class OAuth2PropertiesInput(TypedDict, closed=True):
    o_auth2_grant_type: NotRequired[
        "capo_glue.types.o_auth2_grant_type.OAuth2GrantType"
    ]
    """<p>The OAuth2 grant type in the CreateConnection request. For example, <code>AUTHORIZATION_CODE</code>, <code>JWT_BEARER</code>, <code>REFRESH_TOKEN</code>, or <code>CLIENT_CREDENTIALS</code>.</p>"""
    o_auth2_client_application: NotRequired[
        "capo_glue.types.o_auth2_client_application.OAuth2ClientApplication"
    ]
    """<p>The client application type in the CreateConnection request. For example, <code>AWS_MANAGED</code> or <code>USER_MANAGED</code>.</p>"""
    token_url: NotRequired["capo_glue.types.token_url.TokenUrl"]
    """<p>The URL of the provider's authentication server, to exchange an authorization code for an access token.</p>"""
    token_url_parameters_map: NotRequired[
        "capo_glue.types.token_url_parameters_map.TokenUrlParametersMap"
    ]
    """<p>A map of parameters that are added to the token <code>GET</code> request.</p>"""
    authorization_code_properties: NotRequired[
        "capo_glue.types.authorization_code_properties.AuthorizationCodeProperties"
    ]
    """<p>The set of properties required for the the OAuth2 <code>AUTHORIZATION_CODE</code> grant type.</p>"""
    o_auth2_credentials: NotRequired[
        "capo_glue.types.o_auth2_credentials.OAuth2Credentials"
    ]
    """<p>The credentials used when the authentication type is OAuth2 authentication.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OAuth2PropertiesInput) -> dict:
    out: dict = {}
    if "o_auth2_grant_type" in value:
        import capo_glue.types.o_auth2_grant_type

        out["OAuth2GrantType"] = (
            capo_glue.types.o_auth2_grant_type._serialize_aws_json_1_1(
                value["o_auth2_grant_type"]
            )
        )
    if "o_auth2_client_application" in value:
        import capo_glue.types.o_auth2_client_application

        out["OAuth2ClientApplication"] = (
            capo_glue.types.o_auth2_client_application._serialize_aws_json_1_1(
                value["o_auth2_client_application"]
            )
        )
    if "token_url" in value:
        out["TokenUrl"] = value["token_url"]
    if "token_url_parameters_map" in value:
        import capo_glue.types.token_url_parameters_map

        out["TokenUrlParametersMap"] = (
            capo_glue.types.token_url_parameters_map._serialize_aws_json_1_1(
                value["token_url_parameters_map"]
            )
        )
    if "authorization_code_properties" in value:
        import capo_glue.types.authorization_code_properties

        out["AuthorizationCodeProperties"] = (
            capo_glue.types.authorization_code_properties._serialize_aws_json_1_1(
                value["authorization_code_properties"]
            )
        )
    if "o_auth2_credentials" in value:
        import capo_glue.types.o_auth2_credentials

        out["OAuth2Credentials"] = (
            capo_glue.types.o_auth2_credentials._serialize_aws_json_1_1(
                value["o_auth2_credentials"]
            )
        )
    return out


def _redact_sensitive(value: OAuth2PropertiesInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization_code_properties" in value:
        import capo_glue.types.authorization_code_properties

        out["authorization_code_properties"] = (
            capo_glue.types.authorization_code_properties._redact_sensitive(
                value["authorization_code_properties"]
            )
        )
    if "o_auth2_credentials" in value:
        import capo_glue.types.o_auth2_credentials

        out["o_auth2_credentials"] = (
            capo_glue.types.o_auth2_credentials._redact_sensitive(
                value["o_auth2_credentials"]
            )
        )
    return out
