"""Generated from Smithy shape ``com.amazonaws.invoicing#InvoiceSummariesSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.list_invoice_summaries_resource_type
    import capo_invoicing.types.string_without_new_line


class InvoiceSummariesSelector(TypedDict, closed=True):
    resource_type: "capo_invoicing.types.list_invoice_summaries_resource_type.ListInvoiceSummariesResourceType"
    """<p>The query identifier type (<code>INVOICE_ID</code> or <code>ACCOUNT_ID</code>).</p>"""
    value: "capo_invoicing.types.string_without_new_line.StringWithoutNewLine"
    """<p>The value of the query identifier.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InvoiceSummariesSelector) -> dict:
    out: dict = {}
    import capo_invoicing.types.list_invoice_summaries_resource_type

    out["ResourceType"] = (
        capo_invoicing.types.list_invoice_summaries_resource_type._serialize_aws_json_1_0(
            value["resource_type"]
        )
    )
    out["Value"] = value["value"]
    return out
