"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_target_name
    import capo_sagemaker.types.model_monitor_target_type


class ModelMonitorTarget(TypedDict, closed=True):
    target_type: NotRequired[
        "capo_sagemaker.types.model_monitor_target_type.ModelMonitorTargetType"
    ]
    """<p>The type of the target.</p>"""
    target_name: NotRequired[
        "capo_sagemaker.types.model_monitor_target_name.ModelMonitorTargetName"
    ]
    """<p>The name of the target: the endpoint name or the Amazon Bedrock model ID, depending on <code>TargetType</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelMonitorTarget) -> dict:
    out: dict = {}
    if "target_type" in value:
        import capo_sagemaker.types.model_monitor_target_type

        out["TargetType"] = (
            capo_sagemaker.types.model_monitor_target_type.serialize_aws_json_1_1(
                value["target_type"]
            )
        )
    if "target_name" in value:
        out["TargetName"] = value["target_name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ModelMonitorTarget:
    out: ModelMonitorTarget = {}  # type: ignore[typeddict-item]
    if data.get("TargetType") is not None:
        import capo_sagemaker.types.model_monitor_target_type

        out["target_type"] = (
            capo_sagemaker.types.model_monitor_target_type.deserialize_aws_json_1_1(
                data["TargetType"]
            )
        )
    if data.get("TargetName") is not None:
        out["target_name"] = data["TargetName"]
    return out
