"""Generated from Smithy shape ``com.amazonaws.ssoadmin#PermissionSetProvisioningStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.permission_set_provisioning_status_metadata

PermissionSetProvisioningStatusList: TypeAlias = list[
    "capo_sso_admin.types.permission_set_provisioning_status_metadata.PermissionSetProvisioningStatusMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PermissionSetProvisioningStatusList:
    import capo_sso_admin.types.permission_set_provisioning_status_metadata

    out: PermissionSetProvisioningStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.permission_set_provisioning_status_metadata._deserialize_aws_json_1_1(
                item
            )
        )
    return out
