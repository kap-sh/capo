"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyAccountVpcEncryptionControlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.account_vpc_encryption_control_mode
    import capo_ec2.types.boolean
    import capo_ec2.types.vpc_encryption_control_exclusion_state_input

ModifyAccountVpcEncryptionControlRequest = TypedDict(
    "ModifyAccountVpcEncryptionControlRequest",
    {
        "dry_run": NotRequired["capo_ec2.types.boolean.Boolean"],
        "mode": NotRequired[
            "capo_ec2.types.account_vpc_encryption_control_mode.AccountVpcEncryptionControlMode"
        ],
        "internet_gateway": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "egress_only_internet_gateway": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "nat_gateway": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "virtual_private_gateway": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "vpc_peering": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "lambda": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "vpc_lattice": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "elastic_file_system": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "global_accelerator": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
        "api_gateway_v2": NotRequired[
            "capo_ec2.types.vpc_encryption_control_exclusion_state_input.VpcEncryptionControlExclusionStateInput"
        ],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyAccountVpcEncryptionControlRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "mode" in value:
        import capo_ec2.types.account_vpc_encryption_control_mode

        capo_ec2.types.account_vpc_encryption_control_mode._serialize_ec2_query(
            value["mode"], pairs, f"{key_prefix}Mode"
        )
    if "internet_gateway" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["internet_gateway"], pairs, f"{key_prefix}InternetGateway"
        )
    if "egress_only_internet_gateway" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["egress_only_internet_gateway"],
            pairs,
            f"{key_prefix}EgressOnlyInternetGateway",
        )
    if "nat_gateway" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["nat_gateway"], pairs, f"{key_prefix}NatGateway"
        )
    if "virtual_private_gateway" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["virtual_private_gateway"],
            pairs,
            f"{key_prefix}VirtualPrivateGateway",
        )
    if "vpc_peering" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["vpc_peering"], pairs, f"{key_prefix}VpcPeering"
        )
    if "lambda" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["lambda"], pairs, f"{key_prefix}Lambda"
        )
    if "vpc_lattice" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["vpc_lattice"], pairs, f"{key_prefix}VpcLattice"
        )
    if "elastic_file_system" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["elastic_file_system"], pairs, f"{key_prefix}ElasticFileSystem"
        )
    if "global_accelerator" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["global_accelerator"], pairs, f"{key_prefix}GlobalAccelerator"
        )
    if "api_gateway_v2" in value:
        import capo_ec2.types.vpc_encryption_control_exclusion_state_input

        capo_ec2.types.vpc_encryption_control_exclusion_state_input._serialize_ec2_query(
            value["api_gateway_v2"], pairs, f"{key_prefix}ApiGatewayV2"
        )
