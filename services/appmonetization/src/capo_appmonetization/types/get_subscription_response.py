"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.pending_change
    import capo_appmonetization.types.subscription
    import capo_appmonetization.types.timestamp


class GetSubscriptionResponse(TypedDict, closed=True):
    subscription: "capo_appmonetization.types.subscription.Subscription"
    """The user's current subscription."""
    pending_change: NotRequired[
        "capo_appmonetization.types.pending_change.PendingChange"
    ]
    """The scheduled change to the subscription, if one is pending; null otherwise."""
    current_period_ends_at: NotRequired[
        "capo_appmonetization.types.timestamp.Timestamp"
    ]
    """The time when the current billing period ends and the next begins. Pending changes take effect and usage quotas reset at this time. Null for one-time subscriptions."""


# --- restJson1 ser/de ---
def serialize_json(value: GetSubscriptionResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.subscription

    out["subscription"] = capo_appmonetization.types.subscription.serialize_json(
        value["subscription"]
    )
    if "pending_change" in value:
        import capo_appmonetization.types.pending_change

        out["pendingChange"] = capo_appmonetization.types.pending_change.serialize_json(
            value["pending_change"]
        )
    if "current_period_ends_at" in value:
        import capo_appmonetization.types.timestamp

        out["currentPeriodEndsAt"] = (
            capo_appmonetization.types.timestamp.serialize_json(
                value["current_period_ends_at"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetSubscriptionResponse:
    out: GetSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscription") is not None:
        import capo_appmonetization.types.subscription

        out["subscription"] = capo_appmonetization.types.subscription.deserialize_json(
            data["subscription"]
        )
    else:
        raise DeserializationError("GetSubscriptionResponse.subscription required")
    if data.get("pendingChange") is not None:
        import capo_appmonetization.types.pending_change

        out["pending_change"] = (
            capo_appmonetization.types.pending_change.deserialize_json(
                data["pendingChange"]
            )
        )
    if data.get("currentPeriodEndsAt") is not None:
        import capo_appmonetization.types.timestamp

        out["current_period_ends_at"] = (
            capo_appmonetization.types.timestamp.deserialize_json(
                data["currentPeriodEndsAt"]
            )
        )
    return out
