"""Generated from Smithy shape ``com.amazonaws.memorydb#ParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.parameter

ParametersList: TypeAlias = list["capo_memorydb.types.parameter.Parameter"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParametersList:
    import capo_memorydb.types.parameter

    out: ParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.parameter._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ParametersList:
    import capo_memorydb.types.parameter

    out: ParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.parameter._deserialize_cbor(item))
    return out
