"""Generated from Smithy shape ``com.amazonaws.glue#TableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.table

TableList: TypeAlias = list["capo_glue.types.table.Table"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableList:
    import capo_glue.types.table

    out: TableList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.table._deserialize_aws_json_1_1(item))
    return out
