"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#SalesforceOAuthConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_input
    import capo_credentialbroker_control.types.instance_url
    import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input


class SalesforceOAuthConfigurationInput(TypedDict, closed=True):
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_input.ClientAuthenticationConfigurationInput"
    ]
    instance_url: "capo_credentialbroker_control.types.instance_url.InstanceUrl"
    """<p>Salesforce My Domain host (e.g. "mycompany.my.salesforce.com").</p>"""
    on_behalf_of_token_exchange_configuration: NotRequired[
        "capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.OnBehalfOfTokenExchangeConfigurationInput"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: SalesforceOAuthConfigurationInput) -> dict:
    out: dict = {}
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["clientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input._serialize_json(
                value["client_authentication_configuration"]
            )
        )
    out["instanceUrl"] = value["instance_url"]
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["onBehalfOfTokenExchangeConfiguration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input._serialize_json(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out


def _redact_sensitive(value: SalesforceOAuthConfigurationInput) -> dict[str, Any]:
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
