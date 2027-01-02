"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#TokenExchangeRequesterConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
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
def _serialize_json(value: TokenExchangeRequesterConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TokenExchangeRequesterConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "requesterClientAuthenticationConfiguration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        return {
            "requesterClientAuthenticationConfiguration": capo_credentialbroker_control.types.client_authentication_configuration_input._serialize_json(
                value["requesterClientAuthenticationConfiguration"]
            )
        }
    elif "noClient" in value:
        return {"noClient": {}}
    else:
        raise SerializationError(
            "TokenExchangeRequesterConfigurationInput: no variant present"
        )


def _redact_sensitive(
    value: TokenExchangeRequesterConfigurationInput,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "requesterClientAuthenticationConfiguration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["requesterClientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input._redact_sensitive(
                value["requesterClientAuthenticationConfiguration"]
            )
        )
    return out
