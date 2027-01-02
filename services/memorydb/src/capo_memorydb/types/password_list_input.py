"""Generated from Smithy shape ``com.amazonaws.memorydb#PasswordListInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.string

PasswordListInput: TypeAlias = list["capo_memorydb.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PasswordListInput) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PasswordListInput) -> list:
    return list(value)
