"""Generated from Smithy shape ``com.amazonaws.payments#ListPaymentInstrumentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.max_results
    import capo_payments.types.pagination_token


class ListPaymentInstrumentsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_payments.types.pagination_token.PaginationToken"]
    """<p>The pagination token from the <code>nextToken</code> of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with <code>ValidationException</code> and the reason <code>INVALID_PAGINATION_TOKEN</code>. In that case, start again from the first page.</p>"""
    max_results: NotRequired["capo_payments.types.max_results.MaxResults"]
    """<p>The maximum number of payment instruments to return in one page. The default is 25. A page can contain fewer payment instruments even when more remain. Use <code>nextToken</code> to find out whether more payment instruments are available.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListPaymentInstrumentsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListPaymentInstrumentsRequest:
    out: ListPaymentInstrumentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
