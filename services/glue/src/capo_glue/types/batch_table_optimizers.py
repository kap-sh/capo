"""Generated from Smithy shape ``com.amazonaws.glue#BatchTableOptimizers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.batch_table_optimizer

BatchTableOptimizers: TypeAlias = list[
    "capo_glue.types.batch_table_optimizer.BatchTableOptimizer"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchTableOptimizers:
    import capo_glue.types.batch_table_optimizer

    out: BatchTableOptimizers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.batch_table_optimizer._deserialize_aws_json_1_1(item)
        )
    return out
