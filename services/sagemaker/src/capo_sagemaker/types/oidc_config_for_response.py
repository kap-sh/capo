"""Generated from Smithy shape ``com.amazonaws.sagemaker#OidcConfigForResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.authentication_request_extra_params
    import capo_sagemaker.types.client_id
    import capo_sagemaker.types.oidc_endpoint
    import capo_sagemaker.types.scope


class OidcConfigForResponse(TypedDict, closed=True):
    client_id: NotRequired["capo_sagemaker.types.client_id.ClientId"]
    """<p>The OIDC IdP client ID used to configure your private workforce.</p>"""
    issuer: NotRequired["capo_sagemaker.types.oidc_endpoint.OidcEndpoint"]
    """<p>The OIDC IdP issuer used to configure your private workforce.</p>"""
    authorization_endpoint: NotRequired[
        "capo_sagemaker.types.oidc_endpoint.OidcEndpoint"
    ]
    """<p>The OIDC IdP authorization endpoint used to configure your private workforce.</p>"""
    token_endpoint: NotRequired["capo_sagemaker.types.oidc_endpoint.OidcEndpoint"]
    """<p>The OIDC IdP token endpoint used to configure your private workforce.</p>"""
    user_info_endpoint: NotRequired["capo_sagemaker.types.oidc_endpoint.OidcEndpoint"]
    """<p>The OIDC IdP user information endpoint used to configure your private workforce.</p>"""
    logout_endpoint: NotRequired["capo_sagemaker.types.oidc_endpoint.OidcEndpoint"]
    """<p>The OIDC IdP logout endpoint used to configure your private workforce.</p>"""
    jwks_uri: NotRequired["capo_sagemaker.types.oidc_endpoint.OidcEndpoint"]
    """<p>The OIDC IdP JSON Web Key Set (Jwks) URI used to configure your private workforce.</p>"""
    scope: NotRequired["capo_sagemaker.types.scope.Scope"]
    """<p>An array of string identifiers used to refer to the specific pieces of user data or claims that the client application wants to access.</p>"""
    authentication_request_extra_params: NotRequired[
        "capo_sagemaker.types.authentication_request_extra_params.AuthenticationRequestExtraParams"
    ]
    """<p>A string to string map of identifiers specific to the custom identity provider (IdP) being used.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OidcConfigForResponse:
    out: OidcConfigForResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("Issuer") is not None:
        out["issuer"] = data["Issuer"]
    if data.get("AuthorizationEndpoint") is not None:
        out["authorization_endpoint"] = data["AuthorizationEndpoint"]
    if data.get("TokenEndpoint") is not None:
        out["token_endpoint"] = data["TokenEndpoint"]
    if data.get("UserInfoEndpoint") is not None:
        out["user_info_endpoint"] = data["UserInfoEndpoint"]
    if data.get("LogoutEndpoint") is not None:
        out["logout_endpoint"] = data["LogoutEndpoint"]
    if data.get("JwksUri") is not None:
        out["jwks_uri"] = data["JwksUri"]
    if data.get("Scope") is not None:
        out["scope"] = data["Scope"]
    if data.get("AuthenticationRequestExtraParams") is not None:
        import capo_sagemaker.types.authentication_request_extra_params

        out["authentication_request_extra_params"] = (
            capo_sagemaker.types.authentication_request_extra_params._deserialize_aws_json_1_1(
                data["AuthenticationRequestExtraParams"]
            )
        )
    return out
