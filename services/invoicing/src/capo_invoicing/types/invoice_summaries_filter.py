"""Generated from Smithy shape ``com.amazonaws.invoicing#InvoiceSummariesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string
    import capo_invoicing.types.billing_period
    import capo_invoicing.types.date_interval
    import capo_invoicing.types.receiver_role


class InvoiceSummariesFilter(TypedDict, closed=True):
    time_interval: NotRequired["capo_invoicing.types.date_interval.DateInterval"]
    """<p>The date range for invoice summary retrieval. </p>"""
    billing_period: NotRequired["capo_invoicing.types.billing_period.BillingPeriod"]
    """<p>The billing period associated with the invoice documents. </p>"""
    invoicing_entity: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p>The name of the entity that issues the Amazon Web Services invoice.</p>"""
    receiver_role: NotRequired["capo_invoicing.types.receiver_role.ReceiverRole"]
    """<p>The role of the invoice receiver to filter by.</p> <note> <p>When <code>ReceiverRole</code> is specified:</p> <ul> <li> <p>Data is available starting <code>2025-06-01</code>. Queries for periods before <code>2025-06-01</code> return a validation error.</p> </li> <li> <p> <code>TimeInterval</code> supports a time interval of up to 5 years. Without <code>ReceiverRole</code>, <code>TimeInterval</code> is limited to one month.</p> </li> </ul> </note>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InvoiceSummariesFilter) -> dict:
    out: dict = {}
    if "time_interval" in value:
        import capo_invoicing.types.date_interval

        out["TimeInterval"] = (
            capo_invoicing.types.date_interval._serialize_aws_json_1_0(
                value["time_interval"]
            )
        )
    if "billing_period" in value:
        import capo_invoicing.types.billing_period

        out["BillingPeriod"] = (
            capo_invoicing.types.billing_period._serialize_aws_json_1_0(
                value["billing_period"]
            )
        )
    if "invoicing_entity" in value:
        out["InvoicingEntity"] = value["invoicing_entity"]
    if "receiver_role" in value:
        import capo_invoicing.types.receiver_role

        out["ReceiverRole"] = (
            capo_invoicing.types.receiver_role._serialize_aws_json_1_0(
                value["receiver_role"]
            )
        )
    return out
