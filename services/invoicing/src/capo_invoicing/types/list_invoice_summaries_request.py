"""Generated from Smithy shape ``com.amazonaws.invoicing#ListInvoiceSummariesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.invoice_summaries_filter
    import capo_invoicing.types.invoice_summaries_max_results
    import capo_invoicing.types.invoice_summaries_selector
    import capo_invoicing.types.next_token_string


class ListInvoiceSummariesRequest(TypedDict, closed=True):
    selector: "capo_invoicing.types.invoice_summaries_selector.InvoiceSummariesSelector"
    """<p>The option to retrieve details for a specific invoice by providing its unique ID. Alternatively, access information for all invoices linked to the account by providing an account ID.</p>"""
    filter: NotRequired[
        "capo_invoicing.types.invoice_summaries_filter.InvoiceSummariesFilter"
    ]
    """<p>Filters you can use to customize your invoice summary.</p>"""
    next_token: NotRequired["capo_invoicing.types.next_token_string.NextTokenString"]
    """<p>The token for the next set of results. (You received this token from a previous call.)</p>"""
    max_results: NotRequired[
        "capo_invoicing.types.invoice_summaries_max_results.InvoiceSummariesMaxResults"
    ]
    """<p>The maximum number of invoice summaries a paginated response can contain.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListInvoiceSummariesRequest) -> dict:
    out: dict = {}
    import capo_invoicing.types.invoice_summaries_selector

    out["Selector"] = (
        capo_invoicing.types.invoice_summaries_selector._serialize_aws_json_1_0(
            value["selector"]
        )
    )
    if "filter" in value:
        import capo_invoicing.types.invoice_summaries_filter

        out["Filter"] = (
            capo_invoicing.types.invoice_summaries_filter._serialize_aws_json_1_0(
                value["filter"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
