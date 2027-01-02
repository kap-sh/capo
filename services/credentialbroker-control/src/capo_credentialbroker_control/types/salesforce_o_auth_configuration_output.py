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
def _deserialize_json(data: dict) -> SalesforceOAuthConfigurationOutput:
    out: SalesforceOAuthConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("oauthDiscovery") is not None:
        import capo_credentialbroker_control.types.o_auth_discovery

        out["oauth_discovery"] = (
            capo_credentialbroker_control.types.o_auth_discovery._deserialize_json(
                data["oauthDiscovery"]
            )
        )
    if data.get("clientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_output

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_output._deserialize_json(
                data["clientAuthenticationConfiguration"]
            )
        )
    if data.get("onBehalfOfTokenExchangeConfiguration") is not None:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output

        out["on_behalf_of_token_exchange_configuration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_output._deserialize_json(
                data["onBehalfOfTokenExchangeConfiguration"]
            )
        )
    return out
