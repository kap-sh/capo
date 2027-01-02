"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#TableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.table

TableList: TypeAlias = list["capo_timestream_write.types.table.Table"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TableList:
    import capo_timestream_write.types.table

    out: TableList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_timestream_write.types.table._deserialize_aws_json_1_0(item))
    return out
