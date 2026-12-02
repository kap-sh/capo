"""Generated from Smithy shape ``com.amazonaws.appmonetization#CheckoutOutcome``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError, SerializationError
from capo_appmonetization.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_appmonetization.types.checkout_redirect
    import capo_appmonetization.types.plan_selection_redirect
    import capo_appmonetization.types.subscription_change


class CheckoutOutcomePaymentRequiredMember(TypedDict, closed=True):
    paymentRequired: "capo_appmonetization.types.checkout_redirect.CheckoutRedirect"


class CheckoutOutcomePaymentNotRequiredMember(TypedDict, closed=True):
    paymentNotRequired: (
        "capo_appmonetization.types.subscription_change.SubscriptionChange"
    )


class CheckoutOutcomePlanSelectionRequiredMember(TypedDict, closed=True):
    planSelectionRequired: (
        "capo_appmonetization.types.plan_selection_redirect.PlanSelectionRedirect"
    )


CheckoutOutcome: TypeAlias = (
    CheckoutOutcomePaymentRequiredMember
    | CheckoutOutcomePaymentNotRequiredMember
    | CheckoutOutcomePlanSelectionRequiredMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: CheckoutOutcome) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CheckoutOutcome: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "paymentRequired" in value:
        import capo_appmonetization.types.checkout_redirect

        return {
            "paymentRequired": capo_appmonetization.types.checkout_redirect.serialize_json(
                value["paymentRequired"]
            )
        }
    elif "paymentNotRequired" in value:
        import capo_appmonetization.types.subscription_change

        return {
            "paymentNotRequired": capo_appmonetization.types.subscription_change.serialize_json(
                value["paymentNotRequired"]
            )
        }
    elif "planSelectionRequired" in value:
        import capo_appmonetization.types.plan_selection_redirect

        return {
            "planSelectionRequired": capo_appmonetization.types.plan_selection_redirect.serialize_json(
                value["planSelectionRequired"]
            )
        }
    else:
        raise SerializationError("CheckoutOutcome: no variant present")


def deserialize_json(data: dict) -> CheckoutOutcome:
    if data.get("paymentRequired") is not None:
        import capo_appmonetization.types.checkout_redirect

        return {
            "paymentRequired": capo_appmonetization.types.checkout_redirect.deserialize_json(
                data["paymentRequired"]
            )
        }
    elif data.get("paymentNotRequired") is not None:
        import capo_appmonetization.types.subscription_change

        return {
            "paymentNotRequired": capo_appmonetization.types.subscription_change.deserialize_json(
                data["paymentNotRequired"]
            )
        }
    elif data.get("planSelectionRequired") is not None:
        import capo_appmonetization.types.plan_selection_redirect

        return {
            "planSelectionRequired": capo_appmonetization.types.plan_selection_redirect.deserialize_json(
                data["planSelectionRequired"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CheckoutOutcome: no recognized variant key")


def redact_sensitive(value: CheckoutOutcome) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "planSelectionRequired" in value:
        import capo_appmonetization.types.plan_selection_redirect

        out["planSelectionRequired"] = (
            capo_appmonetization.types.plan_selection_redirect.redact_sensitive(
                value["planSelectionRequired"]
            )
        )
    return out
