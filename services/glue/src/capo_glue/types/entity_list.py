"""Generated from Smithy shape ``com.amazonaws.glue#EntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.entity

EntityList: TypeAlias = list["capo_glue.types.entity.Entity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntityList:
    import capo_glue.types.entity

    out: EntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.entity._deserialize_aws_json_1_1(item))
    return out
