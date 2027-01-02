"""Generated from Smithy shape ``com.amazonaws.accountaccess#ListEntitlementsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account_access.types.application_arn
    import capo_account_access.types.entitlement_filter


class ListEntitlementsRequest(TypedDict, closed=True):
    application_arn: "capo_account_access.types.application_arn.ApplicationArn"
    """<p>Specifies the ARN of the application to list entitlements for.</p>"""
    filter: "capo_account_access.types.entitlement_filter.EntitlementFilter"
    """<p>Specifies filter criteria to narrow the entitlements returned. You can filter by principal, IAM role, or account.</p>"""
    next_token: NotRequired["str"]
    """<p>Specifies the pagination token from a previous call to retrieve the next set of results.</p>"""
    max_results: NotRequired["int"]
    """<p>Specifies the maximum number of results to return in a single call.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListEntitlementsRequest) -> dict:
    out: dict = {}
    out["applicationArn"] = value["application_arn"]
    import capo_account_access.types.entitlement_filter

    out["filter"] = capo_account_access.types.entitlement_filter._serialize_json(
        value["filter"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
