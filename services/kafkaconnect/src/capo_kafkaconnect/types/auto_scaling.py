"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#AutoScaling``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__integer
    import capo_kafkaconnect.types.__integer_min1_max8
    import capo_kafkaconnect.types.scale_in_policy
    import capo_kafkaconnect.types.scale_out_policy


class AutoScaling(TypedDict, closed=True):
    max_worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The maximum number of workers allocated to the connector.</p>"""
    mcu_count: "capo_kafkaconnect.types.__integer_min1_max8.__integerMin1Max8"
    """<p>The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8.</p>"""
    min_worker_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The minimum number of workers allocated to the connector.</p>"""
    scale_in_policy: NotRequired[
        "capo_kafkaconnect.types.scale_in_policy.ScaleInPolicy"
    ]
    """<p>The scale-in policy for the connector.</p>"""
    scale_out_policy: NotRequired[
        "capo_kafkaconnect.types.scale_out_policy.ScaleOutPolicy"
    ]
    """<p>The scale-out policy for the connector.</p>"""
    max_autoscaling_task_count: "capo_kafkaconnect.types.__integer.__integer"
    """<p>The maximum number of tasks allocated to the connector during autoscaling operations. Must be at least equal to maxWorkerCount.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutoScaling) -> dict:
    out: dict = {}
    out["maxWorkerCount"] = value.get("max_worker_count", 0)
    out["mcuCount"] = value.get("mcu_count", 0)
    out["minWorkerCount"] = value.get("min_worker_count", 0)
    if "scale_in_policy" in value:
        import capo_kafkaconnect.types.scale_in_policy

        out["scaleInPolicy"] = capo_kafkaconnect.types.scale_in_policy._serialize_json(
            value["scale_in_policy"]
        )
    if "scale_out_policy" in value:
        import capo_kafkaconnect.types.scale_out_policy

        out["scaleOutPolicy"] = (
            capo_kafkaconnect.types.scale_out_policy._serialize_json(
                value["scale_out_policy"]
            )
        )
    out["maxAutoscalingTaskCount"] = value.get("max_autoscaling_task_count", 0)
    return out
