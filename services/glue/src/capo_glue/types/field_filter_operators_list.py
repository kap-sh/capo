"""Generated from Smithy shape ``com.amazonaws.glue#FieldFilterOperatorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.field_filter_operator

FieldFilterOperatorsList: TypeAlias = list[
    "capo_glue.types.field_filter_operator.FieldFilterOperator"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FieldFilterOperatorsList:
    import capo_glue.types.field_filter_operator

    out: FieldFilterOperatorsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.field_filter_operator._deserialize_aws_json_1_1(item)
        )
    return out
