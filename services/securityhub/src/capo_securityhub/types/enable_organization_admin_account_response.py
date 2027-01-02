"""Generated from Smithy shape ``com.amazonaws.securityhub#EnableOrganizationAdminAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.security_hub_feature


class EnableOrganizationAdminAccountResponse(TypedDict, closed=True):
    admin_account_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Amazon Web Services account identifier of the account to designate as the Security Hub CSPM administrator account.</p>"""
    feature: NotRequired[
        "capo_securityhub.types.security_hub_feature.SecurityHubFeature"
    ]
    """<p>The feature where the delegated administrator is enabled. The default is Security Hub CSPM CSPM if no delegated administrator is specified in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnableOrganizationAdminAccountResponse:
    out: EnableOrganizationAdminAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("AdminAccountId") is not None:
        out["admin_account_id"] = data["AdminAccountId"]
    if data.get("Feature") is not None:
        import capo_securityhub.types.security_hub_feature

        out["feature"] = capo_securityhub.types.security_hub_feature._deserialize_json(
            data["Feature"]
        )
    return out
