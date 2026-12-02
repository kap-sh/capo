"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#SalesforceOAuthConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_output
    import capo_credentialbroker_control.types.o_auth_discovery
    import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output


class SalesforceOAuthConfigurationOutput(TypedDict, closed=True):
    oauth_discovery: NotRequired[
        "capo_credentialbroker_control.types.o_auth_discovery.OAuthDiscovery"
    ]
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_output.ClientAuthenticationConfigurationOutput"
    ]
    on_behalf_of_token_exchange_configuration: NotRequired[
        "capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output.OnBehalfOfTokenExchangeConfigurationOutput"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: SalesforceOAuthConfigurationOutput) -> dict:
    out: dict = {}
    if "oauth_discovery" in value:
        import capo_credentialbroker_control.types.o_auth_discovery

        out["oauthDiscovery"] = (
            capo_credentialbroker_control.types.o_auth_discovery.serialize_json(
                value["oauth_discovery"]
            )
        )
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_output

        out["clientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_output.serialize_json(
                value["client_authentication_configuration"]
            )
        )
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output

        out["onBehalfOfTokenExchangeConfiguration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output.serialize_json(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> SalesforceOAuthConfigurationOutput:
    out: SalesforceOAuthConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("oauthDiscovery") is not None:
        import capo_credentialbroker_control.types.o_auth_discovery

        out["oauth_discovery"] = (
            capo_credentialbroker_control.types.o_auth_discovery.deserialize_json(
                data["oauthDiscovery"]
            )
        )
    if data.get("clientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_output

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_output.deserialize_json(
                data["clientAuthenticationConfiguration"]
            )
        )
    if data.get("onBehalfOfTokenExchangeConfiguration") is not None:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output

        out["on_behalf_of_token_exchange_configuration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output.deserialize_json(
                data["onBehalfOfTokenExchangeConfiguration"]
            )
        )
    return out
