"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.hyper_parameter_specification

HyperParameterSpecifications: TypeAlias = list[
    "capo_sagemaker.types.hyper_parameter_specification.HyperParameterSpecification"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HyperParameterSpecifications) -> list:
    import capo_sagemaker.types.hyper_parameter_specification

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.hyper_parameter_specification._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> HyperParameterSpecifications:
    import capo_sagemaker.types.hyper_parameter_specification

    out: HyperParameterSpecifications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.hyper_parameter_specification._deserialize_aws_json_1_1(
                item
            )
        )
    return out
