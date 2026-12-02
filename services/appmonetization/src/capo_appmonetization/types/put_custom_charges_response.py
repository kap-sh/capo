"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutCustomChargesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.timestamp


class PutCustomChargesResponse(TypedDict, closed=True):
    billing_period_start_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The billing period the service assigned these charges to, resolved from the user's current subscription. The caller supplies no window; this reports where the charges landed."""
    billing_period_end_at: "capo_appmonetization.types.timestamp.Timestamp"
    """End of the assigned billing period."""


# --- restJson1 ser/de ---
def serialize_json(value: PutCustomChargesResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.timestamp

    out["billingPeriodStartAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["billing_period_start_at"]
    )
    import capo_appmonetization.types.timestamp

    out["billingPeriodEndAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["billing_period_end_at"]
    )
    return out


def deserialize_json(data: dict) -> PutCustomChargesResponse:
    out: PutCustomChargesResponse = {}  # type: ignore[typeddict-item]
    if data.get("billingPeriodStartAt") is not None:
        import capo_appmonetization.types.timestamp

        out["billing_period_start_at"] = (
            capo_appmonetization.types.timestamp.deserialize_json(
                data["billingPeriodStartAt"]
            )
        )
    else:
        import datetime

        out["billing_period_start_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("billingPeriodEndAt") is not None:
        import capo_appmonetization.types.timestamp

        out["billing_period_end_at"] = (
            capo_appmonetization.types.timestamp.deserialize_json(
                data["billingPeriodEndAt"]
            )
        )
    else:
        import datetime

        out["billing_period_end_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
