"""Generated from Smithy shape ``com.amazonaws.ssoadmin#DescribePermissionSetProvisioningStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.permission_set_provisioning_status


class DescribePermissionSetProvisioningStatusResponse(TypedDict, closed=True):
    permission_set_provisioning_status: NotRequired[
        "capo_sso_admin.types.permission_set_provisioning_status.PermissionSetProvisioningStatus"
    ]
    """<p>The status object for the permission set provisioning operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribePermissionSetProvisioningStatusResponse:
    out: DescribePermissionSetProvisioningStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("PermissionSetProvisioningStatus") is not None:
        import capo_sso_admin.types.permission_set_provisioning_status

        out["permission_set_provisioning_status"] = (
            capo_sso_admin.types.permission_set_provisioning_status._deserialize_aws_json_1_1(
                data["PermissionSetProvisioningStatus"]
            )
        )
    return out
