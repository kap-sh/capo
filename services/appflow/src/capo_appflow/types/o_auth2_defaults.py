"""Generated from Smithy shape ``com.amazonaws.appflow#OAuth2Defaults``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.auth_code_url_list
    import capo_appflow.types.o_auth2_custom_properties_list
    import capo_appflow.types.o_auth2_grant_type_supported_list
    import capo_appflow.types.o_auth_scope_list
    import capo_appflow.types.token_url_list


class OAuth2Defaults(TypedDict, closed=True):
    oauth_scopes: NotRequired["capo_appflow.types.o_auth_scope_list.OAuthScopeList"]
    """<p>OAuth 2.0 scopes that the connector supports.</p>"""
    token_urls: NotRequired["capo_appflow.types.token_url_list.TokenUrlList"]
    """<p>Token URLs that can be used for OAuth 2.0 authentication.</p>"""
    auth_code_urls: NotRequired["capo_appflow.types.auth_code_url_list.AuthCodeUrlList"]
    """<p>Auth code URLs that can be used for OAuth 2.0 authentication.</p>"""
    oauth2_grant_types_supported: NotRequired[
        "capo_appflow.types.o_auth2_grant_type_supported_list.OAuth2GrantTypeSupportedList"
    ]
    """<p>OAuth 2.0 grant types supported by the connector.</p>"""
    oauth2_custom_properties: NotRequired[
        "capo_appflow.types.o_auth2_custom_properties_list.OAuth2CustomPropertiesList"
    ]
    """<p>List of custom parameters required for OAuth 2.0 authentication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OAuth2Defaults:
    out: OAuth2Defaults = {}  # type: ignore[typeddict-item]
    if data.get("oauthScopes") is not None:
        import capo_appflow.types.o_auth_scope_list

        out["oauth_scopes"] = capo_appflow.types.o_auth_scope_list._deserialize_json(
            data["oauthScopes"]
        )
    if data.get("tokenUrls") is not None:
        import capo_appflow.types.token_url_list

        out["token_urls"] = capo_appflow.types.token_url_list._deserialize_json(
            data["tokenUrls"]
        )
    if data.get("authCodeUrls") is not None:
        import capo_appflow.types.auth_code_url_list

        out["auth_code_urls"] = capo_appflow.types.auth_code_url_list._deserialize_json(
            data["authCodeUrls"]
        )
    if data.get("oauth2GrantTypesSupported") is not None:
        import capo_appflow.types.o_auth2_grant_type_supported_list

        out["oauth2_grant_types_supported"] = (
            capo_appflow.types.o_auth2_grant_type_supported_list._deserialize_json(
                data["oauth2GrantTypesSupported"]
            )
        )
    if data.get("oauth2CustomProperties") is not None:
        import capo_appflow.types.o_auth2_custom_properties_list

        out["oauth2_custom_properties"] = (
            capo_appflow.types.o_auth2_custom_properties_list._deserialize_json(
                data["oauth2CustomProperties"]
            )
        )
    return out
