"""Generated from Smithy shape ``com.amazonaws.memorydb#UserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.user

UserList: TypeAlias = list["capo_memorydb.types.user.User"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserList:
    import capo_memorydb.types.user

    out: UserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.user._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UserList:
    import capo_memorydb.types.user

    out: UserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.user._deserialize_cbor(item))
    return out
