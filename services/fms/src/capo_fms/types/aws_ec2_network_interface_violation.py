"""Generated from Smithy shape ``com.amazonaws.fms#AwsEc2NetworkInterfaceViolation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.resource_id_list
    import capo_fms.types.violation_target


class AwsEc2NetworkInterfaceViolation(TypedDict, closed=True):
    violation_target: NotRequired["capo_fms.types.violation_target.ViolationTarget"]
    """<p>The resource ID of the network interface.</p>"""
    violating_security_groups: NotRequired[
        "capo_fms.types.resource_id_list.ResourceIdList"
    ]
    """<p>List of security groups that violate the rules specified in the primary security group of the Firewall Manager policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AwsEc2NetworkInterfaceViolation:
    out: AwsEc2NetworkInterfaceViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("ViolatingSecurityGroups") is not None:
        import capo_fms.types.resource_id_list

        out["violating_security_groups"] = (
            capo_fms.types.resource_id_list._deserialize_aws_json_1_1(
                data["ViolatingSecurityGroups"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AwsEc2NetworkInterfaceViolation:
    out: AwsEc2NetworkInterfaceViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("ViolatingSecurityGroups") is not None:
        import capo_fms.types.resource_id_list

        out["violating_security_groups"] = (
            capo_fms.types.resource_id_list._deserialize_cbor(
                data["ViolatingSecurityGroups"]
            )
        )
    return out
