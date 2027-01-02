"""Generated from Smithy shape ``com.amazonaws.budgets#DescribeBudgetSpendForPrincipalRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.max_results_describe_budgets
    import capo_budgets.types.spend_pagination_token
    import capo_budgets.types.spend_principal


class DescribeBudgetSpendForPrincipalRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    """<p>The <code>accountId</code> that is associated with the budgets.</p>"""
    principal: "capo_budgets.types.spend_principal.SpendPrincipal"
    """<p>The principal whose spend you want to describe.</p>"""
    max_results: NotRequired[
        "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
    ]
    """<p>The maximum number of results to return in one page. Valid range is 1 to 1000. If you don't specify <code>MaxResults</code>, the default is 100.</p>"""
    next_token: NotRequired[
        "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
    ]
    """<p>The pagination token that you include in your request to indicate the next set of results that you want to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeBudgetSpendForPrincipalRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    import capo_budgets.types.spend_principal

    out["Principal"] = capo_budgets.types.spend_principal._serialize_aws_json_1_1(
        value["principal"]
    )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def _redact_sensitive(value: DescribeBudgetSpendForPrincipalRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "principal" in value:
        import capo_budgets.types.spend_principal

        out["principal"] = capo_budgets.types.spend_principal._redact_sensitive(
            value["principal"]
        )
    if "next_token" in value:
        out["next_token"] = "*** Sensitive Data Redacted ***"
    return out
