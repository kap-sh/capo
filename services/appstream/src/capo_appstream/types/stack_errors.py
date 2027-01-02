"""Generated from Smithy shape ``com.amazonaws.appstream#StackErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.stack_error

StackErrors: TypeAlias = list["capo_appstream.types.stack_error.StackError"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StackErrors:
    import capo_appstream.types.stack_error

    out: StackErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.stack_error._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> StackErrors:
    import capo_appstream.types.stack_error

    out: StackErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.stack_error._deserialize_cbor(item))
    return out
