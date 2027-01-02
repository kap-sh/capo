"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetTableOptimizerErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.batch_get_table_optimizer_error

BatchGetTableOptimizerErrors: TypeAlias = list[
    "capo_glue.types.batch_get_table_optimizer_error.BatchGetTableOptimizerError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchGetTableOptimizerErrors:
    import capo_glue.types.batch_get_table_optimizer_error

    out: BatchGetTableOptimizerErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.batch_get_table_optimizer_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
