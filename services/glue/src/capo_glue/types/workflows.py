"""Generated from Smithy shape ``com.amazonaws.glue#Workflows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.workflow

Workflows: TypeAlias = list["capo_glue.types.workflow.Workflow"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Workflows:
    import capo_glue.types.workflow

    out: Workflows = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.workflow._deserialize_aws_json_1_1(item))
    return out
