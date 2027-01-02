"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListManagedPoliciesInPermissionSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.attached_managed_policy_list
    import capo_sso_admin.types.token


class ListManagedPoliciesInPermissionSetResponse(TypedDict, closed=True):
    attached_managed_policies: NotRequired[
        "capo_sso_admin.types.attached_managed_policy_list.AttachedManagedPolicyList"
    ]
    """<p>An array of the <a>AttachedManagedPolicy</a> data type object.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListManagedPoliciesInPermissionSetResponse:
    out: ListManagedPoliciesInPermissionSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachedManagedPolicies") is not None:
        import capo_sso_admin.types.attached_managed_policy_list

        out["attached_managed_policies"] = (
            capo_sso_admin.types.attached_managed_policy_list._deserialize_aws_json_1_1(
                data["AttachedManagedPolicies"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
