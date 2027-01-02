"""Generated from Smithy shape ``com.amazonaws.datapipeline#validationMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.validation_message

validationMessages: TypeAlias = list[
    "capo_data_pipeline.types.validation_message.validationMessage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> validationMessages:
    return [item for item in data if item is not None]
