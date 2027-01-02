"""Generated from Smithy shape ``com.amazonaws.ec2#CancelSpotFleetRequestsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.spot_fleet_request_id_list


class CancelSpotFleetRequestsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    spot_fleet_request_ids: NotRequired[
        "capo_ec2.types.spot_fleet_request_id_list.SpotFleetRequestIdList"
    ]
    """<p>The IDs of the Spot Fleet requests.</p> <p>Constraint: You can specify up to 100 IDs in a single request.</p>"""
    terminate_instances: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to terminate the associated instances when the Spot Fleet request is canceled. The default is to terminate the instances.</p> <p>To let the instances continue to run after the Spot Fleet request is canceled, specify <code>no-terminate-instances</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CancelSpotFleetRequestsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "spot_fleet_request_ids" in value:
        import capo_ec2.types.spot_fleet_request_id_list

        capo_ec2.types.spot_fleet_request_id_list._serialize_ec2_query(
            value["spot_fleet_request_ids"], pairs, f"{key_prefix}SpotFleetRequestId"
        )
    if "terminate_instances" in value:
        pairs.append(
            (
                f"{key_prefix}TerminateInstances",
                "true" if value["terminate_instances"] else "false",
            )
        )
