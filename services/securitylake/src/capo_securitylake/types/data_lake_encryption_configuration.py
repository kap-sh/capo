"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeEncryptionConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class DataLakeEncryptionConfiguration(TypedDict, closed=True):
    kms_key_id: NotRequired["str"]
    """<p>The identifier of KMS encryption key used by Amazon Security Lake to encrypt the Security Lake object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataLakeEncryptionConfiguration) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    return out


def _deserialize_json(data: dict) -> DataLakeEncryptionConfiguration:
    out: DataLakeEncryptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    return out
