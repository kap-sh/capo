"""Generated from Smithy shape ``com.amazonaws.textract#KmsEncryptionContext``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.encryption_context_key
    import capo_textract.types.encryption_context_value

KmsEncryptionContext: TypeAlias = dict[
    "capo_textract.types.encryption_context_key.EncryptionContextKey",
    "capo_textract.types.encryption_context_value.EncryptionContextValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: KmsEncryptionContext) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> KmsEncryptionContext:
    out: KmsEncryptionContext = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: KmsEncryptionContext) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_cbor(data: dict) -> KmsEncryptionContext:
    out: KmsEncryptionContext = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
