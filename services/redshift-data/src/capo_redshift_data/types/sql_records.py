"""Generated from Smithy shape ``com.amazonaws.redshiftdata#SqlRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.field_list

SqlRecords: TypeAlias = list["capo_redshift_data.types.field_list.FieldList"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SqlRecords:
    import capo_redshift_data.types.field_list

    out: SqlRecords = []
    for item in data:
        if item is None:
            continue
        out.append(capo_redshift_data.types.field_list._deserialize_aws_json_1_1(item))
    return out
