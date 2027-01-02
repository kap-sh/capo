"""Generated from Smithy shape ``com.amazonaws.ec2#ModifySpotFleetRequestRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.excess_capacity_termination_policy
    import capo_ec2.types.integer
    import capo_ec2.types.launch_template_config_list
    import capo_ec2.types.spot_fleet_request_id
    import capo_ec2.types.string


class ModifySpotFleetRequestRequest(TypedDict, closed=True):
    launch_template_configs: NotRequired[
        "capo_ec2.types.launch_template_config_list.LaunchTemplateConfigList"
    ]
    """<p>The launch template and overrides. You can only use this parameter if you specified a launch template (<code>LaunchTemplateConfigs</code>) in your Spot Fleet request. If you specified <code>LaunchSpecifications</code> in your Spot Fleet request, then omit this parameter.</p>"""
    on_demand_target_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of On-Demand Instances in the fleet.</p>"""
    context: NotRequired["capo_ec2.types.string.String"]
    """<p>Reserved.</p>"""
    spot_fleet_request_id: NotRequired[
        "capo_ec2.types.spot_fleet_request_id.SpotFleetRequestId"
    ]
    """<p>The ID of the Spot Fleet request.</p>"""
    target_capacity: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The size of the fleet.</p>"""
    excess_capacity_termination_policy: NotRequired[
        "capo_ec2.types.excess_capacity_termination_policy.ExcessCapacityTerminationPolicy"
    ]
    """<p>Indicates whether running instances should be terminated if the target capacity of the Spot Fleet request is decreased below the current size of the Spot Fleet.</p> <p>Supported only for fleets of type <code>maintain</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifySpotFleetRequestRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "launch_template_configs" in value:
        import capo_ec2.types.launch_template_config_list

        capo_ec2.types.launch_template_config_list._serialize_ec2_query(
            value["launch_template_configs"], pairs, f"{key_prefix}LaunchTemplateConfig"
        )
    if "on_demand_target_capacity" in value:
        pairs.append(
            (
                f"{key_prefix}OnDemandTargetCapacity",
                str(value["on_demand_target_capacity"]),
            )
        )
    if "context" in value:
        pairs.append((f"{key_prefix}Context", str(value["context"])))
    if "spot_fleet_request_id" in value:
        pairs.append(
            (f"{key_prefix}SpotFleetRequestId", str(value["spot_fleet_request_id"]))
        )
    if "target_capacity" in value:
        pairs.append((f"{key_prefix}TargetCapacity", str(value["target_capacity"])))
    if "excess_capacity_termination_policy" in value:
        import capo_ec2.types.excess_capacity_termination_policy

        capo_ec2.types.excess_capacity_termination_policy._serialize_ec2_query(
            value["excess_capacity_termination_policy"],
            pairs,
            f"{key_prefix}ExcessCapacityTerminationPolicy",
        )
