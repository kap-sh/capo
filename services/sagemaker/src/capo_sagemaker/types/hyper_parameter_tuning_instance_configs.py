"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterTuningInstanceConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.hyper_parameter_tuning_instance_config

HyperParameterTuningInstanceConfigs: TypeAlias = list[
    "capo_sagemaker.types.hyper_parameter_tuning_instance_config.HyperParameterTuningInstanceConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HyperParameterTuningInstanceConfigs) -> list:
    import capo_sagemaker.types.hyper_parameter_tuning_instance_config

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.hyper_parameter_tuning_instance_config._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> HyperParameterTuningInstanceConfigs:
    import capo_sagemaker.types.hyper_parameter_tuning_instance_config

    out: HyperParameterTuningInstanceConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.hyper_parameter_tuning_instance_config._deserialize_aws_json_1_1(
                item
            )
        )
    return out
