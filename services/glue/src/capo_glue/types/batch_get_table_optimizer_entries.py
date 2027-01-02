"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetTableOptimizerEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.batch_get_table_optimizer_entry

BatchGetTableOptimizerEntries: TypeAlias = list[
    "capo_glue.types.batch_get_table_optimizer_entry.BatchGetTableOptimizerEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetTableOptimizerEntries) -> list:
    import capo_glue.types.batch_get_table_optimizer_entry

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.batch_get_table_optimizer_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out
