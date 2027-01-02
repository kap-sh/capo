"""Generated from Smithy shape ``com.amazonaws.glue#FilterExpressions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.filter_expression

FilterExpressions: TypeAlias = list[
    "capo_glue.types.filter_expression.FilterExpression"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterExpressions) -> list:
    import capo_glue.types.filter_expression

    out: list = []
    for item in value:
        out.append(capo_glue.types.filter_expression._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> FilterExpressions:
    import capo_glue.types.filter_expression

    out: FilterExpressions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.filter_expression._deserialize_aws_json_1_1(item))
    return out
