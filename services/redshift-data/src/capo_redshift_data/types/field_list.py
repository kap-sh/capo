"""Generated from Smithy shape ``com.amazonaws.redshiftdata#FieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.field

FieldList: TypeAlias = list["capo_redshift_data.types.field.Field"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FieldList:
    import capo_redshift_data.types.field

    out: FieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_redshift_data.types.field._deserialize_aws_json_1_1(item))
    return out
