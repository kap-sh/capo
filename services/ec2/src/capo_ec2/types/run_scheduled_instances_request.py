"""Generated from Smithy shape ``com.amazonaws.ec2#RunScheduledInstancesRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.scheduled_instance_id
    import capo_ec2.types.scheduled_instances_launch_specification
    import capo_ec2.types.string


class RunScheduledInstancesRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that ensures the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring Idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances.</p> <p>Default: 1</p>"""
    launch_specification: NotRequired[
        "capo_ec2.types.scheduled_instances_launch_specification.ScheduledInstancesLaunchSpecification"
    ]
    """<p>The launch specification. You must match the instance type, Availability Zone, network, and platform of the schedule that you purchased.</p>"""
    scheduled_instance_id: NotRequired[
        "capo_ec2.types.scheduled_instance_id.ScheduledInstanceId"
    ]
    """<p>The Scheduled Instance ID.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RunScheduledInstancesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_count" in value:
        pairs.append((f"{key_prefix}InstanceCount", str(value["instance_count"])))
    if "launch_specification" in value:
        import capo_ec2.types.scheduled_instances_launch_specification

        capo_ec2.types.scheduled_instances_launch_specification._serialize_ec2_query(
            value["launch_specification"], pairs, f"{key_prefix}LaunchSpecification"
        )
    if "scheduled_instance_id" in value:
        pairs.append(
            (f"{key_prefix}ScheduledInstanceId", str(value["scheduled_instance_id"]))
        )


def _redact_sensitive(value: RunScheduledInstancesRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "launch_specification" in value:
        out["launch_specification"] = "*** Sensitive Data Redacted ***"
    return out
