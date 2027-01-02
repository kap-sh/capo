"""Generated from Smithy shape ``com.amazonaws.amplifybackend#UpdateBackendAuthResourceConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.auth_resources
    import capo_amplifybackend.types.service
    import capo_amplifybackend.types.update_backend_auth_identity_pool_config
    import capo_amplifybackend.types.update_backend_auth_user_pool_config


class UpdateBackendAuthResourceConfig(TypedDict, closed=True):
    auth_resources: NotRequired[
        "capo_amplifybackend.types.auth_resources.AuthResources"
    ]
    """<p>Defines the service name to use when configuring an authentication resource in your Amplify project.</p>"""
    identity_pool_configs: NotRequired[
        "capo_amplifybackend.types.update_backend_auth_identity_pool_config.UpdateBackendAuthIdentityPoolConfig"
    ]
    """<p>Describes the authorization configuration for the Amazon Cognito identity pool, provisioned as a part of your auth resource in the Amplify project.</p>"""
    service: NotRequired["capo_amplifybackend.types.service.Service"]
    """<p>Defines the service name to use when configuring an authentication resource in your Amplify project.</p>"""
    user_pool_configs: NotRequired[
        "capo_amplifybackend.types.update_backend_auth_user_pool_config.UpdateBackendAuthUserPoolConfig"
    ]
    """<p>Describes the authentication configuration for the Amazon Cognito user pool, provisioned as a part of your auth resource in the Amplify project.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateBackendAuthResourceConfig) -> dict:
    out: dict = {}
    if "auth_resources" in value:
        import capo_amplifybackend.types.auth_resources

        out["authResources"] = capo_amplifybackend.types.auth_resources._serialize_json(
            value["auth_resources"]
        )
    if "identity_pool_configs" in value:
        import capo_amplifybackend.types.update_backend_auth_identity_pool_config

        out["identityPoolConfigs"] = (
            capo_amplifybackend.types.update_backend_auth_identity_pool_config._serialize_json(
                value["identity_pool_configs"]
            )
        )
    if "service" in value:
        import capo_amplifybackend.types.service

        out["service"] = capo_amplifybackend.types.service._serialize_json(
            value["service"]
        )
    if "user_pool_configs" in value:
        import capo_amplifybackend.types.update_backend_auth_user_pool_config

        out["userPoolConfigs"] = (
            capo_amplifybackend.types.update_backend_auth_user_pool_config._serialize_json(
                value["user_pool_configs"]
            )
        )
    return out


def _redact_sensitive(value: UpdateBackendAuthResourceConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_pool_configs" in value:
        import capo_amplifybackend.types.update_backend_auth_user_pool_config

        out["user_pool_configs"] = (
            capo_amplifybackend.types.update_backend_auth_user_pool_config._redact_sensitive(
                value["user_pool_configs"]
            )
        )
    return out
