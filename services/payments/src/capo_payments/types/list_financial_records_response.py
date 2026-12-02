"""Generated from Smithy shape ``com.amazonaws.payments#ListFinancialRecordsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.financial_record_summary_list
    import capo_payments.types.pagination_token


class ListFinancialRecordsResponse(TypedDict, closed=True):
    financial_record_summaries: (
        "capo_payments.types.financial_record_summary_list.FinancialRecordSummaryList"
    )
    """<p>The financial record summaries that match your filters, in the requested order. This list is empty when no record matches.</p>"""
    next_token: NotRequired["capo_payments.types.pagination_token.PaginationToken"]
    """<p>The pagination token that indicates the next set of results to retrieve. This value is absent when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListFinancialRecordsResponse) -> dict:
    out: dict = {}
    import capo_payments.types.financial_record_summary_list

    out["financialRecordSummaries"] = (
        capo_payments.types.financial_record_summary_list.serialize_aws_json_1_0(
            value["financial_record_summaries"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListFinancialRecordsResponse:
    out: ListFinancialRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("financialRecordSummaries") is not None:
        import capo_payments.types.financial_record_summary_list

        out["financial_record_summaries"] = (
            capo_payments.types.financial_record_summary_list.deserialize_aws_json_1_0(
                data["financialRecordSummaries"]
            )
        )
    else:
        out["financial_record_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
