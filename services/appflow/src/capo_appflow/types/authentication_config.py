"""Generated from Smithy shape ``com.amazonaws.appflow#AuthenticationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.boolean
    import capo_appflow.types.custom_auth_config_list
    import capo_appflow.types.o_auth2_defaults


class AuthenticationConfig(TypedDict, closed=True):
    is_basic_auth_supported: "capo_appflow.types.boolean.Boolean"
    """<p>Indicates whether basic authentication is supported by the connector.</p>"""
    is_api_key_auth_supported: "capo_appflow.types.boolean.Boolean"
    """<p>Indicates whether API key authentication is supported by the connector</p>"""
    is_o_auth2_supported: "capo_appflow.types.boolean.Boolean"
    """<p>Indicates whether OAuth 2.0 authentication is supported by the connector.</p>"""
    is_custom_auth_supported: "capo_appflow.types.boolean.Boolean"
    """<p>Indicates whether custom authentication is supported by the connector</p>"""
    o_auth2_defaults: NotRequired["capo_appflow.types.o_auth2_defaults.OAuth2Defaults"]
    """<p>Contains the default values required for OAuth 2.0 authentication.</p>"""
    custom_auth_configs: NotRequired[
        "capo_appflow.types.custom_auth_config_list.CustomAuthConfigList"
    ]
    """<p>Contains information required for custom authentication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuthenticationConfig:
    out: AuthenticationConfig = {}  # type: ignore[typeddict-item]
    if data.get("isBasicAuthSupported") is not None:
        out["is_basic_auth_supported"] = data["isBasicAuthSupported"]
    else:
        out["is_basic_auth_supported"] = False
    if data.get("isApiKeyAuthSupported") is not None:
        out["is_api_key_auth_supported"] = data["isApiKeyAuthSupported"]
    else:
        out["is_api_key_auth_supported"] = False
    if data.get("isOAuth2Supported") is not None:
        out["is_o_auth2_supported"] = data["isOAuth2Supported"]
    else:
        out["is_o_auth2_supported"] = False
    if data.get("isCustomAuthSupported") is not None:
        out["is_custom_auth_supported"] = data["isCustomAuthSupported"]
    else:
        out["is_custom_auth_supported"] = False
    if data.get("oAuth2Defaults") is not None:
        import capo_appflow.types.o_auth2_defaults

        out["o_auth2_defaults"] = capo_appflow.types.o_auth2_defaults._deserialize_json(
            data["oAuth2Defaults"]
        )
    if data.get("customAuthConfigs") is not None:
        import capo_appflow.types.custom_auth_config_list

        out["custom_auth_configs"] = (
            capo_appflow.types.custom_auth_config_list._deserialize_json(
                data["customAuthConfigs"]
            )
        )
    return out
