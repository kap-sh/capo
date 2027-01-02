"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#AutoScalingDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__integer
    import capo_kafkaconnect.types.scale_in_policy_description
    import capo_kafkaconnect.types.scale_out_policy_description


class AutoScalingDescription(TypedDict, closed=True):
    max_worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The maximum number of workers allocated to the connector.</p>"""
    mcu_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8.</p>"""
    min_worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The minimum number of workers allocated to the connector.</p>"""
    scale_in_policy: NotRequired[
        "capo_kafkaconnect.types.scale_in_policy_description.ScaleInPolicyDescription"
    ]
    """<p>The scale-in policy for the connector.</p>"""
    scale_out_policy: NotRequired[
        "capo_kafkaconnect.types.scale_out_policy_description.ScaleOutPolicyDescription"
    ]
    """<p>The scale-out policy for the connector.</p>"""
    max_autoscaling_task_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The maximum number of tasks allocated to the connector during autoscaling operations. Must be at least equal to maxWorkerCount.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoScalingDescription:
    out: AutoScalingDescription = {}  # type: ignore[typeddict-item]
    if data.get("maxWorkerCount") is not None:
        out["max_worker_count"] = data["maxWorkerCount"]
    else:
        out["max_worker_count"] = 0
    if data.get("mcuCount") is not None:
        out["mcu_count"] = data["mcuCount"]
    else:
        out["mcu_count"] = 0
    if data.get("minWorkerCount") is not None:
        out["min_worker_count"] = data["minWorkerCount"]
    else:
        out["min_worker_count"] = 0
    if data.get("scaleInPolicy") is not None:
        import capo_kafkaconnect.types.scale_in_policy_description

        out["scale_in_policy"] = (
            capo_kafkaconnect.types.scale_in_policy_description._deserialize_json(
                data["scaleInPolicy"]
            )
        )
    if data.get("scaleOutPolicy") is not None:
        import capo_kafkaconnect.types.scale_out_policy_description

        out["scale_out_policy"] = (
            capo_kafkaconnect.types.scale_out_policy_description._deserialize_json(
                data["scaleOutPolicy"]
            )
        )
    if data.get("maxAutoscalingTaskCount") is not None:
        out["max_autoscaling_task_count"] = data["maxAutoscalingTaskCount"]
    else:
        out["max_autoscaling_task_count"] = 0
    return out
