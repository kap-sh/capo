"""Generated from Smithy shape ``com.amazonaws.sagemaker#RealtimeInferenceInstanceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.production_variant_instance_type

RealtimeInferenceInstanceTypes: TypeAlias = list[
    "capo_sagemaker.types.production_variant_instance_type.ProductionVariantInstanceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RealtimeInferenceInstanceTypes) -> list:
    import capo_sagemaker.types.production_variant_instance_type

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.production_variant_instance_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RealtimeInferenceInstanceTypes:
    import capo_sagemaker.types.production_variant_instance_type

    out: RealtimeInferenceInstanceTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.production_variant_instance_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
