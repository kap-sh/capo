"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageEc2InstanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.agent_details
    import capo_guardduty.types.management_type
    import capo_guardduty.types.string


class CoverageEc2InstanceDetails(TypedDict, closed=True):
    instance_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon EC2 instance ID.</p>"""
    instance_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>The instance type of the Amazon EC2 instance.</p>"""
    cluster_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The cluster ARN of the Amazon ECS cluster running on the Amazon EC2 instance.</p>"""
    agent_details: NotRequired["capo_guardduty.types.agent_details.AgentDetails"]
    """<p>Information about the installed security agent.</p>"""
    management_type: NotRequired["capo_guardduty.types.management_type.ManagementType"]
    """<p>Indicates how the GuardDuty security agent is managed for this resource.</p> <ul> <li> <p> <code>AUTO_MANAGED</code> indicates that GuardDuty deploys and manages updates for this resource.</p> </li> <li> <p> <code>MANUAL</code> indicates that you are responsible to deploy, update, and manage the GuardDuty security agent updates for this resource.</p> </li> </ul> <note> <p>The <code>DISABLED</code> status doesn't apply to Amazon EC2 instances and Amazon EKS clusters.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoverageEc2InstanceDetails:
    out: CoverageEc2InstanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    if data.get("instanceType") is not None:
        out["instance_type"] = data["instanceType"]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("agentDetails") is not None:
        import capo_guardduty.types.agent_details

        out["agent_details"] = capo_guardduty.types.agent_details._deserialize_json(
            data["agentDetails"]
        )
    if data.get("managementType") is not None:
        import capo_guardduty.types.management_type

        out["management_type"] = capo_guardduty.types.management_type._deserialize_json(
            data["managementType"]
        )
    return out
