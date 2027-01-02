"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AgreementInvoiceLineItemGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary

AgreementInvoiceLineItemGroupSummaries: TypeAlias = list[
    "capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary.AgreementInvoiceLineItemGroupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AgreementInvoiceLineItemGroupSummaries:
    import capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary

    out: AgreementInvoiceLineItemGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgreementInvoiceLineItemGroupSummaries:
    import capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary

    out: AgreementInvoiceLineItemGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary._deserialize_cbor(
                item
            )
        )
    return out
