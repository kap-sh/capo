"""Generated from Smithy shape ``com.amazonaws.amplifygen3#OidcConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_control_grant_type
    import capo_amplifygen3.types.access_control_token_type
    import capo_amplifygen3.types.refresh_token_strategy
    import capo_amplifygen3.types.request_params_map
    import capo_amplifygen3.types.token_validation_list


class OidcConfigOutput(TypedDict, closed=True):
    issuer_url: NotRequired["str"]
    """<p>The issuer URL for the OpenID Connect (OIDC) provider.</p>"""
    client_id: NotRequired["str"]
    """<p>The client ID for the identity provider.</p>"""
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
def _deserialize_json(data: dict) -> OidcConfigOutput:
    out: OidcConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("IssuerUrl") is not None:
        out["issuer_url"] = data["IssuerUrl"]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("TokenType") is not None:
        import capo_amplifygen3.types.access_control_token_type

        out["token_type"] = (
            capo_amplifygen3.types.access_control_token_type._deserialize_json(
                data["TokenType"]
            )
        )
    if data.get("TokenValidations") is not None:
        import capo_amplifygen3.types.token_validation_list

        out["token_validations"] = (
            capo_amplifygen3.types.token_validation_list._deserialize_json(
                data["TokenValidations"]
            )
        )
    if data.get("AuthorizationEndpoint") is not None:
        out["authorization_endpoint"] = data["AuthorizationEndpoint"]
    if data.get("TokenEndpoint") is not None:
        out["token_endpoint"] = data["TokenEndpoint"]
    if data.get("GrantType") is not None:
        import capo_amplifygen3.types.access_control_grant_type

        out["grant_type"] = (
            capo_amplifygen3.types.access_control_grant_type._deserialize_json(
                data["GrantType"]
            )
        )
    if data.get("RefreshTokenStrategy") is not None:
        import capo_amplifygen3.types.refresh_token_strategy

        out["refresh_token_strategy"] = (
            capo_amplifygen3.types.refresh_token_strategy._deserialize_json(
                data["RefreshTokenStrategy"]
            )
        )
    if data.get("AuthorizeRequestParams") is not None:
        import capo_amplifygen3.types.request_params_map

        out["authorize_request_params"] = (
            capo_amplifygen3.types.request_params_map._deserialize_json(
                data["AuthorizeRequestParams"]
            )
        )
    if data.get("TokenRequestParams") is not None:
        import capo_amplifygen3.types.request_params_map

        out["token_request_params"] = (
            capo_amplifygen3.types.request_params_map._deserialize_json(
                data["TokenRequestParams"]
            )
        )
    return out
