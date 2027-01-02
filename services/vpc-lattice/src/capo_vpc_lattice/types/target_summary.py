"""Generated from Smithy shape ``com.amazonaws.vpclattice#TargetSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.port
    import capo_vpc_lattice.types.target_status


class TargetSummary(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The ID of the target. If the target group type is <code>INSTANCE</code>, this is an instance ID. If the target group type is <code>IP</code>, this is an IP address. If the target group type is <code>LAMBDA</code>, this is the ARN of a Lambda function. If the target type is <code>ALB</code>, this is the ARN of an Application Load Balancer.</p>"""
    port: NotRequired["capo_vpc_lattice.types.port.Port"]
    """<p>The port on which the target is listening.</p>"""
    status: NotRequired["capo_vpc_lattice.types.target_status.TargetStatus"]
    """<p>The status of the target.</p> <ul> <li> <p> <code>DRAINING</code>: The target is being deregistered. No new connections are sent to this target while current connections are being drained. The default draining time is 1 minute.</p> </li> <li> <p> <code>UNAVAILABLE</code>: Health checks are unavailable for the target group.</p> </li> <li> <p> <code>HEALTHY</code>: The target is healthy.</p> </li> <li> <p> <code>UNHEALTHY</code>: The target is unhealthy.</p> </li> <li> <p> <code>INITIAL</code>: Initial health checks on the target are being performed.</p> </li> <li> <p> <code>UNUSED</code>: Target group is not used in a service.</p> </li> </ul>"""
    reason_code: NotRequired["str"]
    """<p>The code for why the target status is what it is.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TargetSummary:
    out: TargetSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("reasonCode") is not None:
        out["reason_code"] = data["reasonCode"]
    return out
