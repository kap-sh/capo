"""Generated from Smithy shape ``com.amazonaws.timestreamquery#SelectColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.select_column

SelectColumnList: TypeAlias = list[
    "capo_timestream_query.types.select_column.SelectColumn"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SelectColumnList:
    import capo_timestream_query.types.select_column

    out: SelectColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_query.types.select_column._deserialize_aws_json_1_0(item)
        )
    return out
