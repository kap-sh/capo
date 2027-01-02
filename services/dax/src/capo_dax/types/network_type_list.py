"""Generated from Smithy shape ``com.amazonaws.dax#NetworkTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.network_type

NetworkTypeList: TypeAlias = list["capo_dax.types.network_type.NetworkType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NetworkTypeList:
    import capo_dax.types.network_type

    out: NetworkTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dax.types.network_type._deserialize_aws_json_1_1(item))
    return out
