"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#Sli``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.sli_events
    import capo_cloudwatchomni.types.sli_periods


class SliEventsMember(TypedDict, closed=True):
    events: "capo_cloudwatchomni.types.sli_events.SliEvents"


class SliPeriodsMember(TypedDict, closed=True):
    periods: "capo_cloudwatchomni.types.sli_periods.SliPeriods"


Sli: TypeAlias = SliEventsMember | SliPeriodsMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Sli) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Sli: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "events" in value:
        import capo_cloudwatchomni.types.sli_events

        return {
            "events": capo_cloudwatchomni.types.sli_events._serialize_cbor(
                value["events"]
            )
        }
    elif "periods" in value:
        import capo_cloudwatchomni.types.sli_periods

        return {
            "periods": capo_cloudwatchomni.types.sli_periods._serialize_cbor(
                value["periods"]
            )
        }
    else:
        raise SerializationError("Sli: no variant present")


def _deserialize_cbor(data: dict) -> Sli:
    if data.get("events") is not None:
        import capo_cloudwatchomni.types.sli_events

        return {
            "events": capo_cloudwatchomni.types.sli_events._deserialize_cbor(
                data["events"]
            )
        }
    elif data.get("periods") is not None:
        import capo_cloudwatchomni.types.sli_periods

        return {
            "periods": capo_cloudwatchomni.types.sli_periods._deserialize_cbor(
                data["periods"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Sli: no recognized variant key")
