"""Generated from Smithy shape ``com.amazonaws.appmonetization#CancelSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.subscription
    import capo_appmonetization.types.timestamp


class CancelSubscriptionResponse(TypedDict, closed=True):
    subscription: "capo_appmonetization.types.subscription.Subscription"
    """The subscription as it stands after the cancellation is scheduled."""
    cancellation_effective_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time when the cancellation takes effect, at the end of the current billing period. The subscription remains active until this time."""


# --- restJson1 ser/de ---
def serialize_json(value: CancelSubscriptionResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.subscription

    out["subscription"] = capo_appmonetization.types.subscription.serialize_json(
        value["subscription"]
    )
    import capo_appmonetization.types.timestamp

    out["cancellationEffectiveAt"] = (
        capo_appmonetization.types.timestamp.serialize_json(
            value["cancellation_effective_at"]
        )
    )
    return out


def deserialize_json(data: dict) -> CancelSubscriptionResponse:
    out: CancelSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscription") is not None:
        import capo_appmonetization.types.subscription

        out["subscription"] = capo_appmonetization.types.subscription.deserialize_json(
            data["subscription"]
        )
    else:
        raise DeserializationError("CancelSubscriptionResponse.subscription required")
    if data.get("cancellationEffectiveAt") is not None:
        import capo_appmonetization.types.timestamp

        out["cancellation_effective_at"] = (
            capo_appmonetization.types.timestamp.deserialize_json(
                data["cancellationEffectiveAt"]
            )
        )
    else:
        import datetime

        out["cancellation_effective_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
