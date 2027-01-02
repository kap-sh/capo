"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CustomOAuthConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_input
    import capo_credentialbroker_control.types.o_auth_discovery
    import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input


class CustomOAuthConfigurationInput(TypedDict, closed=True):
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_input.ClientAuthenticationConfigurationInput"
    ]
    oauth_discovery: (
        "capo_credentialbroker_control.types.o_auth_discovery.OAuthDiscovery"
    )
    on_behalf_of_token_exchange_configuration: NotRequired[
        "capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.OnBehalfOfTokenExchangeConfigurationInput"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomOAuthConfigurationInput) -> dict:
    out: dict = {}
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["clientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input._serialize_json(
                value["client_authentication_configuration"]
            )
        )
    import capo_credentialbroker_control.types.o_auth_discovery

    out["oauthDiscovery"] = (
        capo_credentialbroker_control.types.o_auth_discovery._serialize_json(
            value["oauth_discovery"]
        )
    )
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["onBehalfOfTokenExchangeConfiguration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input._serialize_json(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out


def _redact_sensitive(value: CustomOAuthConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input._redact_sensitive(
                value["client_authentication_configuration"]
            )
        )
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["on_behalf_of_token_exchange_configuration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input._redact_sensitive(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out
