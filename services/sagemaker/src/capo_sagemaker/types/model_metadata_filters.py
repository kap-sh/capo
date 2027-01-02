"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMetadataFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_metadata_filter

ModelMetadataFilters: TypeAlias = list[
    "capo_sagemaker.types.model_metadata_filter.ModelMetadataFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMetadataFilters) -> list:
    import capo_sagemaker.types.model_metadata_filter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.model_metadata_filter._serialize_aws_json_1_1(item)
        )
    return out
