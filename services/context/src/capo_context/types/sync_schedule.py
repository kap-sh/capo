"""Generated from Smithy shape ``com.amazonaws.context#SyncSchedule``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.cron_expression
    import capo_context.types.sync_frequency


class SyncScheduleFrequencyMember(TypedDict, closed=True):
    frequency: "capo_context.types.sync_frequency.SyncFrequency"


class SyncScheduleCronExpressionMember(TypedDict, closed=True):
    cronExpression: "capo_context.types.cron_expression.CronExpression"


SyncSchedule: TypeAlias = (
    SyncScheduleFrequencyMember | SyncScheduleCronExpressionMember | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SyncSchedule) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SyncSchedule: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "frequency" in value:
        import capo_context.types.sync_frequency

        return {
            "frequency": capo_context.types.sync_frequency._serialize_cbor(
                value["frequency"]
            )
        }
    elif "cronExpression" in value:
        return {"cronExpression": value["cronExpression"]}
    else:
        raise SerializationError("SyncSchedule: no variant present")


def _deserialize_cbor(data: dict) -> SyncSchedule:
    if data.get("frequency") is not None:
        import capo_context.types.sync_frequency

        return {
            "frequency": capo_context.types.sync_frequency._deserialize_cbor(
                data["frequency"]
            )
        }
    elif data.get("cronExpression") is not None:
        return {"cronExpression": data["cronExpression"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SyncSchedule: no recognized variant key")
