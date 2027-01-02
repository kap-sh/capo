"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListAccountsForProvisionedPermissionSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.account_list
    import capo_sso_admin.types.token


class ListAccountsForProvisionedPermissionSetResponse(TypedDict, closed=True):
    account_ids: NotRequired["capo_sso_admin.types.account_list.AccountList"]
    """<p>The list of Amazon Web Services <code>AccountIds</code>.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListAccountsForProvisionedPermissionSetResponse:
    out: ListAccountsForProvisionedPermissionSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountIds") is not None:
        import capo_sso_admin.types.account_list

        out["account_ids"] = (
            capo_sso_admin.types.account_list._deserialize_aws_json_1_1(
                data["AccountIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
