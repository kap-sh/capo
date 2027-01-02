"""Generated from Smithy shape ``com.amazonaws.vpclattice#TargetFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.port


class TargetFailure(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The ID of the target. If the target group type is <code>INSTANCE</code>, this is an instance ID. If the target group type is <code>IP</code>, this is an IP address. If the target group type is <code>LAMBDA</code>, this is the ARN of a Lambda function. If the target group type is <code>ALB</code>, this is the ARN of an Application Load Balancer.</p>"""
    port: NotRequired["capo_vpc_lattice.types.port.Port"]
    """<p>The port on which the target is listening. This parameter doesn't apply if the target is a Lambda function.</p>"""
    failure_code: NotRequired["str"]
    """<p>The failure code.</p>"""
    failure_message: NotRequired["str"]
    """<p>The failure message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TargetFailure:
    out: TargetFailure = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    return out
