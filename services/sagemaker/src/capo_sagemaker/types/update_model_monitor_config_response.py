"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateModelMonitorConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_arn
    import capo_sagemaker.types.model_monitor_config_status
    import capo_sagemaker.types.model_monitor_config_version


class UpdateModelMonitorConfigResponse(TypedDict, closed=True):
    model_monitor_config_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_arn.ModelMonitorConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model monitor configuration.</p>"""
    version: NotRequired[
        "capo_sagemaker.types.model_monitor_config_version.ModelMonitorConfigVersion"
    ]
    """<p>The version of the model monitor configuration after the update is applied.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.model_monitor_config_status.ModelMonitorConfigStatus"
    ]
    """<p>The status of the model monitor configuration after the update is applied: <code>Active</code> if the configuration is enabled, or <code>Inactive</code> if it's disabled. Use this field to confirm that a pause or resume took effect.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateModelMonitorConfigResponse) -> dict:
    out: dict = {}
    if "model_monitor_config_arn" in value:
        out["ModelMonitorConfigArn"] = value["model_monitor_config_arn"]
    if "version" in value:
        out["Version"] = value["version"]
    if "status" in value:
        import capo_sagemaker.types.model_monitor_config_status

        out["Status"] = (
            capo_sagemaker.types.model_monitor_config_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateModelMonitorConfigResponse:
    out: UpdateModelMonitorConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigArn") is not None:
        out["model_monitor_config_arn"] = data["ModelMonitorConfigArn"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.model_monitor_config_status

        out["status"] = (
            capo_sagemaker.types.model_monitor_config_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
