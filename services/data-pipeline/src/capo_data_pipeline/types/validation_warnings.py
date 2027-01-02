"""Generated from Smithy shape ``com.amazonaws.datapipeline#ValidationWarnings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.validation_warning

ValidationWarnings: TypeAlias = list[
    "capo_data_pipeline.types.validation_warning.ValidationWarning"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ValidationWarnings:
    import capo_data_pipeline.types.validation_warning

    out: ValidationWarnings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_data_pipeline.types.validation_warning._deserialize_aws_json_1_1(item)
        )
    return out
