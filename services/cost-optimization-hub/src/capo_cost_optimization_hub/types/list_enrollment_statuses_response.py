"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ListEnrollmentStatusesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.account_enrollment_statuses


class ListEnrollmentStatusesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_cost_optimization_hub.types.account_enrollment_statuses.AccountEnrollmentStatuses"
    ]
    """<p>The enrollment status of a specific account ID, including creation and last updated timestamps.</p>"""
    include_member_accounts: NotRequired["bool"]
    """<p>The enrollment status of all member accounts in the organization if the account is the management account or delegated administrator.</p>"""
    next_token: NotRequired["str"]
    """<p>The token to retrieve the next set of results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListEnrollmentStatusesResponse:
    out: ListEnrollmentStatusesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cost_optimization_hub.types.account_enrollment_statuses

        out["items"] = (
            capo_cost_optimization_hub.types.account_enrollment_statuses._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("includeMemberAccounts") is not None:
        out["include_member_accounts"] = data["includeMemberAccounts"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
