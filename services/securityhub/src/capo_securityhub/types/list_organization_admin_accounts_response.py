"""Generated from Smithy shape ``com.amazonaws.securityhub#ListOrganizationAdminAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.admin_accounts
    import capo_securityhub.types.next_token
    import capo_securityhub.types.security_hub_feature


class ListOrganizationAdminAccountsResponse(TypedDict, closed=True):
    admin_accounts: NotRequired["capo_securityhub.types.admin_accounts.AdminAccounts"]
    """<p>The list of Security Hub CSPM administrator accounts.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""
    feature: NotRequired[
        "capo_securityhub.types.security_hub_feature.SecurityHubFeature"
    ]
    """<p>The feature where the delegated administrator account is listed. Defaults to Security Hub CSPM CSPM if not specified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOrganizationAdminAccountsResponse:
    out: ListOrganizationAdminAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AdminAccounts") is not None:
        import capo_securityhub.types.admin_accounts

        out["admin_accounts"] = capo_securityhub.types.admin_accounts._deserialize_json(
            data["AdminAccounts"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Feature") is not None:
        import capo_securityhub.types.security_hub_feature

        out["feature"] = capo_securityhub.types.security_hub_feature._deserialize_json(
            data["Feature"]
        )
    return out
