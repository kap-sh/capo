"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ClientAuthenticationConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_method
    import capo_credentialbroker_control.types.client_id
    import capo_credentialbroker_control.types.client_secret_source
    import capo_credentialbroker_control.types.secret_arn
    import capo_credentialbroker_control.types.secret_json_key


class ClientAuthenticationConfigurationOutput(TypedDict, closed=True):
    client_authentication_method: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_method.ClientAuthenticationMethod"
    ]
    """<p>How a credential provider authenticates itself to its authorization server on token requests. The authorization server decides which methods it accepts, so choose the one it is configured for.</p>"""
    client_id: NotRequired["capo_credentialbroker_control.types.client_id.ClientId"]
    """<p>OAuth client identifier registered with the authorization server.</p>"""
    client_secret_arn: NotRequired[
        "capo_credentialbroker_control.types.secret_arn.SecretArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the AWS Secrets Manager secret holding the client secret. Present when clientAuthenticationMethod is CLIENT_SECRET_BASIC or CLIENT_SECRET_POST; absent for a public client authenticating with NONE.</p>"""
    client_secret_json_key: NotRequired[
        "capo_credentialbroker_control.types.secret_json_key.SecretJsonKey"
    ]
    """<p>Key to read from the secret's JSON payload. The secret value must be a JSON object, and this key must be present in it; the value stored under the key is used as the credential.</p>"""
    client_secret_source: NotRequired[
        "capo_credentialbroker_control.types.client_secret_source.ClientSecretSource"
    ]
    """<p>Whether the client secret is held in a secret the service owns or in one you own.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ClientAuthenticationConfigurationOutput) -> dict:
    out: dict = {}
    if "client_authentication_method" in value:
        import capo_credentialbroker_control.types.client_authentication_method

        out["clientAuthenticationMethod"] = (
            capo_credentialbroker_control.types.client_authentication_method.serialize_json(
                value["client_authentication_method"]
            )
        )
    if "client_id" in value:
        out["clientId"] = value["client_id"]
    if "client_secret_arn" in value:
        out["clientSecretArn"] = value["client_secret_arn"]
    if "client_secret_json_key" in value:
        out["clientSecretJsonKey"] = value["client_secret_json_key"]
    if "client_secret_source" in value:
        import capo_credentialbroker_control.types.client_secret_source

        out["clientSecretSource"] = (
            capo_credentialbroker_control.types.client_secret_source.serialize_json(
                value["client_secret_source"]
            )
        )
    return out


def deserialize_json(data: dict) -> ClientAuthenticationConfigurationOutput:
    out: ClientAuthenticationConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("clientAuthenticationMethod") is not None:
        import capo_credentialbroker_control.types.client_authentication_method

        out["client_authentication_method"] = (
            capo_credentialbroker_control.types.client_authentication_method.deserialize_json(
                data["clientAuthenticationMethod"]
            )
        )
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    if data.get("clientSecretArn") is not None:
        out["client_secret_arn"] = data["clientSecretArn"]
    if data.get("clientSecretJsonKey") is not None:
        out["client_secret_json_key"] = data["clientSecretJsonKey"]
    if data.get("clientSecretSource") is not None:
        import capo_credentialbroker_control.types.client_secret_source

        out["client_secret_source"] = (
            capo_credentialbroker_control.types.client_secret_source.deserialize_json(
                data["clientSecretSource"]
            )
        )
    return out
