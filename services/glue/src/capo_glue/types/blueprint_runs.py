"""Generated from Smithy shape ``com.amazonaws.glue#BlueprintRuns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.blueprint_run

BlueprintRuns: TypeAlias = list["capo_glue.types.blueprint_run.BlueprintRun"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BlueprintRuns:
    import capo_glue.types.blueprint_run

    out: BlueprintRuns = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.blueprint_run._deserialize_aws_json_1_1(item))
    return out
