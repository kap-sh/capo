"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AtlassianOAuthConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_input


class AtlassianOAuthConfigurationInput(TypedDict, closed=True):
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_input.ClientAuthenticationConfigurationInput"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: AtlassianOAuthConfigurationInput) -> dict:
    out: dict = {}
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["clientAuthenticationConfiguration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input._serialize_json(
                value["client_authentication_configuration"]
            )
        )
    return out


def _redact_sensitive(value: AtlassianOAuthConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_authentication_configuration" in value:
        import capo_credentialbroker_control.types.client_authentication_configuration_input

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_input._redact_sensitive(
                value["client_authentication_configuration"]
            )
        )
    return out
