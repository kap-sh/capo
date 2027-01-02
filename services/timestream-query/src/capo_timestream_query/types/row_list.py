"""Generated from Smithy shape ``com.amazonaws.timestreamquery#RowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.row

RowList: TypeAlias = list["capo_timestream_query.types.row.Row"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RowList:
    import capo_timestream_query.types.row

    out: RowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_timestream_query.types.row._deserialize_aws_json_1_0(item))
    return out
