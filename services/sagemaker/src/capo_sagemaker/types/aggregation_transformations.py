"""Generated from Smithy shape ``com.amazonaws.sagemaker#AggregationTransformations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.aggregation_transformation_value
    import capo_sagemaker.types.transformation_attribute_name

AggregationTransformations: TypeAlias = dict[
    "capo_sagemaker.types.transformation_attribute_name.TransformationAttributeName",
    "capo_sagemaker.types.aggregation_transformation_value.AggregationTransformationValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: AggregationTransformations) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_sagemaker.types.aggregation_transformation_value

        out[key] = (
            capo_sagemaker.types.aggregation_transformation_value._serialize_aws_json_1_1(
                value
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AggregationTransformations:
    out: AggregationTransformations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sagemaker.types.aggregation_transformation_value

        out[key] = (
            capo_sagemaker.types.aggregation_transformation_value._deserialize_aws_json_1_1(
                value
            )
        )
    return out
