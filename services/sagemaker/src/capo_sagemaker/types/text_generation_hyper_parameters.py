"""Generated from Smithy shape ``com.amazonaws.sagemaker#TextGenerationHyperParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.text_generation_hyper_parameter_key
    import capo_sagemaker.types.text_generation_hyper_parameter_value

TextGenerationHyperParameters: TypeAlias = dict[
    "capo_sagemaker.types.text_generation_hyper_parameter_key.TextGenerationHyperParameterKey",
    "capo_sagemaker.types.text_generation_hyper_parameter_value.TextGenerationHyperParameterValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: TextGenerationHyperParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> TextGenerationHyperParameters:
    out: TextGenerationHyperParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
