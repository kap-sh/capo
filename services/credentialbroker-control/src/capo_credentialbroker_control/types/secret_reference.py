"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#SecretReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.secret_id
    import capo_credentialbroker_control.types.secret_json_key


class SecretReference(TypedDict, closed=True):
    secret_id: "capo_credentialbroker_control.types.secret_id.SecretId"
    """<p>Name or Amazon Resource Name of a secret in AWS Secrets Manager that you own. The secret must be in the same Region as the resource that references it, and its resource policy must allow this service to read it.</p>"""
    json_key: "capo_credentialbroker_control.types.secret_json_key.SecretJsonKey"
    """<p>Key to read from the secret's JSON payload. The secret value must be a JSON object, and this key must be present in it; the value stored under the key is used as the credential.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SecretReference) -> dict:
    out: dict = {}
    out["secretId"] = value["secret_id"]
    out["jsonKey"] = value["json_key"]
    return out
