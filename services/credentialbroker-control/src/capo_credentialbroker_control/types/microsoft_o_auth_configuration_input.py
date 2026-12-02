"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#MicrosoftOAuthConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_input
    import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input
    import capo_credentialbroker_control.types.tenant_id


class MicrosoftOAuthConfigurationInput(TypedDict, closed=True):
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_input.ClientAuthenticationConfigurationInput"
    ]
    tenant_id: NotRequired["capo_credentialbroker_control.types.tenant_id.TenantId"]
    """<p>Entra tenant. Resolves into tenant-specific discovery endpoints.</p>"""
    on_behalf_of_token_exchange_configuration: NotRequired[
        "capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.OnBehalfOfTokenExchangeConfigurationInput"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: MicrosoftOAuthConfigurationInput) -> dict:
    out: dict = {}
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["clientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.serialize_json(
                value["client_authentication_configuration"]
            )
        )
    if "tenant_id" in value:
        out["tenantId"] = value["tenant_id"]
    if "on_behalf_of_token_exchange_configuration" in value:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["onBehalfOfTokenExchangeConfiguration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.serialize_json(
                value["on_behalf_of_token_exchange_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> MicrosoftOAuthConfigurationInput:
    out: MicrosoftOAuthConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("clientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.deserialize_json(
                data["clientAuthenticationConfiguration"]
            )
        )
    if data.get("tenantId") is not None:
        out["tenant_id"] = data["tenantId"]
    if data.get("onBehalfOfTokenExchangeConfiguration") is not None:
        import capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input

        out["on_behalf_of_token_exchange_configuration"] = (
            capo_credentialbroker_control.types.on_behalf_of_token_exchange_configuration_input.deserialize_json(
                data["onBehalfOfTokenExchangeConfiguration"]
            )
        )
    return out


def redact_sensitive(value: MicrosoftOAuthConfigurationInput) -> dict[str, Any]:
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
