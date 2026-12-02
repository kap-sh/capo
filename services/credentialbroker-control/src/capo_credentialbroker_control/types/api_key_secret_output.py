"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ApiKeySecretOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.secret_arn
    import capo_credentialbroker_control.types.secret_json_key
    import capo_credentialbroker_control.types.secret_source


class ApiKeySecretOutput(TypedDict, closed=True):
    api_key_secret_arn: "capo_credentialbroker_control.types.secret_arn.SecretArn"
    """<p>The Amazon Resource Name (ARN) of the AWS Secrets Manager secret holding the API key. Returned instead of the key itself, so reads never expose the value.</p>"""
    api_key_secret_source: (
        "capo_credentialbroker_control.types.secret_source.SecretSource"
    )
    """<p>Whether the secret holding the API key is one the service created and owns (MANAGED), or one you own in AWS Secrets Manager that the service reads (EXTERNAL).</p>"""
    api_key_secret_json_key: NotRequired[
        "capo_credentialbroker_control.types.secret_json_key.SecretJsonKey"
    ]
    """<p>The key read from the secret's JSON payload to obtain the API key. Present only when the secret is one you own and holds a JSON object.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiKeySecretOutput) -> dict:
    out: dict = {}
    out["apiKeySecretArn"] = value["api_key_secret_arn"]
    import capo_credentialbroker_control.types.secret_source

    out["apiKeySecretSource"] = (
        capo_credentialbroker_control.types.secret_source.serialize_json(
            value["api_key_secret_source"]
        )
    )
    if "api_key_secret_json_key" in value:
        out["apiKeySecretJsonKey"] = value["api_key_secret_json_key"]
    return out


def deserialize_json(data: dict) -> ApiKeySecretOutput:
    out: ApiKeySecretOutput = {}  # type: ignore[typeddict-item]
    if data.get("apiKeySecretArn") is not None:
        out["api_key_secret_arn"] = data["apiKeySecretArn"]
    else:
        out["api_key_secret_arn"] = ""
    if data.get("apiKeySecretSource") is not None:
        import capo_credentialbroker_control.types.secret_source

        out["api_key_secret_source"] = (
            capo_credentialbroker_control.types.secret_source.deserialize_json(
                data["apiKeySecretSource"]
            )
        )
    else:
        import typing

        out["api_key_secret_source"] = typing.cast(
            "capo_credentialbroker_control.types.secret_source.SecretSource", ""
        )
    if data.get("apiKeySecretJsonKey") is not None:
        out["api_key_secret_json_key"] = data["apiKeySecretJsonKey"]
    return out
