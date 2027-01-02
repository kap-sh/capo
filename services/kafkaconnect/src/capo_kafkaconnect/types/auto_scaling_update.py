"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#AutoScalingUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__integer
    import capo_kafkaconnect.types.__integer_min1_max8
    import capo_kafkaconnect.types.scale_in_policy_update
    import capo_kafkaconnect.types.scale_out_policy_update


class AutoScalingUpdate(TypedDict, closed=True):
    max_worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The target maximum number of workers allocated to the connector.</p>"""
    mcu_count: "capo_kafkaconnect.types.__integer_min1_max8.__integerMin1Max8"
    """<p>The target number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8.</p>"""
    min_worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The target minimum number of workers allocated to the connector.</p>"""
    scale_in_policy: (
        "capo_kafkaconnect.types.scale_in_policy_update.ScaleInPolicyUpdate"
    )
    """<p>The target scale-in policy for the connector.</p>"""
    scale_out_policy: (
        "capo_kafkaconnect.types.scale_out_policy_update.ScaleOutPolicyUpdate"
    )
    """<p>The target scale-out policy for the connector.</p>"""
    max_autoscaling_task_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The maximum number of tasks allocated to the connector during autoscaling operations. Must be at least equal to maxWorkerCount.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutoScalingUpdate) -> dict:
    out: dict = {}
    out["maxWorkerCount"] = value.get("max_worker_count", 0)
    out["mcuCount"] = value.get("mcu_count", 0)
    out["minWorkerCount"] = value.get("min_worker_count", 0)
    import capo_kafkaconnect.types.scale_in_policy_update

    out["scaleInPolicy"] = (
        capo_kafkaconnect.types.scale_in_policy_update._serialize_json(
            value["scale_in_policy"]
        )
    )
    import capo_kafkaconnect.types.scale_out_policy_update

    out["scaleOutPolicy"] = (
        capo_kafkaconnect.types.scale_out_policy_update._serialize_json(
            value["scale_out_policy"]
        )
    )
    out["maxAutoscalingTaskCount"] = value.get("max_autoscaling_task_count", 0)
    return out
