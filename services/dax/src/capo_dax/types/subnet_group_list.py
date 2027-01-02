"""Generated from Smithy shape ``com.amazonaws.dax#SubnetGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.subnet_group

SubnetGroupList: TypeAlias = list["capo_dax.types.subnet_group.SubnetGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubnetGroupList:
    import capo_dax.types.subnet_group

    out: SubnetGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dax.types.subnet_group._deserialize_aws_json_1_1(item))
    return out
