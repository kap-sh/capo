"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CapacityDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.auto_scaling_description
    import capo_kafkaconnect.types.provisioned_capacity_description


class CapacityDescription(TypedDict, closed=True):
    auto_scaling: NotRequired[
        "capo_kafkaconnect.types.auto_scaling_description.AutoScalingDescription"
    ]
    """<p>Describes the connector's auto scaling capacity.</p>"""
    provisioned_capacity: NotRequired[
        "capo_kafkaconnect.types.provisioned_capacity_description.ProvisionedCapacityDescription"
    ]
    """<p>Describes a connector's provisioned capacity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapacityDescription:
    out: CapacityDescription = {}  # type: ignore[typeddict-item]
    if data.get("autoScaling") is not None:
        import capo_kafkaconnect.types.auto_scaling_description

        out["auto_scaling"] = (
            capo_kafkaconnect.types.auto_scaling_description._deserialize_json(
                data["autoScaling"]
            )
        )
    if data.get("provisionedCapacity") is not None:
        import capo_kafkaconnect.types.provisioned_capacity_description

        out["provisioned_capacity"] = (
            capo_kafkaconnect.types.provisioned_capacity_description._deserialize_json(
                data["provisionedCapacity"]
            )
        )
    return out
