"""Generated from Smithy shape ``com.amazonaws.glue#TableOptimizerRuns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.table_optimizer_run

TableOptimizerRuns: TypeAlias = list[
    "capo_glue.types.table_optimizer_run.TableOptimizerRun"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableOptimizerRuns:
    import capo_glue.types.table_optimizer_run

    out: TableOptimizerRuns = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.table_optimizer_run._deserialize_aws_json_1_1(item))
    return out
