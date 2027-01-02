"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_quota_map
    import capo_appmonetization.types.billing_cycle
    import capo_appmonetization.types.description
    import capo_appmonetization.types.display_name
    import capo_appmonetization.types.payment_failure_policy
    import capo_appmonetization.types.price
    import capo_appmonetization.types.product_tax_code


class PlanDefinition(TypedDict, closed=True):
    name: "capo_appmonetization.types.display_name.DisplayName"
    """A human-readable display name for the plan."""
    description: NotRequired["capo_appmonetization.types.description.Description"]
    """A human-readable description of the plan."""
    billing_cycle: "capo_appmonetization.types.billing_cycle.BillingCycle"
    """How often the plan bills."""
    subscription_price: "capo_appmonetization.types.price.Price"
    """The recurring subscription price charged each billing cycle."""
    included_quotas: NotRequired["capo_appmonetization.types.app_quota_map.AppQuotaMap"]
    """The usage quotas included with the plan, keyed by metric ID. Each entry prices one metric with either a flat grant or a tiered-priced grant."""
    tax_code: NotRequired["capo_appmonetization.types.product_tax_code.ProductTaxCode"]
    """The product tax code for the plan's price. See ProductTaxCode."""
    payment_failure_policy: NotRequired[
        "capo_appmonetization.types.payment_failure_policy.PaymentFailurePolicy"
    ]
    """How the plan handles a failed recurring payment."""


# --- restJson1 ser/de ---
def _serialize_json(value: PlanDefinition) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_appmonetization.types.billing_cycle

    out["billingCycle"] = capo_appmonetization.types.billing_cycle._serialize_json(
        value["billing_cycle"]
    )
    import capo_appmonetization.types.price

    out["subscriptionPrice"] = capo_appmonetization.types.price._serialize_json(
        value["subscription_price"]
    )
    if "included_quotas" in value:
        import capo_appmonetization.types.app_quota_map

        out["includedQuotas"] = (
            capo_appmonetization.types.app_quota_map._serialize_json(
                value["included_quotas"]
            )
        )
    if "tax_code" in value:
        out["taxCode"] = value["tax_code"]
    if "payment_failure_policy" in value:
        import capo_appmonetization.types.payment_failure_policy

        out["paymentFailurePolicy"] = (
            capo_appmonetization.types.payment_failure_policy._serialize_json(
                value["payment_failure_policy"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PlanDefinition:
    out: PlanDefinition = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("billingCycle") is not None:
        import capo_appmonetization.types.billing_cycle

        out["billing_cycle"] = (
            capo_appmonetization.types.billing_cycle._deserialize_json(
                data["billingCycle"]
            )
        )
    else:
        import typing

        out["billing_cycle"] = typing.cast(
            "capo_appmonetization.types.billing_cycle.BillingCycle", ""
        )
    if data.get("subscriptionPrice") is not None:
        import capo_appmonetization.types.price

        out["subscription_price"] = capo_appmonetization.types.price._deserialize_json(
            data["subscriptionPrice"]
        )
    else:
        raise DeserializationError("PlanDefinition.subscription_price required")
    if data.get("includedQuotas") is not None:
        import capo_appmonetization.types.app_quota_map

        out["included_quotas"] = (
            capo_appmonetization.types.app_quota_map._deserialize_json(
                data["includedQuotas"]
            )
        )
    if data.get("taxCode") is not None:
        out["tax_code"] = data["taxCode"]
    if data.get("paymentFailurePolicy") is not None:
        import capo_appmonetization.types.payment_failure_policy

        out["payment_failure_policy"] = (
            capo_appmonetization.types.payment_failure_policy._deserialize_json(
                data["paymentFailurePolicy"]
            )
        )
    return out
