"""Generated from Smithy shape ``com.amazonaws.glue#WorkflowNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

WorkflowNames: TypeAlias = list["capo_glue.types.name_string.NameString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkflowNames) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> WorkflowNames:
    return [item for item in data if item is not None]
