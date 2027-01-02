"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#SecretsManagerSecretConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.secrets_manager_secret_kms_id
    import capo_accessanalyzer.types.secrets_manager_secret_policy


class SecretsManagerSecretConfiguration(TypedDict, closed=True):
    kms_key_id: NotRequired[
        "capo_accessanalyzer.types.secrets_manager_secret_kms_id.SecretsManagerSecretKmsId"
    ]
    """<p>The proposed ARN, key ID, or alias of the KMS key.</p>"""
    secret_policy: NotRequired[
        "capo_accessanalyzer.types.secrets_manager_secret_policy.SecretsManagerSecretPolicy"
    ]
    """<p>The proposed resource policy defining who can access or manage the secret.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SecretsManagerSecretConfiguration) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "secret_policy" in value:
        out["secretPolicy"] = value["secret_policy"]
    return out


def _deserialize_json(data: dict) -> SecretsManagerSecretConfiguration:
    out: SecretsManagerSecretConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("secretPolicy") is not None:
        out["secret_policy"] = data["secretPolicy"]
    return out
