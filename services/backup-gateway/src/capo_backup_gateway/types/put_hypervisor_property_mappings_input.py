"""Generated from Smithy shape ``com.amazonaws.backupgateway#PutHypervisorPropertyMappingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.iam_role_arn
    import capo_backup_gateway.types.server_arn
    import capo_backup_gateway.types.vmware_to_aws_tag_mappings


class PutHypervisorPropertyMappingsInput(TypedDict, closed=True):
    hypervisor_arn: "capo_backup_gateway.types.server_arn.ServerArn"
    """<p>The Amazon Resource Name (ARN) of the hypervisor.</p>"""
    vmware_to_aws_tag_mappings: (
        "capo_backup_gateway.types.vmware_to_aws_tag_mappings.VmwareToAwsTagMappings"
    )
    """<p>This action requests the mappings of VMware tags to the Amazon Web Services tags.</p>"""
    iam_role_arn: "capo_backup_gateway.types.iam_role_arn.IamRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PutHypervisorPropertyMappingsInput) -> dict:
    out: dict = {}
    out["HypervisorArn"] = value["hypervisor_arn"]
    import capo_backup_gateway.types.vmware_to_aws_tag_mappings

    out["VmwareToAwsTagMappings"] = (
        capo_backup_gateway.types.vmware_to_aws_tag_mappings._serialize_aws_json_1_0(
            value["vmware_to_aws_tag_mappings"]
        )
    )
    out["IamRoleArn"] = value["iam_role_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutHypervisorPropertyMappingsInput) -> dict:
    out: dict = {}
    out["HypervisorArn"] = value["hypervisor_arn"]
    import capo_backup_gateway.types.vmware_to_aws_tag_mappings

    out["VmwareToAwsTagMappings"] = (
        capo_backup_gateway.types.vmware_to_aws_tag_mappings._serialize_cbor(
            value["vmware_to_aws_tag_mappings"]
        )
    )
    out["IamRoleArn"] = value["iam_role_arn"]
    return out
