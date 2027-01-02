"""Generated from Smithy shape ``com.amazonaws.glue#Records``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.record

Records: TypeAlias = list["capo_glue.types.record.Record"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Records:
    return [item for item in data if item is not None]
