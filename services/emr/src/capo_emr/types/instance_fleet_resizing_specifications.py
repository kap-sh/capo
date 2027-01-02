"""Generated from Smithy shape ``com.amazonaws.emr#InstanceFleetResizingSpecifications``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.on_demand_resizing_specification
    import capo_emr.types.spot_resizing_specification


class InstanceFleetResizingSpecifications(TypedDict, closed=True):
    spot_resize_specification: NotRequired[
        "capo_emr.types.spot_resizing_specification.SpotResizingSpecification"
    ]
    """<p>The resize specification for Spot Instances in the instance fleet, which contains the allocation strategy and the resize timeout period. </p>"""
    on_demand_resize_specification: NotRequired[
        "capo_emr.types.on_demand_resizing_specification.OnDemandResizingSpecification"
    ]
    """<p>The resize specification for On-Demand Instances in the instance fleet, which contains the allocation strategy, capacity reservation options, and the resize timeout period. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceFleetResizingSpecifications) -> dict:
    out: dict = {}
    if "spot_resize_specification" in value:
        import capo_emr.types.spot_resizing_specification

        out["SpotResizeSpecification"] = (
            capo_emr.types.spot_resizing_specification._serialize_aws_json_1_1(
                value["spot_resize_specification"]
            )
        )
    if "on_demand_resize_specification" in value:
        import capo_emr.types.on_demand_resizing_specification

        out["OnDemandResizeSpecification"] = (
            capo_emr.types.on_demand_resizing_specification._serialize_aws_json_1_1(
                value["on_demand_resize_specification"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> InstanceFleetResizingSpecifications:
    out: InstanceFleetResizingSpecifications = {}  # type: ignore[typeddict-item]
    if data.get("SpotResizeSpecification") is not None:
        import capo_emr.types.spot_resizing_specification

        out["spot_resize_specification"] = (
            capo_emr.types.spot_resizing_specification._deserialize_aws_json_1_1(
                data["SpotResizeSpecification"]
            )
        )
    if data.get("OnDemandResizeSpecification") is not None:
        import capo_emr.types.on_demand_resizing_specification

        out["on_demand_resize_specification"] = (
            capo_emr.types.on_demand_resizing_specification._deserialize_aws_json_1_1(
                data["OnDemandResizeSpecification"]
            )
        )
    return out
