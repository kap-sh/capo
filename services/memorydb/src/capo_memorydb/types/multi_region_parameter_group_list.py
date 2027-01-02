"""Generated from Smithy shape ``com.amazonaws.memorydb#MultiRegionParameterGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.multi_region_parameter_group

MultiRegionParameterGroupList: TypeAlias = list[
    "capo_memorydb.types.multi_region_parameter_group.MultiRegionParameterGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MultiRegionParameterGroupList:
    import capo_memorydb.types.multi_region_parameter_group

    out: MultiRegionParameterGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.multi_region_parameter_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MultiRegionParameterGroupList:
    import capo_memorydb.types.multi_region_parameter_group

    out: MultiRegionParameterGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.multi_region_parameter_group._deserialize_cbor(item)
        )
    return out
