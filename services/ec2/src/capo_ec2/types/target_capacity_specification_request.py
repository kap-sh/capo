"""Generated from Smithy shape ``com.amazonaws.ec2#TargetCapacitySpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.default_target_capacity_type
    import capo_ec2.types.integer
    import capo_ec2.types.target_capacity_unit_type


class TargetCapacitySpecificationRequest(TypedDict, closed=True):
    total_target_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of units to request, filled using the default target capacity type.</p>"""
    on_demand_target_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of On-Demand units to request.</p>"""
    spot_target_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of Spot units to request.</p>"""
    default_target_capacity_type: NotRequired[
        "capo_ec2.types.default_target_capacity_type.DefaultTargetCapacityType"
    ]
    """<p>The default target capacity type.</p>"""
    target_capacity_unit_type: NotRequired[
        "capo_ec2.types.target_capacity_unit_type.TargetCapacityUnitType"
    ]
    """<p>The unit for the target capacity. You can specify this parameter only when using attributed-based instance type selection.</p> <p>Default: <code>units</code> (the number of instances)</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TargetCapacitySpecificationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "total_target_capacity" in value:
        pairs.append(
            (f"{key_prefix}TotalTargetCapacity", str(value["total_target_capacity"]))
        )
    if "on_demand_target_capacity" in value:
        pairs.append(
            (
                f"{key_prefix}OnDemandTargetCapacity",
                str(value["on_demand_target_capacity"]),
            )
        )
    if "spot_target_capacity" in value:
        pairs.append(
            (f"{key_prefix}SpotTargetCapacity", str(value["spot_target_capacity"]))
        )
    if "default_target_capacity_type" in value:
        import capo_ec2.types.default_target_capacity_type

        capo_ec2.types.default_target_capacity_type._serialize_ec2_query(
            value["default_target_capacity_type"],
            pairs,
            f"{key_prefix}DefaultTargetCapacityType",
        )
    if "target_capacity_unit_type" in value:
        import capo_ec2.types.target_capacity_unit_type

        capo_ec2.types.target_capacity_unit_type._serialize_ec2_query(
            value["target_capacity_unit_type"],
            pairs,
            f"{key_prefix}TargetCapacityUnitType",
        )
