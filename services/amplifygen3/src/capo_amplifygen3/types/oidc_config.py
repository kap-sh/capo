"""Generated from Smithy shape ``com.amazonaws.amplifygen3#OidcConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_control_grant_type
    import capo_amplifygen3.types.access_control_token_type
    import capo_amplifygen3.types.oidc_client_secret
    import capo_amplifygen3.types.refresh_token_strategy
    import capo_amplifygen3.types.request_params_map
    import capo_amplifygen3.types.token_validation_list


class OidcConfig(TypedDict, closed=True):
    issuer_url: "str"
    """<p>The issuer URL for the OpenID Connect (OIDC) provider.</p>"""
    client_id: "str"
    """<p>The client ID for the identity provider.</p>"""
    client_secret: "capo_amplifygen3.types.oidc_client_secret.OidcClientSecret"
    """<p>The client secret for the identity provider.</p>"""
    token_type: NotRequired[
        "capo_amplifygen3.types.access_control_token_type.AccessControlTokenType"
    ]
    """<p>The type of token used to authorize requests.</p>"""
    token_validations: NotRequired[
        "capo_amplifygen3.types.token_validation_list.TokenValidationList"
    ]
    """<p>The validations applied to tokens.</p>"""
    authorization_endpoint: NotRequired["str"]
    """<p>The authorization endpoint of the OpenID Connect (OIDC) provider.</p>"""
    token_endpoint: NotRequired["str"]
    """<p>The token endpoint of the OpenID Connect (OIDC) provider.</p>"""
    grant_type: NotRequired[
        "capo_amplifygen3.types.access_control_grant_type.AccessControlGrantType"
    ]
    """<p>The OAuth grant type used to obtain tokens.</p>"""
    refresh_token_strategy: NotRequired[
        "capo_amplifygen3.types.refresh_token_strategy.RefreshTokenStrategy"
    ]
    """<p>The strategy used to obtain refresh tokens.</p>"""
    authorize_request_params: NotRequired[
        "capo_amplifygen3.types.request_params_map.RequestParamsMap"
    ]
    """<p>Additional parameters to include in the authorization request.</p>"""
    token_request_params: NotRequired[
        "capo_amplifygen3.types.request_params_map.RequestParamsMap"
    ]
    """<p>Additional parameters to include in the token request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OidcConfig) -> dict:
    out: dict = {}
    out["IssuerUrl"] = value["issuer_url"]
    out["ClientId"] = value["client_id"]
    out["ClientSecret"] = value["client_secret"]
    if "token_type" in value:
        import capo_amplifygen3.types.access_control_token_type

        out["TokenType"] = (
            capo_amplifygen3.types.access_control_token_type._serialize_json(
                value["token_type"]
            )
        )
    if "token_validations" in value:
        import capo_amplifygen3.types.token_validation_list

        out["TokenValidations"] = (
            capo_amplifygen3.types.token_validation_list._serialize_json(
                value["token_validations"]
            )
        )
    if "authorization_endpoint" in value:
        out["AuthorizationEndpoint"] = value["authorization_endpoint"]
    if "token_endpoint" in value:
        out["TokenEndpoint"] = value["token_endpoint"]
    if "grant_type" in value:
        import capo_amplifygen3.types.access_control_grant_type

        out["GrantType"] = (
            capo_amplifygen3.types.access_control_grant_type._serialize_json(
                value["grant_type"]
            )
        )
    if "refresh_token_strategy" in value:
        import capo_amplifygen3.types.refresh_token_strategy

        out["RefreshTokenStrategy"] = (
            capo_amplifygen3.types.refresh_token_strategy._serialize_json(
                value["refresh_token_strategy"]
            )
        )
    if "authorize_request_params" in value:
        import capo_amplifygen3.types.request_params_map

        out["AuthorizeRequestParams"] = (
            capo_amplifygen3.types.request_params_map._serialize_json(
                value["authorize_request_params"]
            )
        )
    if "token_request_params" in value:
        import capo_amplifygen3.types.request_params_map

        out["TokenRequestParams"] = (
            capo_amplifygen3.types.request_params_map._serialize_json(
                value["token_request_params"]
            )
        )
    return out


def _redact_sensitive(value: OidcConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_secret" in value:
        out["client_secret"] = "*** Sensitive Data Redacted ***"
    return out
