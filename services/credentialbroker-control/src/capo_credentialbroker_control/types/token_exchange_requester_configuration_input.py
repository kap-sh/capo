"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#TokenExchangeRequesterConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_input


class TokenExchangeRequesterConfigurationInputRequesterClientAuthenticationConfigurationMember(
    TypedDict, closed=True
):
    requesterClientAuthenticationConfiguration: "capo_credentialbroker_control.types.client_authentication_configuration_input.ClientAuthenticationConfigurationInput"


class TokenExchangeRequesterConfigurationInputNoClientMember(TypedDict, closed=True):
    noClient: "None"


TokenExchangeRequesterConfigurationInput: TypeAlias = (
    TokenExchangeRequesterConfigurationInputRequesterClientAuthenticationConfigurationMember
    | TokenExchangeRequesterConfigurationInputNoClientMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: TokenExchangeRequesterConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TokenExchangeRequesterConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "requesterClientAuthenticationConfiguration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        return {
            "requesterClientAuthenticationConfiguration": capo_credentialbroker_control.types.client_authentication_configuration_input.serialize_json(
                value["requesterClientAuthenticationConfiguration"]
            )
        }
    elif "noClient" in value:
        return {"noClient": {}}
    else:
        raise SerializationError(
            "TokenExchangeRequesterConfigurationInput: no variant present"
        )


def deserialize_json(data: dict) -> TokenExchangeRequesterConfigurationInput:
    if data.get("requesterClientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        return {
            "requesterClientAuthenticationConfiguration": capo_credentialbroker_control.types.client_authentication_configuration_input.deserialize_json(
                data["requesterClientAuthenticationConfiguration"]
            )
        }
    elif data.get("noClient") is not None:
        return {"noClient": None}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "TokenExchangeRequesterConfigurationInput: no recognized variant key"
        )


def redact_sensitive(value: TokenExchangeRequesterConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "requesterClientAuthenticationConfiguration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["requesterClientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input.redact_sensitive(
                value["requesterClientAuthenticationConfiguration"]
            )
        )
    return out
