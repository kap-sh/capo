"""Generated from Smithy shape ``com.amazonaws.payments#GetAccountBalanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.account_balance_list
    import capo_payments.types.pagination_token


class GetAccountBalanceResponse(TypedDict, closed=True):
    account_balances: "capo_payments.types.account_balance_list.AccountBalanceList"
    """<p>The balance, as one amount for each merchant of record and currency. This list is empty when your account has nothing in the requested balance.</p>"""
    next_token: NotRequired["capo_payments.types.pagination_token.PaginationToken"]
    """<p>The pagination token that indicates the next set of results to retrieve. This value is absent when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetAccountBalanceResponse) -> dict:
    out: dict = {}
    import capo_payments.types.account_balance_list

    out["accountBalances"] = (
        capo_payments.types.account_balance_list.serialize_aws_json_1_0(
            value["account_balances"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetAccountBalanceResponse:
    out: GetAccountBalanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("accountBalances") is not None:
        import capo_payments.types.account_balance_list

        out["account_balances"] = (
            capo_payments.types.account_balance_list.deserialize_aws_json_1_0(
                data["accountBalances"]
            )
        )
    else:
        out["account_balances"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
