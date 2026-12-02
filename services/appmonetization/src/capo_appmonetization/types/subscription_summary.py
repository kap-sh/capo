"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.billing_cycle
    import capo_appmonetization.types.plan_id
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.user_id


class SubscriptionSummary(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app that the subscription belongs to."""
    user_id: "capo_appmonetization.types.user_id.UserId"
    """The opaque end-user identifier that the subscription belongs to."""
    plan_id: NotRequired["capo_appmonetization.types.plan_id.PlanId"]
    """The ID of the plan on the user's latest subscription record. If a plan change is scheduled, this is the plan the subscription moves to; if a cancellation is scheduled or has taken effect, it is absent. Call GetSubscription for the plan in effect."""
    effective_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time when the subscription took effect."""
    billing_anchor_date: "capo_appmonetization.types.timestamp.Timestamp"
    """The fixed reference instant the recurring billing cycle is measured from. It is set when the subscription first takes effect and stays fixed as periods roll forward, so it is normally an older date than the current period — not the start of the current period. The resolved current-period end (`currentPeriodEndsAt`) is available on GetSubscription for a single user; this summary carries only the anchor."""
    billing_cycle: NotRequired["capo_appmonetization.types.billing_cycle.BillingCycle"]
    """The billing cycle of the subscription, such as monthly or annual."""


# --- restJson1 ser/de ---
def serialize_json(value: SubscriptionSummary) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["userId"] = value["user_id"]
    if "plan_id" in value:
        out["planId"] = value["plan_id"]
    import capo_appmonetization.types.timestamp

    out["effectiveAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["effective_at"]
    )
    import capo_appmonetization.types.timestamp

    out["billingAnchorDate"] = capo_appmonetization.types.timestamp.serialize_json(
        value["billing_anchor_date"]
    )
    if "billing_cycle" in value:
        import capo_appmonetization.types.billing_cycle

        out["billingCycle"] = capo_appmonetization.types.billing_cycle.serialize_json(
            value["billing_cycle"]
        )
    return out


def deserialize_json(data: dict) -> SubscriptionSummary:
    out: SubscriptionSummary = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("planId") is not None:
        out["plan_id"] = data["planId"]
    if data.get("effectiveAt") is not None:
        import capo_appmonetization.types.timestamp

        out["effective_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["effectiveAt"]
        )
    else:
        import datetime

        out["effective_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("billingAnchorDate") is not None:
        import capo_appmonetization.types.timestamp

        out["billing_anchor_date"] = (
            capo_appmonetization.types.timestamp.deserialize_json(
                data["billingAnchorDate"]
            )
        )
    else:
        import datetime

        out["billing_anchor_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("billingCycle") is not None:
        import capo_appmonetization.types.billing_cycle

        out["billing_cycle"] = (
            capo_appmonetization.types.billing_cycle.deserialize_json(
                data["billingCycle"]
            )
        )
    return out
