"""Generated from Smithy shape ``com.amazonaws.memorydb#UserNameListInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.user_name

UserNameListInput: TypeAlias = list["capo_memorydb.types.user_name.UserName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UserNameListInput) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UserNameListInput) -> list:
    return list(value)
