"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ColumnInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.column_info

ColumnInfoList: TypeAlias = list["capo_timestream_query.types.column_info.ColumnInfo"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ColumnInfoList:
    import capo_timestream_query.types.column_info

    out: ColumnInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_query.types.column_info._deserialize_aws_json_1_0(item)
        )
    return out
