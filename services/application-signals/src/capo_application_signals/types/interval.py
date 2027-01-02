"""Generated from Smithy shape ``com.amazonaws.applicationsignals#Interval``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_application_signals.errors import DeserializationError, SerializationError
from capo_application_signals.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_application_signals.types.calendar_interval
    import capo_application_signals.types.rolling_interval


class IntervalRollingIntervalMember(TypedDict, closed=True):
    RollingInterval: "capo_application_signals.types.rolling_interval.RollingInterval"


class IntervalCalendarIntervalMember(TypedDict, closed=True):
    CalendarInterval: (
        "capo_application_signals.types.calendar_interval.CalendarInterval"
    )


Interval: TypeAlias = (
    IntervalRollingIntervalMember | IntervalCalendarIntervalMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Interval) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Interval: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "RollingInterval" in value:
        import capo_application_signals.types.rolling_interval

        return {
            "RollingInterval": capo_application_signals.types.rolling_interval._serialize_json(
                value["RollingInterval"]
            )
        }
    elif "CalendarInterval" in value:
        import capo_application_signals.types.calendar_interval

        return {
            "CalendarInterval": capo_application_signals.types.calendar_interval._serialize_json(
                value["CalendarInterval"]
            )
        }
    else:
        raise SerializationError("Interval: no variant present")


def _deserialize_json(data: dict) -> Interval:
    if data.get("RollingInterval") is not None:
        import capo_application_signals.types.rolling_interval

        return {
            "RollingInterval": capo_application_signals.types.rolling_interval._deserialize_json(
                data["RollingInterval"]
            )
        }
    elif data.get("CalendarInterval") is not None:
        import capo_application_signals.types.calendar_interval

        return {
            "CalendarInterval": capo_application_signals.types.calendar_interval._deserialize_json(
                data["CalendarInterval"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Interval: no recognized variant key")
