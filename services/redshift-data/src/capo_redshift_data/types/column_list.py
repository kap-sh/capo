"""Generated from Smithy shape ``com.amazonaws.redshiftdata#ColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.column_metadata

ColumnList: TypeAlias = list["capo_redshift_data.types.column_metadata.ColumnMetadata"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ColumnList:
    import capo_redshift_data.types.column_metadata

    out: ColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_data.types.column_metadata._deserialize_aws_json_1_1(item)
        )
    return out
