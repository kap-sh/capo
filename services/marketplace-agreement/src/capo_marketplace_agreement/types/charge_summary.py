"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ChargeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.bounded_string
    import capo_marketplace_agreement.types.currency_code
    import capo_marketplace_agreement.types.estimated_taxes
    import capo_marketplace_agreement.types.expected_charge_list
    import capo_marketplace_agreement.types.invoicing_entity
    import capo_marketplace_agreement.types.itemized_charge_list


class ChargeSummary(TypedDict, closed=True):
    currency_code: NotRequired[
        "capo_marketplace_agreement.types.currency_code.CurrencyCode"
    ]
    """<p>The three-letter currency code for all charges (for example, USD).</p>"""
    new_agreement_value: NotRequired[
        "capo_marketplace_agreement.types.bounded_string.BoundedString"
    ]
    """<p>The total value of the agreement, which includes any amendments.</p>"""
    new_agreement_value_after_tax: NotRequired[
        "capo_marketplace_agreement.types.bounded_string.BoundedString"
    ]
    """<p>Expected new agreement value after estimated taxes are applied.</p>"""
    expected_charges: NotRequired[
        "capo_marketplace_agreement.types.expected_charge_list.ExpectedChargeList"
    ]
    """<p>A list of expected charges for the agreement request.</p>"""
    estimated_taxes: NotRequired[
        "capo_marketplace_agreement.types.estimated_taxes.EstimatedTaxes"
    ]
    """<p>Provides an aggregated view of estimated tax information for the agreement.</p>"""
    itemized_charges: NotRequired[
        "capo_marketplace_agreement.types.itemized_charge_list.ItemizedChargeList"
    ]
    """<p>An itemized list of charges for the agreement request.</p>"""
    invoicing_entity: NotRequired[
        "capo_marketplace_agreement.types.invoicing_entity.InvoicingEntity"
    ]
    """<p>The entity responsible for issuing the invoice.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ChargeSummary:
    out: ChargeSummary = {}  # type: ignore[typeddict-item]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("newAgreementValue") is not None:
        out["new_agreement_value"] = data["newAgreementValue"]
    if data.get("newAgreementValueAfterTax") is not None:
        out["new_agreement_value_after_tax"] = data["newAgreementValueAfterTax"]
    if data.get("expectedCharges") is not None:
        import capo_marketplace_agreement.types.expected_charge_list

        out["expected_charges"] = (
            capo_marketplace_agreement.types.expected_charge_list._deserialize_aws_json_1_0(
                data["expectedCharges"]
            )
        )
    if data.get("estimatedTaxes") is not None:
        import capo_marketplace_agreement.types.estimated_taxes

        out["estimated_taxes"] = (
            capo_marketplace_agreement.types.estimated_taxes._deserialize_aws_json_1_0(
                data["estimatedTaxes"]
            )
        )
    if data.get("itemizedCharges") is not None:
        import capo_marketplace_agreement.types.itemized_charge_list

        out["itemized_charges"] = (
            capo_marketplace_agreement.types.itemized_charge_list._deserialize_aws_json_1_0(
                data["itemizedCharges"]
            )
        )
    if data.get("invoicingEntity") is not None:
        import capo_marketplace_agreement.types.invoicing_entity

        out["invoicing_entity"] = (
            capo_marketplace_agreement.types.invoicing_entity._deserialize_aws_json_1_0(
                data["invoicingEntity"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ChargeSummary:
    out: ChargeSummary = {}  # type: ignore[typeddict-item]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("newAgreementValue") is not None:
        out["new_agreement_value"] = data["newAgreementValue"]
    if data.get("newAgreementValueAfterTax") is not None:
        out["new_agreement_value_after_tax"] = data["newAgreementValueAfterTax"]
    if data.get("expectedCharges") is not None:
        import capo_marketplace_agreement.types.expected_charge_list

        out["expected_charges"] = (
            capo_marketplace_agreement.types.expected_charge_list._deserialize_cbor(
                data["expectedCharges"]
            )
        )
    if data.get("estimatedTaxes") is not None:
        import capo_marketplace_agreement.types.estimated_taxes

        out["estimated_taxes"] = (
            capo_marketplace_agreement.types.estimated_taxes._deserialize_cbor(
                data["estimatedTaxes"]
            )
        )
    if data.get("itemizedCharges") is not None:
        import capo_marketplace_agreement.types.itemized_charge_list

        out["itemized_charges"] = (
            capo_marketplace_agreement.types.itemized_charge_list._deserialize_cbor(
                data["itemizedCharges"]
            )
        )
    if data.get("invoicingEntity") is not None:
        import capo_marketplace_agreement.types.invoicing_entity

        out["invoicing_entity"] = (
            capo_marketplace_agreement.types.invoicing_entity._deserialize_cbor(
                data["invoicingEntity"]
            )
        )
    return out
