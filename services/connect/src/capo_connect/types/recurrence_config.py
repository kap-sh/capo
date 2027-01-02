"""Generated from Smithy shape ``com.amazonaws.connect#RecurrenceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.recurrence_pattern


class RecurrenceConfig(TypedDict, closed=True):
    recurrence_pattern: "capo_connect.types.recurrence_pattern.RecurrencePattern"
    """<p>The recurrence pattern that defines how the event repeats. Example: Frequency, Interval, ByMonth, ByMonthDay, ByWeekdayOccurrence</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecurrenceConfig) -> dict:
    out: dict = {}
    import capo_connect.types.recurrence_pattern

    out["RecurrencePattern"] = capo_connect.types.recurrence_pattern._serialize_json(
        value["recurrence_pattern"]
    )
    return out


def _deserialize_json(data: dict) -> RecurrenceConfig:
    out: RecurrenceConfig = {}  # type: ignore[typeddict-item]
    if data.get("RecurrencePattern") is not None:
        import capo_connect.types.recurrence_pattern

        out["recurrence_pattern"] = (
            capo_connect.types.recurrence_pattern._deserialize_json(
                data["RecurrencePattern"]
            )
        )
    else:
        raise DeserializationError("RecurrenceConfig.recurrence_pattern required")
    return out
