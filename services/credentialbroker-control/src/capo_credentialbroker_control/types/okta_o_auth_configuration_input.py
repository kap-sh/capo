"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#OktaOAuthConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_input
    import capo_credentialbroker_control.types.okta_domain
    import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input


class OktaOAuthConfigurationInput(TypedDict, closed=True):
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_input.ClientAuthenticationConfigurationInput"
    ]
    okta_domain: "capo_credentialbroker_control.types.okta_domain.OktaDomain"
    """<p>Okta org domain (e.g. "mycompany.okta.com"). Resolves per-tenant endpoints.</p>"""
    on_behalf_of_token_exchange_configuration: NotRequired[
        "capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.OnBehalfOfTokenExchangeConfigurationInput"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: OktaOAuthConfigurationInput) -> dict:
    out: dict = {}
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["clientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.serialize_json(
                value["client_authentication_configuration"]
            )
        )
    out["oktaDomain"] = value["okta_domain"]
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["onBehalfOfTokenExchangeConfiguration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.serialize_json(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> OktaOAuthConfigurationInput:
    out: OktaOAuthConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("clientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.deserialize_json(
                data["clientAuthenticationConfiguration"]
            )
        )
    if data.get("oktaDomain") is not None:
        out["okta_domain"] = data["oktaDomain"]
    else:
        out["okta_domain"] = ""
    if data.get("onBehalfOfTokenExchangeConfiguration") is not None:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["on_behalf_of_token_exchange_configuration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.deserialize_json(
                data["onBehalfOfTokenExchangeConfiguration"]
            )
        )
    return out


def redact_sensitive(value: OktaOAuthConfigurationInput) -> dict[str, Any]:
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
