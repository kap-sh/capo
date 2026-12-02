"""Generated from Smithy shape ``com.amazonaws.appmonetization#CustomCharge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.charge_id
    import capo_appmonetization.types.currency_code
    import capo_appmonetization.types.custom_charge_description
    import capo_appmonetization.types.metric_id
    import capo_appmonetization.types.price_amount
    import capo_appmonetization.types.product_tax_code


class CustomCharge(TypedDict, closed=True):
    charge_id: "capo_appmonetization.types.charge_id.ChargeId"
    """Caller-chosen stable id for THIS charge. It is the idempotency and replace key: re-submitting the same chargeId within its assigned period upserts the charge in place. A chargeId is bound to the first period it is accepted into; re-submitting it after that period rolls over is refused (ConflictException) rather than billing it again, so it must be unique per charge for this user across all periods — use a UUID or your own invoice-line id (the caller does not know the billing period, so it cannot be encoded in the id)."""
    description: (
        "capo_appmonetization.types.custom_charge_description.CustomChargeDescription"
    )
    """Human-readable description, surfaced on the invoice line."""
    amount: "capo_appmonetization.types.price_amount.PriceAmount"
    """The charge, as a decimal string in major currency units (for example, "12.50")."""
    currency: "capo_appmonetization.types.currency_code.CurrencyCode"
    """The ISO 4217 currency of the amount. Only USD is supported; a non-USD value is rejected."""
    metric_id: NotRequired["capo_appmonetization.types.metric_id.MetricId"]
    """Optional metric this charge derives from. Omitted for a charge not tied to a metric (a flat or custom fee)."""
    tax_code: NotRequired["capo_appmonetization.types.product_tax_code.ProductTaxCode"]
    """Optional product tax code; defaults to the service default when omitted."""


# --- restJson1 ser/de ---
def serialize_json(value: CustomCharge) -> dict:
    out: dict = {}
    out["chargeId"] = value["charge_id"]
    out["description"] = value["description"]
    out["amount"] = value["amount"]
    out["currency"] = value["currency"]
    if "metric_id" in value:
        out["metricId"] = value["metric_id"]
    if "tax_code" in value:
        out["taxCode"] = value["tax_code"]
    return out


def deserialize_json(data: dict) -> CustomCharge:
    out: CustomCharge = {}  # type: ignore[typeddict-item]
    if data.get("chargeId") is not None:
        out["charge_id"] = data["chargeId"]
    else:
        out["charge_id"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("amount") is not None:
        out["amount"] = data["amount"]
    else:
        out["amount"] = ""
    if data.get("currency") is not None:
        out["currency"] = data["currency"]
    else:
        out["currency"] = ""
    if data.get("metricId") is not None:
        out["metric_id"] = data["metricId"]
    if data.get("taxCode") is not None:
        out["tax_code"] = data["taxCode"]
    return out
