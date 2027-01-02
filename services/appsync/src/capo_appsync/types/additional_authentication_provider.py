"""Generated from Smithy shape ``com.amazonaws.appsync#AdditionalAuthenticationProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.authentication_type
    import capo_appsync.types.cognito_user_pool_config
    import capo_appsync.types.lambda_authorizer_config
    import capo_appsync.types.open_id_connect_config


class AdditionalAuthenticationProvider(TypedDict, closed=True):
    authentication_type: NotRequired[
        "capo_appsync.types.authentication_type.AuthenticationType"
    ]
    """<p>The authentication type: API key, Identity and Access Management (IAM), OpenID Connect (OIDC), Amazon Cognito user pools, or Lambda.</p>"""
    open_id_connect_config: NotRequired[
        "capo_appsync.types.open_id_connect_config.OpenIDConnectConfig"
    ]
    """<p>The OIDC configuration.</p>"""
    user_pool_config: NotRequired[
        "capo_appsync.types.cognito_user_pool_config.CognitoUserPoolConfig"
    ]
    """<p>The Amazon Cognito user pool configuration.</p>"""
    lambda_authorizer_config: NotRequired[
        "capo_appsync.types.lambda_authorizer_config.LambdaAuthorizerConfig"
    ]
    """<p>Configuration for Lambda function authorization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AdditionalAuthenticationProvider) -> dict:
    out: dict = {}
    if "authentication_type" in value:
        import capo_appsync.types.authentication_type

        out["authenticationType"] = (
            capo_appsync.types.authentication_type._serialize_json(
                value["authentication_type"]
            )
        )
    if "open_id_connect_config" in value:
        import capo_appsync.types.open_id_connect_config

        out["openIDConnectConfig"] = (
            capo_appsync.types.open_id_connect_config._serialize_json(
                value["open_id_connect_config"]
            )
        )
    if "user_pool_config" in value:
        import capo_appsync.types.cognito_user_pool_config

        out["userPoolConfig"] = (
            capo_appsync.types.cognito_user_pool_config._serialize_json(
                value["user_pool_config"]
            )
        )
    if "lambda_authorizer_config" in value:
        import capo_appsync.types.lambda_authorizer_config

        out["lambdaAuthorizerConfig"] = (
            capo_appsync.types.lambda_authorizer_config._serialize_json(
                value["lambda_authorizer_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AdditionalAuthenticationProvider:
    out: AdditionalAuthenticationProvider = {}  # type: ignore[typeddict-item]
    if data.get("authenticationType") is not None:
        import capo_appsync.types.authentication_type

        out["authentication_type"] = (
            capo_appsync.types.authentication_type._deserialize_json(
                data["authenticationType"]
            )
        )
    if data.get("openIDConnectConfig") is not None:
        import capo_appsync.types.open_id_connect_config

        out["open_id_connect_config"] = (
            capo_appsync.types.open_id_connect_config._deserialize_json(
                data["openIDConnectConfig"]
            )
        )
    if data.get("userPoolConfig") is not None:
        import capo_appsync.types.cognito_user_pool_config

        out["user_pool_config"] = (
            capo_appsync.types.cognito_user_pool_config._deserialize_json(
                data["userPoolConfig"]
            )
        )
    if data.get("lambdaAuthorizerConfig") is not None:
        import capo_appsync.types.lambda_authorizer_config

        out["lambda_authorizer_config"] = (
            capo_appsync.types.lambda_authorizer_config._deserialize_json(
                data["lambdaAuthorizerConfig"]
            )
        )
    return out
