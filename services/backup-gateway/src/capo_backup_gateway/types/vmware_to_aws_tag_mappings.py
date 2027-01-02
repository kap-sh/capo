"""Generated from Smithy shape ``com.amazonaws.backupgateway#VmwareToAwsTagMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_gateway.types.vmware_to_aws_tag_mapping

VmwareToAwsTagMappings: TypeAlias = list[
    "capo_backup_gateway.types.vmware_to_aws_tag_mapping.VmwareToAwsTagMapping"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VmwareToAwsTagMappings) -> list:
    import capo_backup_gateway.types.vmware_to_aws_tag_mapping

    out: list = []
    for item in value:
        out.append(
            capo_backup_gateway.types.vmware_to_aws_tag_mapping._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> VmwareToAwsTagMappings:
    import capo_backup_gateway.types.vmware_to_aws_tag_mapping

    out: VmwareToAwsTagMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_gateway.types.vmware_to_aws_tag_mapping._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VmwareToAwsTagMappings) -> list:
    import capo_backup_gateway.types.vmware_to_aws_tag_mapping

    out: list = []
    for item in value:
        out.append(
            capo_backup_gateway.types.vmware_to_aws_tag_mapping._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> VmwareToAwsTagMappings:
    import capo_backup_gateway.types.vmware_to_aws_tag_mapping

    out: VmwareToAwsTagMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_gateway.types.vmware_to_aws_tag_mapping._deserialize_cbor(item)
        )
    return out
