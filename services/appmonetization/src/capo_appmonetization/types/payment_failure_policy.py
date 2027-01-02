"""Generated from Smithy shape ``com.amazonaws.appmonetization#PaymentFailurePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.plan_id


class PaymentFailurePolicy(TypedDict, closed=True):
    retry_attempts: NotRequired["int"]
    """The total number of payment attempts for a failed recurring payment, including the first attempt, before the failure is final. For example, 3 means the first attempt and up to 2 retries."""
    retry_window_days: NotRequired["int"]
    """The number of days over which to retry a failed recurring payment."""
    downgrade_to_plan_id: NotRequired["capo_appmonetization.types.plan_id.PlanId"]
    """Plan to move the subscriber to once the attempts are exhausted."""


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentFailurePolicy) -> dict:
    out: dict = {}
    if "retry_attempts" in value:
        out["retryAttempts"] = value["retry_attempts"]
    if "retry_window_days" in value:
        out["retryWindowDays"] = value["retry_window_days"]
    if "downgrade_to_plan_id" in value:
        out["downgradeToPlanId"] = value["downgrade_to_plan_id"]
    return out


def _deserialize_json(data: dict) -> PaymentFailurePolicy:
    out: PaymentFailurePolicy = {}  # type: ignore[typeddict-item]
    if data.get("retryAttempts") is not None:
        out["retry_attempts"] = data["retryAttempts"]
    if data.get("retryWindowDays") is not None:
        out["retry_window_days"] = data["retryWindowDays"]
    if data.get("downgradeToPlanId") is not None:
        out["downgrade_to_plan_id"] = data["downgradeToPlanId"]
    return out
