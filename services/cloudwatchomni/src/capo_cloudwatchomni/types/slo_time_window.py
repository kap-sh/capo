"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloTimeWindow``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_calendar_window
    import capo_cloudwatchomni.types.slo_rolling_window


class SloTimeWindowRollingMember(TypedDict, closed=True):
    rolling: "capo_cloudwatchomni.types.slo_rolling_window.SloRollingWindow"


class SloTimeWindowCalendarMember(TypedDict, closed=True):
    calendar: "capo_cloudwatchomni.types.slo_calendar_window.SloCalendarWindow"


SloTimeWindow: TypeAlias = (
    SloTimeWindowRollingMember | SloTimeWindowCalendarMember | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloTimeWindow) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SloTimeWindow: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "rolling" in value:
        import capo_cloudwatchomni.types.slo_rolling_window

        return {
            "rolling": capo_cloudwatchomni.types.slo_rolling_window._serialize_cbor(
                value["rolling"]
            )
        }
    elif "calendar" in value:
        import capo_cloudwatchomni.types.slo_calendar_window

        return {
            "calendar": capo_cloudwatchomni.types.slo_calendar_window._serialize_cbor(
                value["calendar"]
            )
        }
    else:
        raise SerializationError("SloTimeWindow: no variant present")


def _deserialize_cbor(data: dict) -> SloTimeWindow:
    if data.get("rolling") is not None:
        import capo_cloudwatchomni.types.slo_rolling_window

        return {
            "rolling": capo_cloudwatchomni.types.slo_rolling_window._deserialize_cbor(
                data["rolling"]
            )
        }
    elif data.get("calendar") is not None:
        import capo_cloudwatchomni.types.slo_calendar_window

        return {
            "calendar": capo_cloudwatchomni.types.slo_calendar_window._deserialize_cbor(
                data["calendar"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SloTimeWindow: no recognized variant key")
