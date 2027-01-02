"""Generated from Smithy shape ``com.amazonaws.fms#AwsEc2NetworkInterfaceViolations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.aws_ec2_network_interface_violation

AwsEc2NetworkInterfaceViolations: TypeAlias = list[
    "capo_fms.types.aws_ec2_network_interface_violation.AwsEc2NetworkInterfaceViolation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AwsEc2NetworkInterfaceViolations:
    import capo_fms.types.aws_ec2_network_interface_violation

    out: AwsEc2NetworkInterfaceViolations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.aws_ec2_network_interface_violation._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AwsEc2NetworkInterfaceViolations:
    import capo_fms.types.aws_ec2_network_interface_violation

    out: AwsEc2NetworkInterfaceViolations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.aws_ec2_network_interface_violation._deserialize_cbor(item)
        )
    return out
