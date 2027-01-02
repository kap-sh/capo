"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLInferenceContainerDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_container_definitions
    import capo_sagemaker.types.auto_ml_processing_unit

AutoMLInferenceContainerDefinitions: TypeAlias = dict[
    "capo_sagemaker.types.auto_ml_processing_unit.AutoMLProcessingUnit",
    "capo_sagemaker.types.auto_ml_container_definitions.AutoMLContainerDefinitions",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoMLInferenceContainerDefinitions:
    out: AutoMLInferenceContainerDefinitions = {}
    for key, value in data.items():
        import capo_sagemaker.types.auto_ml_processing_unit

        if value is None:
            continue
        import capo_sagemaker.types.auto_ml_container_definitions

        out[
            capo_sagemaker.types.auto_ml_processing_unit._deserialize_aws_json_1_1(key)
        ] = capo_sagemaker.types.auto_ml_container_definitions._deserialize_aws_json_1_1(
            value
        )
    return out
