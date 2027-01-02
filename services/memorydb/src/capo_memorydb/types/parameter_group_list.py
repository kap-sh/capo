"""Generated from Smithy shape ``com.amazonaws.memorydb#ParameterGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.parameter_group

ParameterGroupList: TypeAlias = list[
    "capo_memorydb.types.parameter_group.ParameterGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParameterGroupList:
    import capo_memorydb.types.parameter_group

    out: ParameterGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.parameter_group._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ParameterGroupList:
    import capo_memorydb.types.parameter_group

    out: ParameterGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.parameter_group._deserialize_cbor(item))
    return out
