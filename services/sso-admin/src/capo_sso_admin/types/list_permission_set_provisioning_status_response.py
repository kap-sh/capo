"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListPermissionSetProvisioningStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.permission_set_provisioning_status_list
    import capo_sso_admin.types.token


class ListPermissionSetProvisioningStatusResponse(TypedDict, closed=True):
    permission_sets_provisioning_status: NotRequired[
        "capo_sso_admin.types.permission_set_provisioning_status_list.PermissionSetProvisioningStatusList"
    ]
    """<p>The status object for the permission set provisioning operation.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListPermissionSetProvisioningStatusResponse:
    out: ListPermissionSetProvisioningStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("PermissionSetsProvisioningStatus") is not None:
        import capo_sso_admin.types.permission_set_provisioning_status_list

        out["permission_sets_provisioning_status"] = (
            capo_sso_admin.types.permission_set_provisioning_status_list._deserialize_aws_json_1_1(
                data["PermissionSetsProvisioningStatus"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
