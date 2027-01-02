"""Generated from Smithy shape ``com.amazonaws.glue#OrchestrationStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.generic_string

OrchestrationStringList: TypeAlias = list[
    "capo_glue.types.generic_string.GenericString"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrchestrationStringList:
    return [item for item in data if item is not None]
