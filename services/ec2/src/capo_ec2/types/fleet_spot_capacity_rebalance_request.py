"""Generated from Smithy shape ``com.amazonaws.ec2#FleetSpotCapacityRebalanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.fleet_replacement_strategy
    import capo_ec2.types.integer


class FleetSpotCapacityRebalanceRequest(TypedDict, closed=True):
    replacement_strategy: NotRequired[
        "capo_ec2.types.fleet_replacement_strategy.FleetReplacementStrategy"
    ]
    """<p>The replacement strategy to use. Only available for fleets of type <code>maintain</code>.</p> <p> <code>launch</code> - EC2 Fleet launches a replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet. EC2 Fleet does not terminate the instances that receive a rebalance notification. You can terminate the old instances, or you can leave them running. You are charged for all instances while they are running. </p> <p> <code>launch-before-terminate</code> - EC2 Fleet launches a replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet, and then, after a delay that you specify (in <code>TerminationDelay</code>), terminates the instances that received a rebalance notification.</p>"""
    termination_delay: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The amount of time (in seconds) that Amazon EC2 waits before terminating the old Spot Instance after launching a new replacement Spot Instance.</p> <p>Required when <code>ReplacementStrategy</code> is set to <code>launch-before-terminate</code>.</p> <p>Not valid when <code>ReplacementStrategy</code> is set to <code>launch</code>.</p> <p>Valid values: Minimum value of <code>120</code> seconds. Maximum value of <code>7200</code> seconds.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetSpotCapacityRebalanceRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replacement_strategy" in value:
        import capo_ec2.types.fleet_replacement_strategy

        capo_ec2.types.fleet_replacement_strategy._serialize_ec2_query(
            value["replacement_strategy"], pairs, f"{key_prefix}ReplacementStrategy"
        )
    if "termination_delay" in value:
        pairs.append((f"{key_prefix}TerminationDelay", str(value["termination_delay"])))
