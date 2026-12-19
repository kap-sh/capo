"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#EstimatedCharges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.bounded_string
    import capo_marketplace_agreement.types.currency_code


class EstimatedCharges(TypedDict, closed=True):
    currency_code: NotRequired[
        "capo_marketplace_agreement.types.currency_code.CurrencyCode"
    ]
    """<p>Defines the currency code for the charge.</p>"""
    agreement_value: NotRequired[
        "capo_marketplace_agreement.types.bounded_string.BoundedString"
    ]
    """<p>The total known pre-tax amount the customer has to pay across the lifecycle of the agreement.</p> <note> <p>This is the sum of the upfront and scheduled charges across the agreement's revisions, such as those under <code>ConfigurableUpfrontPricingTerm</code>, <code>FixedUpfrontPricingTerm</code>, and <code>PaymentScheduleTerm</code>. If the accepted terms contain <code>VariablePaymentTerm</code>, this sum also includes that term's <code>maxTotalChargeAmount</code>, which is the maximum possible charge via payment requests, not an actual scheduled or upfront charge.</p> <p>If the accepted terms contain <code>CommitmentTerm</code>, the agreement value is the greater of that sum and the commitment's <code>totalAmount</code>.</p> <p>The agreement value doesn't include charges under <code>UsageBasedPricingTerm</code> or <code>RecurringPaymentTerm</code>, because their value isn't specified upfront.</p> </note>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EstimatedCharges) -> dict:
    out: dict = {}
    if "currency_code" in value:
        out["currencyCode"] = value["currency_code"]
    if "agreement_value" in value:
        out["agreementValue"] = value["agreement_value"]
    return out


def deserialize_aws_json_1_0(data: dict) -> EstimatedCharges:
    out: EstimatedCharges = {}  # type: ignore[typeddict-item]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("agreementValue") is not None:
        out["agreement_value"] = data["agreementValue"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EstimatedCharges) -> dict:
    out: dict = {}
    if "currency_code" in value:
        out["currencyCode"] = value["currency_code"]
    if "agreement_value" in value:
        out["agreementValue"] = value["agreement_value"]
    return out


def deserialize_cbor(data: dict) -> EstimatedCharges:
    out: EstimatedCharges = {}  # type: ignore[typeddict-item]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("agreementValue") is not None:
        out["agreement_value"] = data["agreementValue"]
    return out
