"""Generated from Smithy shape ``com.amazonaws.fms#AwsEc2InstanceViolation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.aws_ec2_network_interface_violations
    import capo_fms.types.violation_target


class AwsEc2InstanceViolation(TypedDict, closed=True):
    violation_target: NotRequired["capo_fms.types.violation_target.ViolationTarget"]
    """<p>The resource ID of the EC2 instance.</p>"""
    aws_ec2_network_interface_violations: NotRequired[
        "capo_fms.types.aws_ec2_network_interface_violations.AwsEc2NetworkInterfaceViolations"
    ]
    """<p>Violation detail for network interfaces associated with the EC2 instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AwsEc2InstanceViolation:
    out: AwsEc2InstanceViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("AwsEc2NetworkInterfaceViolations") is not None:
        import capo_fms.types.aws_ec2_network_interface_violations

        out["aws_ec2_network_interface_violations"] = (
            capo_fms.types.aws_ec2_network_interface_violations._deserialize_aws_json_1_1(
                data["AwsEc2NetworkInterfaceViolations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AwsEc2InstanceViolation:
    out: AwsEc2InstanceViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("AwsEc2NetworkInterfaceViolations") is not None:
        import capo_fms.types.aws_ec2_network_interface_violations

        out["aws_ec2_network_interface_violations"] = (
            capo_fms.types.aws_ec2_network_interface_violations._deserialize_cbor(
                data["AwsEc2NetworkInterfaceViolations"]
            )
        )
    return out
