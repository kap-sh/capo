"""Generated from Smithy shape ``com.amazonaws.invoicing#InvoiceUnit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.account_id_string
    import capo_invoicing.types.description_string
    import capo_invoicing.types.invoice_unit_arn_string
    import capo_invoicing.types.invoice_unit_name
    import capo_invoicing.types.invoice_unit_rule
    import capo_invoicing.types.last_modified_timestamp
    import capo_invoicing.types.tax_inheritance_disabled_flag


class InvoiceUnit(TypedDict, closed=True):
    invoice_unit_arn: NotRequired[
        "capo_invoicing.types.invoice_unit_arn_string.InvoiceUnitArnString"
    ]
    """<p>ARN to identify an invoice unit. This information can't be modified or deleted. </p>"""
    invoice_receiver: NotRequired[
        "capo_invoicing.types.account_id_string.AccountIdString"
    ]
    """<p>The account that receives invoices related to the invoice unit. </p>"""
    name: NotRequired["capo_invoicing.types.invoice_unit_name.InvoiceUnitName"]
    """<p> A unique name that is distinctive within your Amazon Web Services. </p>"""
    description: NotRequired[
        "capo_invoicing.types.description_string.DescriptionString"
    ]
    """<p>The assigned description for an invoice unit. This information can't be modified or deleted. </p>"""
    tax_inheritance_disabled: NotRequired[
        "capo_invoicing.types.tax_inheritance_disabled_flag.TaxInheritanceDisabledFlag"
    ]
    """<p>Whether the invoice unit based tax inheritance is/ should be enabled or disabled. </p>"""
    rule: NotRequired["capo_invoicing.types.invoice_unit_rule.InvoiceUnitRule"]
    """<p> An <code>InvoiceUnitRule</code> object used the categorize invoice units. </p>"""
    last_modified: NotRequired[
        "capo_invoicing.types.last_modified_timestamp.LastModifiedTimestamp"
    ]
    """<p> The last time the invoice unit was updated. This is important to determine the version of invoice unit configuration used to create the invoices. Any invoice created after this modified time will use this invoice unit configuration. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InvoiceUnit:
    out: InvoiceUnit = {}  # type: ignore[typeddict-item]
    if data.get("InvoiceUnitArn") is not None:
        out["invoice_unit_arn"] = data["InvoiceUnitArn"]
    if data.get("InvoiceReceiver") is not None:
        out["invoice_receiver"] = data["InvoiceReceiver"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("TaxInheritanceDisabled") is not None:
        out["tax_inheritance_disabled"] = data["TaxInheritanceDisabled"]
    if data.get("Rule") is not None:
        import capo_invoicing.types.invoice_unit_rule

        out["rule"] = capo_invoicing.types.invoice_unit_rule._deserialize_aws_json_1_0(
            data["Rule"]
        )
    if data.get("LastModified") is not None:
        import capo_invoicing.types.last_modified_timestamp

        out["last_modified"] = (
            capo_invoicing.types.last_modified_timestamp._deserialize_aws_json_1_0(
                data["LastModified"]
            )
        )
    return out
