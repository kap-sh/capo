"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ClientAuthenticationConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_method
    import capo_credentialbroker_control.types.client_id
    import capo_credentialbroker_control.types.client_secret_input


class ClientAuthenticationConfigurationInput(TypedDict, closed=True):
    client_authentication_method: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_method.ClientAuthenticationMethod"
    ]
    """<p>How the client authenticates to its authorization server. Optional: when omitted, the service defaults to CLIENT_SECRET_BASIC. CLIENT_SECRET_BASIC and CLIENT_SECRET_POST both require a clientSecret; NONE is a public client that sends no secret.</p>"""
    client_id: "capo_credentialbroker_control.types.client_id.ClientId"
    """<p>OAuth client identifier registered with the authorization server.</p>"""
    client_secret: NotRequired[
        "capo_credentialbroker_control.types.client_secret_input.ClientSecretInput"
    ]
    """<p>The client secret, supplied either as a value for the service to store or as a reference to a secret you own. Required when clientAuthenticationMethod is CLIENT_SECRET_BASIC or CLIENT_SECRET_POST, and must be omitted when it is NONE.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClientAuthenticationConfigurationInput) -> dict:
    out: dict = {}
    if "client_authentication_method" in value:
        import capo_credentialbroker_control.types.client_authentication_method

        out["clientAuthenticationMethod"] = (
            capo_credentialbroker_control.types.client_authentication_method._serialize_json(
                value["client_authentication_method"]
            )
        )
    out["clientId"] = value["client_id"]
    if "client_secret" in value:
        import capo_credentialbroker_control.types.client_secret_input

        out["clientSecret"] = (
            capo_credentialbroker_control.types.client_secret_input._serialize_json(
                value["client_secret"]
            )
        )
    return out


def _redact_sensitive(value: ClientAuthenticationConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_secret" in value:
        import capo_credentialbroker_control.types.client_secret_input

        out["client_secret"] = (
            capo_credentialbroker_control.types.client_secret_input._redact_sensitive(
                value["client_secret"]
            )
        )
    return out
