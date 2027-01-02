"""Generated from Smithy shape ``com.amazonaws.kms#EncryptionContextType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.encryption_context_key
    import capo_kms.types.encryption_context_value

EncryptionContextType: TypeAlias = dict[
    "capo_kms.types.encryption_context_key.EncryptionContextKey",
    "capo_kms.types.encryption_context_value.EncryptionContextValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: EncryptionContextType) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> EncryptionContextType:
    out: EncryptionContextType = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
