"""Generated from Smithy shape ``com.amazonaws.fms#NetworkFirewallMissingFirewallViolation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.length_bounded_string
    import capo_fms.types.resource_id
    import capo_fms.types.target_violation_reason
    import capo_fms.types.violation_target


class NetworkFirewallMissingFirewallViolation(TypedDict, closed=True):
    violation_target: NotRequired["capo_fms.types.violation_target.ViolationTarget"]
    """<p>The ID of the Network Firewall or VPC resource that's in violation.</p>"""
    vpc: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>The resource ID of the VPC associated with a violating subnet.</p>"""
    availability_zone: NotRequired[
        "capo_fms.types.length_bounded_string.LengthBoundedString"
    ]
    """<p>The Availability Zone of a violating subnet. </p>"""
    target_violation_reason: NotRequired[
        "capo_fms.types.target_violation_reason.TargetViolationReason"
    ]
    """<p>The reason the resource has this violation, if one is available. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NetworkFirewallMissingFirewallViolation:
    out: NetworkFirewallMissingFirewallViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("VPC") is not None:
        out["vpc"] = data["VPC"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("TargetViolationReason") is not None:
        out["target_violation_reason"] = data["TargetViolationReason"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> NetworkFirewallMissingFirewallViolation:
    out: NetworkFirewallMissingFirewallViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("VPC") is not None:
        out["vpc"] = data["VPC"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("TargetViolationReason") is not None:
        out["target_violation_reason"] = data["TargetViolationReason"]
    return out
