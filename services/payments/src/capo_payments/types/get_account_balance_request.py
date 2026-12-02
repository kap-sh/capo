"""Generated from Smithy shape ``com.amazonaws.payments#GetAccountBalanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.balance_type
    import capo_payments.types.max_results
    import capo_payments.types.pagination_token


class GetAccountBalanceRequest(TypedDict, closed=True):
    balance_type: "capo_payments.types.balance_type.BalanceType"
    """<p>The balance to retrieve. You can specify only one balance type in a single request. Each balance adds up the <code>outstanding</code> balance of the records that have the status <code>OUTSTANDING</code>. A record that is <code>PROCESSING</code>, <code>SETTLED</code>, or <code>CANCELED</code> isn't included, even when part of its amount is outstanding. The following values are valid:</p> <ul> <li> <p> <code>INVOICES_DUE</code> – The outstanding balance of your <code>OUTSTANDING</code> invoices that aren't past their due date, where <code>dueStatus</code> is <code>DUE</code>.</p> </li> <li> <p> <code>INVOICES_PAST_DUE</code> – The outstanding balance of your <code>OUTSTANDING</code> invoices that are past their due date, where <code>dueStatus</code> is <code>PAST_DUE</code>.</p> </li> <li> <p> <code>OUTSTANDING_CREDIT_MEMOS</code> – The outstanding balance of your <code>OUTSTANDING</code> credit memos: the credit that isn't yet applied to an invoice.</p> </li> </ul>"""
    next_token: NotRequired["capo_payments.types.pagination_token.PaginationToken"]
    """<p>The pagination token from the <code>nextToken</code> of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with <code>ValidationException</code> and the reason <code>INVALID_PAGINATION_TOKEN</code>. In that case, start again from the first page.</p>"""
    max_results: NotRequired["capo_payments.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in one page. The default is 100. A page can contain fewer results even when more remain. Use <code>nextToken</code> to find out whether more results are available.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetAccountBalanceRequest) -> dict:
    out: dict = {}
    import capo_payments.types.balance_type

    out["balanceType"] = capo_payments.types.balance_type.serialize_aws_json_1_0(
        value["balance_type"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetAccountBalanceRequest:
    out: GetAccountBalanceRequest = {}  # type: ignore[typeddict-item]
    if data.get("balanceType") is not None:
        import capo_payments.types.balance_type

        out["balance_type"] = capo_payments.types.balance_type.deserialize_aws_json_1_0(
            data["balanceType"]
        )
    else:
        import typing

        out["balance_type"] = typing.cast(
            "capo_payments.types.balance_type.BalanceType", ""
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
