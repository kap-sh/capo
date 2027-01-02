"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ReservationPlan``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer
    import capo_mediaconvert.types.__timestamp_unix
    import capo_mediaconvert.types.commitment
    import capo_mediaconvert.types.renewal_type
    import capo_mediaconvert.types.reservation_plan_status


class ReservationPlan(TypedDict, closed=True):
    commitment: NotRequired["capo_mediaconvert.types.commitment.Commitment"]
    """The length of the term of your reserved queue pricing plan commitment."""
    expires_at: NotRequired["capo_mediaconvert.types.__timestamp_unix.__timestampUnix"]
    """The timestamp in epoch seconds for when the current pricing plan term for this reserved queue expires."""
    purchased_at: NotRequired[
        "capo_mediaconvert.types.__timestamp_unix.__timestampUnix"
    ]
    """The timestamp in epoch seconds for when you set up the current pricing plan for this reserved queue."""
    renewal_type: NotRequired["capo_mediaconvert.types.renewal_type.RenewalType"]
    """Specifies whether the term of your reserved queue pricing plan is automatically extended (AUTO_RENEW) or expires (EXPIRE) at the end of the term."""
    reserved_slots: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """Specifies the number of reserved transcode slots (RTS) for this queue. The number of RTS determines how many jobs the queue can process in parallel; each RTS can process one job at a time. When you increase this number, you extend your existing commitment with a new 12-month commitment for a larger number of RTS. The new commitment begins when you purchase the additional capacity. You can't decrease the number of RTS in your reserved queue."""
    status: NotRequired[
        "capo_mediaconvert.types.reservation_plan_status.ReservationPlanStatus"
    ]
    """Specifies whether the pricing plan for your reserved queue is ACTIVE or EXPIRED."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReservationPlan:
    out: ReservationPlan = {}  # type: ignore[typeddict-item]
    if data.get("commitment") is not None:
        import capo_mediaconvert.types.commitment

        out["commitment"] = capo_mediaconvert.types.commitment._deserialize_json(
            data["commitment"]
        )
    if data.get("expiresAt") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["expires_at"] = capo_mediaconvert.types.__timestamp_unix._deserialize_json(
            data["expiresAt"]
        )
    if data.get("purchasedAt") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["purchased_at"] = (
            capo_mediaconvert.types.__timestamp_unix._deserialize_json(
                data["purchasedAt"]
            )
        )
    if data.get("renewalType") is not None:
        import capo_mediaconvert.types.renewal_type

        out["renewal_type"] = capo_mediaconvert.types.renewal_type._deserialize_json(
            data["renewalType"]
        )
    if data.get("reservedSlots") is not None:
        out["reserved_slots"] = data["reservedSlots"]
    if data.get("status") is not None:
        import capo_mediaconvert.types.reservation_plan_status

        out["status"] = (
            capo_mediaconvert.types.reservation_plan_status._deserialize_json(
                data["status"]
            )
        )
    return out
