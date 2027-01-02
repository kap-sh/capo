"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorTargetType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of target that a model monitor configuration is attached to. A configuration that you create with <code>MonitoringSource.SageMakerEndpoint</code> is listed under <code>SageMakerEndpoint</code>, and a configuration that you create with <code>MonitoringSource.BedrockModel</code> is listed under <code>BedrockModel</code>.</p>"""
ModelMonitorTargetType: TypeAlias = Literal[
    "SageMakerEndpoint",
    "BedrockModel",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMonitorTargetType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ModelMonitorTargetType:
    return cast(ModelMonitorTargetType, data)
