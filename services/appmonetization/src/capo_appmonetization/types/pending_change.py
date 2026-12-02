"""Generated from Smithy shape ``com.amazonaws.appmonetization#PendingChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.plan_id
    import capo_appmonetization.types.plan_name
    import capo_appmonetization.types.timestamp


class PendingChange(TypedDict, closed=True):
    plan_id: NotRequired["capo_appmonetization.types.plan_id.PlanId"]
    """The plan the subscription moves to. Absent for a cancellation."""
    plan_name: NotRequired["capo_appmonetization.types.plan_name.PlanName"]
    """Display name of planId's plan, when known."""
    effective_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time when the pending change takes effect, at the end of the current billing period."""


# --- restJson1 ser/de ---
def serialize_json(value: PendingChange) -> dict:
    out: dict = {}
    if "plan_id" in value:
        out["planId"] = value["plan_id"]
    if "plan_name" in value:
        out["planName"] = value["plan_name"]
    import capo_appmonetization.types.timestamp

    out["effectiveAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["effective_at"]
    )
    return out


def deserialize_json(data: dict) -> PendingChange:
    out: PendingChange = {}  # type: ignore[typeddict-item]
    if data.get("planId") is not None:
        out["plan_id"] = data["planId"]
    if data.get("planName") is not None:
        out["plan_name"] = data["planName"]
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
    return out
