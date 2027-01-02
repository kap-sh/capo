"""Generated from Smithy shape ``com.amazonaws.customerprofiles#EventTriggerLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.optional_long
    import capo_customer_profiles.types.periods


class EventTriggerLimits(TypedDict, closed=True):
    event_expiration: NotRequired[
        "capo_customer_profiles.types.optional_long.optionalLong"
    ]
    """<p>In milliseconds. Specifies that an event will only trigger the destination if it is processed within a certain latency period.</p>"""
    periods: NotRequired["capo_customer_profiles.types.periods.Periods"]
    """<p>A list of time periods during which the limits apply.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EventTriggerLimits) -> dict:
    out: dict = {}
    if "event_expiration" in value:
        out["EventExpiration"] = value["event_expiration"]
    if "periods" in value:
        import capo_customer_profiles.types.periods

        out["Periods"] = capo_customer_profiles.types.periods._serialize_json(
            value["periods"]
        )
    return out


def _deserialize_json(data: dict) -> EventTriggerLimits:
    out: EventTriggerLimits = {}  # type: ignore[typeddict-item]
    if data.get("EventExpiration") is not None:
        out["event_expiration"] = data["EventExpiration"]
    if data.get("Periods") is not None:
        import capo_customer_profiles.types.periods

        out["periods"] = capo_customer_profiles.types.periods._deserialize_json(
            data["Periods"]
        )
    return out
