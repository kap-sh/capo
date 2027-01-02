"""Generated from Smithy shape ``com.amazonaws.appstream#StackList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.stack

StackList: TypeAlias = list["capo_appstream.types.stack.Stack"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StackList:
    import capo_appstream.types.stack

    out: StackList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.stack._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> StackList:
    import capo_appstream.types.stack

    out: StackList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.stack._deserialize_cbor(item))
    return out
