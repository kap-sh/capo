"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#Capacity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.auto_scaling
    import capo_kafkaconnect.types.provisioned_capacity


class Capacity(TypedDict, closed=True):
    auto_scaling: NotRequired["capo_kafkaconnect.types.auto_scaling.AutoScaling"]
    """<p>Information about the auto scaling parameters for the connector.</p>"""
    provisioned_capacity: NotRequired[
        "capo_kafkaconnect.types.provisioned_capacity.ProvisionedCapacity"
    ]
    """<p>Details about a fixed capacity allocated to a connector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Capacity) -> dict:
    out: dict = {}
    if "auto_scaling" in value:
        import capo_kafkaconnect.types.auto_scaling

        out["autoScaling"] = capo_kafkaconnect.types.auto_scaling._serialize_json(
            value["auto_scaling"]
        )
    if "provisioned_capacity" in value:
        import capo_kafkaconnect.types.provisioned_capacity

        out["provisionedCapacity"] = (
            capo_kafkaconnect.types.provisioned_capacity._serialize_json(
                value["provisioned_capacity"]
            )
        )
    return out
