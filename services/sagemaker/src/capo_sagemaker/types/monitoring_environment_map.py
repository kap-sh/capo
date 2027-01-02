"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringEnvironmentMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.processing_environment_key
    import capo_sagemaker.types.processing_environment_value

MonitoringEnvironmentMap: TypeAlias = dict[
    "capo_sagemaker.types.processing_environment_key.ProcessingEnvironmentKey",
    "capo_sagemaker.types.processing_environment_value.ProcessingEnvironmentValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: MonitoringEnvironmentMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> MonitoringEnvironmentMap:
    out: MonitoringEnvironmentMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
