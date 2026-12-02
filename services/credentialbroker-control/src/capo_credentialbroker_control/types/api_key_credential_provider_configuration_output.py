"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ApiKeyCredentialProviderConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.api_key_secret_output


class ApiKeyCredentialProviderConfigurationOutput(TypedDict, closed=True):
    api_key_secret_output: NotRequired[
        "capo_credentialbroker_control.types.api_key_secret_output.ApiKeySecretOutput"
    ]
    """<p>Secret pointer and source; never the API key value.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiKeyCredentialProviderConfigurationOutput) -> dict:
    out: dict = {}
    if "api_key_secret_output" in value:
        import capo_credentialbroker_control.types.api_key_secret_output

        out["apiKeySecretOutput"] = (
            capo_credentialbroker_control.types.api_key_secret_output.serialize_json(
                value["api_key_secret_output"]
            )
        )
    return out


def deserialize_json(data: dict) -> ApiKeyCredentialProviderConfigurationOutput:
    out: ApiKeyCredentialProviderConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("apiKeySecretOutput") is not None:
        import capo_credentialbroker_control.types.api_key_secret_output

        out["api_key_secret_output"] = (
            capo_credentialbroker_control.types.api_key_secret_output.deserialize_json(
                data["apiKeySecretOutput"]
            )
        )
    return out
