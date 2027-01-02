"""Generated from Smithy shape ``com.amazonaws.dax#SubnetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.subnet

SubnetList: TypeAlias = list["capo_dax.types.subnet.Subnet"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubnetList:
    import capo_dax.types.subnet

    out: SubnetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dax.types.subnet._deserialize_aws_json_1_1(item))
    return out
