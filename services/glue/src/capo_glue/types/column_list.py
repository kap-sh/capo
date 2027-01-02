"""Generated from Smithy shape ``com.amazonaws.glue#ColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.column

ColumnList: TypeAlias = list["capo_glue.types.column.Column"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ColumnList) -> list:
    import capo_glue.types.column

    out: list = []
    for item in value:
        out.append(capo_glue.types.column._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ColumnList:
    import capo_glue.types.column

    out: ColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.column._deserialize_aws_json_1_1(item))
    return out
