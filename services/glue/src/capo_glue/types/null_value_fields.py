"""Generated from Smithy shape ``com.amazonaws.glue#NullValueFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.null_value_field

NullValueFields: TypeAlias = list["capo_glue.types.null_value_field.NullValueField"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NullValueFields) -> list:
    import capo_glue.types.null_value_field

    out: list = []
    for item in value:
        out.append(capo_glue.types.null_value_field._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> NullValueFields:
    import capo_glue.types.null_value_field

    out: NullValueFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.null_value_field._deserialize_aws_json_1_1(item))
    return out
