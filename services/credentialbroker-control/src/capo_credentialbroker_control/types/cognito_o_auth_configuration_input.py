"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CognitoOAuthConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_input
    import capo_credentialbroker_control.types.cognito_region
    import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input
    import capo_credentialbroker_control.types.user_pool_id


class CognitoOAuthConfigurationInput(TypedDict, closed=True):
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_input.ClientAuthenticationConfigurationInput"
    ]
    user_pool_id: "capo_credentialbroker_control.types.user_pool_id.UserPoolId"
    """<p>Identifier of the Amazon Cognito user pool that issues the credentials.</p>"""
    cognito_region: NotRequired[
        "capo_credentialbroker_control.types.cognito_region.CognitoRegion"
    ]
    """<p>Defaults to the call region when omitted.</p>"""
    on_behalf_of_token_exchange_configuration: NotRequired[
        "capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.OnBehalfOfTokenExchangeConfigurationInput"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: CognitoOAuthConfigurationInput) -> dict:
    out: dict = {}
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["clientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.serialize_json(
                value["client_authentication_configuration"]
            )
        )
    out["userPoolId"] = value["user_pool_id"]
    if "cognito_region" in value:
        out["cognitoRegion"] = value["cognito_region"]
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["onBehalfOfTokenExchangeConfiguration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.serialize_json(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> CognitoOAuthConfigurationInput:
    out: CognitoOAuthConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("clientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.deserialize_json(
                data["clientAuthenticationConfiguration"]
            )
        )
    if data.get("userPoolId") is not None:
        out["user_pool_id"] = data["userPoolId"]
    else:
        out["user_pool_id"] = ""
    if data.get("cognitoRegion") is not None:
        out["cognito_region"] = data["cognitoRegion"]
    if data.get("onBehalfOfTokenExchangeConfiguration") is not None:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["on_behalf_of_token_exchange_configuration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.deserialize_json(
                data["onBehalfOfTokenExchangeConfiguration"]
            )
        )
    return out


def redact_sensitive(value: CognitoOAuthConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.redact_sensitive(
                value["client_authentication_configuration"]
            )
        )
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["on_behalf_of_token_exchange_configuration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.redact_sensitive(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out
