"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVpcEncryptionControlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.vpc_encryption_control_exclusion_state_input
    import capo_ec2.types.vpc_encryption_control_id
    import capo_ec2.types.vpc_encryption_control_mode


class ModifyVpcEncryptionControlRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    vpc_encryption_control_id: NotRequired[
        "capo_ec2.types.vpc_encryption_control_id.VpcEncryptionControlId"
    ]
    """<p>The ID of the VPC Encryption Control resource to modify.</p>"""
    mode: NotRequired[
        "capo_ec2.types.vpc_encryption_control_mode.VpcEncryptionControlMode"
    ]
    """<p>The encryption mode for the VPC Encryption Control configuration.</p>"""
    internet_gateway_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude internet gateway traffic from encryption enforcement.</p>"""
    egress_only_internet_gateway_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude egress-only internet gateway traffic from encryption enforcement.</p>"""
    nat_gateway_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude NAT gateway traffic from encryption enforcement.</p>"""
    virtual_private_gateway_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude virtual private gateway traffic from encryption enforcement.</p>"""
    vpc_peering_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude VPC peering connection traffic from encryption enforcement.</p>"""
    lambda_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude Lambda function traffic from encryption enforcement.</p>"""
    vpc_lattice_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude VPC Lattice traffic from encryption enforcement.</p>"""
    elastic_file_system_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude Elastic File System traffic from encryption enforcement.</p>"""
    global_accelerator_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude Amazon Web Services Global Accelerator traffic from encryption enforcement.</p>"""
    api_gateway_v2_exclusion: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
    ]
    """<p>Specifies whether to exclude Amazon API Gateway V2 traffic from encryption enforcement.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVpcEncryptionControlRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "vpc_encryption_control_id" in value:
        pairs.append(
            (
                f"{key_prefix}VpcEncryptionControlId",
                str(value["vpc_encryption_control_id"]),
            )
        )
    if "mode" in value:
        import capo_ec2.types.vpc_encryption_control_mode

        capo_ec2.types.vpc_encryption_control_mode._serialize_ec2_query(
            value["mode"], pairs, f"{key_prefix}Mode"
        )
    if "internet_gateway_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["internet_gateway_exclusion"],
            pairs,
            f"{key_prefix}InternetGatewayExclusion",
        )
    if "egress_only_internet_gateway_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["egress_only_internet_gateway_exclusion"],
            pairs,
            f"{key_prefix}EgressOnlyInternetGatewayExclusion",
        )
    if "nat_gateway_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["nat_gateway_exclusion"], pairs, f"{key_prefix}NatGatewayExclusion"
        )
    if "virtual_private_gateway_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["virtual_private_gateway_exclusion"],
            pairs,
            f"{key_prefix}VirtualPrivateGatewayExclusion",
        )
    if "vpc_peering_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["vpc_peering_exclusion"], pairs, f"{key_prefix}VpcPeeringExclusion"
        )
    if "lambda_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["lambda_exclusion"], pairs, f"{key_prefix}LambdaExclusion"
        )
    if "vpc_lattice_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["vpc_lattice_exclusion"], pairs, f"{key_prefix}VpcLatticeExclusion"
        )
    if "elastic_file_system_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["elastic_file_system_exclusion"],
            pairs,
            f"{key_prefix}ElasticFileSystemExclusion",
        )
    if "global_accelerator_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["global_accelerator_exclusion"],
            pairs,
            f"{key_prefix}GlobalAcceleratorExclusion",
        )
    if "api_gateway_v2_exclusion" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["api_gateway_v2_exclusion"],
            pairs,
            f"{key_prefix}ApiGatewayV2Exclusion",
        )
