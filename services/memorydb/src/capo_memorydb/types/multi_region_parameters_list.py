"""Generated from Smithy shape ``com.amazonaws.memorydb#MultiRegionParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.multi_region_parameter

MultiRegionParametersList: TypeAlias = list[
    "capo_memorydb.types.multi_region_parameter.MultiRegionParameter"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MultiRegionParametersList:
    import capo_memorydb.types.multi_region_parameter

    out: MultiRegionParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.multi_region_parameter._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MultiRegionParametersList:
    import capo_memorydb.types.multi_region_parameter

    out: MultiRegionParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.multi_region_parameter._deserialize_cbor(item))
    return out
