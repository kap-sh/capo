"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLInputDataConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_channel

AutoMLInputDataConfig: TypeAlias = list[
    "capo_sagemaker.types.auto_ml_channel.AutoMLChannel"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoMLInputDataConfig) -> list:
    import capo_sagemaker.types.auto_ml_channel

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.auto_ml_channel._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> AutoMLInputDataConfig:
    import capo_sagemaker.types.auto_ml_channel

    out: AutoMLInputDataConfig = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.auto_ml_channel._deserialize_aws_json_1_1(item))
    return out
