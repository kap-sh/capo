"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListCustomerManagedPolicyReferencesInPermissionSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.customer_managed_policy_reference_list
    import capo_sso_admin.types.token


class ListCustomerManagedPolicyReferencesInPermissionSetResponse(
    TypedDict, closed=True
):
    customer_managed_policy_references: NotRequired[
        "capo_sso_admin.types.customer_managed_policy_reference_list.CustomerManagedPolicyReferenceList"
    ]
    """<p>Specifies the names and paths of the customer managed policies that you have attached to your permission set.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListCustomerManagedPolicyReferencesInPermissionSetResponse:
    out: ListCustomerManagedPolicyReferencesInPermissionSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomerManagedPolicyReferences") is not None:
        import capo_sso_admin.types.customer_managed_policy_reference_list

        out["customer_managed_policy_references"] = (
            capo_sso_admin.types.customer_managed_policy_reference_list._deserialize_aws_json_1_1(
                data["CustomerManagedPolicyReferences"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
