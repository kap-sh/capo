"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CapacityUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.auto_scaling_update
    import capo_kafkaconnect.types.provisioned_capacity_update


class CapacityUpdate(TypedDict, closed=True):
    auto_scaling: NotRequired[
        "capo_kafkaconnect.types.auto_scaling_update.AutoScalingUpdate"
    ]
    """<p>The target auto scaling setting.</p>"""
    provisioned_capacity: NotRequired[
        "capo_kafkaconnect.types.provisioned_capacity_update.ProvisionedCapacityUpdate"
    ]
    """<p>The target settings for provisioned capacity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CapacityUpdate) -> dict:
    out: dict = {}
    if "auto_scaling" in value:
        import capo_kafkaconnect.types.auto_scaling_update

        out["autoScaling"] = (
            capo_kafkaconnect.types.auto_scaling_update._serialize_json(
                value["auto_scaling"]
            )
        )
    if "provisioned_capacity" in value:
        import capo_kafkaconnect.types.provisioned_capacity_update

        out["provisionedCapacity"] = (
            capo_kafkaconnect.types.provisioned_capacity_update._serialize_json(
                value["provisioned_capacity"]
            )
        )
    return out
