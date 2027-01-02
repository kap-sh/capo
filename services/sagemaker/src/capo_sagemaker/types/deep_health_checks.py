"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeepHealthChecks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.deep_health_check_type

DeepHealthChecks: TypeAlias = list[
    "capo_sagemaker.types.deep_health_check_type.DeepHealthCheckType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeepHealthChecks) -> list:
    import capo_sagemaker.types.deep_health_check_type

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.deep_health_check_type._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DeepHealthChecks:
    import capo_sagemaker.types.deep_health_check_type

    out: DeepHealthChecks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.deep_health_check_type._deserialize_aws_json_1_1(item)
        )
    return out
