"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListPermissionSetsProvisionedToAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.account_id
    import capo_sso_admin.types.instance_arn
    import capo_sso_admin.types.max_results
    import capo_sso_admin.types.provisioning_status
    import capo_sso_admin.types.token


class ListPermissionSetsProvisionedToAccountRequest(TypedDict, closed=True):
    instance_arn: "capo_sso_admin.types.instance_arn.InstanceArn"
    """<p>The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see <a href="/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    account_id: "capo_sso_admin.types.account_id.AccountId"
    """<p>The identifier of the Amazon Web Services account from which to list the assignments.</p>"""
    provisioning_status: NotRequired[
        "capo_sso_admin.types.provisioning_status.ProvisioningStatus"
    ]
    """<p>The status object for the permission set provisioning operation.</p>"""
    max_results: NotRequired["capo_sso_admin.types.max_results.MaxResults"]
    """<p>The maximum number of results to display for the assignment.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: ListPermissionSetsProvisionedToAccountRequest,
) -> dict:
    out: dict = {}
    out["InstanceArn"] = value["instance_arn"]
    out["AccountId"] = value["account_id"]
    if "provisioning_status" in value:
        import capo_sso_admin.types.provisioning_status

        out["ProvisioningStatus"] = (
            capo_sso_admin.types.provisioning_status._serialize_aws_json_1_1(
                value["provisioning_status"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
