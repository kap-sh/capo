"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#TokenExchangeRequesterConfigurationOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_output


class TokenExchangeRequesterConfigurationOutputRequesterClientAuthenticationConfigurationMember(
    TypedDict, closed=True
):
    requesterClientAuthenticationConfiguration: "capo_credentialbroker_control.types.client_authentication_configuration_output.ClientAuthenticationConfigurationOutput"


class TokenExchangeRequesterConfigurationOutputNoClientMember(TypedDict, closed=True):
    noClient: "None"


TokenExchangeRequesterConfigurationOutput: TypeAlias = (
    TokenExchangeRequesterConfigurationOutputRequesterClientAuthenticationConfigurationMember
    | TokenExchangeRequesterConfigurationOutputNoClientMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: TokenExchangeRequesterConfigurationOutput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TokenExchangeRequesterConfigurationOutput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "requesterClientAuthenticationConfiguration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_output

        return {
            "requesterClientAuthenticationConfiguration": capo_credentialbroker_control.types.client_authentication_configuration_output.serialize_json(
                value["requesterClientAuthenticationConfiguration"]
            )
        }
    elif "noClient" in value:
        return {"noClient": {}}
    else:
        raise SerializationError(
            "TokenExchangeRequesterConfigurationOutput: no variant present"
        )


def deserialize_json(data: dict) -> TokenExchangeRequesterConfigurationOutput:
    if data.get("requesterClientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_output

        return {
            "requesterClientAuthenticationConfiguration": capo_credentialbroker_control.types.client_authentication_configuration_output.deserialize_json(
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
            "TokenExchangeRequesterConfigurationOutput: no recognized variant key"
        )
