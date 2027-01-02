"""Generated from Smithy shape ``com.amazonaws.glue#FieldsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.field

FieldsList: TypeAlias = list["capo_glue.types.field.Field"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FieldsList:
    import capo_glue.types.field

    out: FieldsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.field._deserialize_aws_json_1_1(item))
    return out
