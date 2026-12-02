"""Generated from Smithy shape ``com.amazonaws.payments#ListPaymentInstrumentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.pagination_token
    import capo_payments.types.payment_instrument_summary_list


class ListPaymentInstrumentsResponse(TypedDict, closed=True):
    payment_instrument_summaries: "capo_payments.types.payment_instrument_summary_list.PaymentInstrumentSummaryList"
    """<p>The payment instruments on your account, one summary for each instrument. This list is empty when your account has no payment instruments.</p>"""
    next_token: NotRequired["capo_payments.types.pagination_token.PaginationToken"]
    """<p>The pagination token that indicates the next set of results to retrieve. This value is absent when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListPaymentInstrumentsResponse) -> dict:
    out: dict = {}
    import capo_payments.types.payment_instrument_summary_list

    out["paymentInstrumentSummaries"] = (
        capo_payments.types.payment_instrument_summary_list.serialize_aws_json_1_0(
            value["payment_instrument_summaries"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListPaymentInstrumentsResponse:
    out: ListPaymentInstrumentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentInstrumentSummaries") is not None:
        import capo_payments.types.payment_instrument_summary_list

        out["payment_instrument_summaries"] = (
            capo_payments.types.payment_instrument_summary_list.deserialize_aws_json_1_0(
                data["paymentInstrumentSummaries"]
            )
        )
    else:
        out["payment_instrument_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
