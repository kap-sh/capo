"""Generated from Smithy shape ``com.amazonaws.bedrockagent#SyncSchedule``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError, SerializationError
from capo_bedrock_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent.types.daily_schedule
    import capo_bedrock_agent.types.monthly_schedule
    import capo_bedrock_agent.types.weekly_schedule


class SyncScheduleDailyMember(TypedDict, closed=True):
    daily: "capo_bedrock_agent.types.daily_schedule.DailySchedule"


class SyncScheduleWeeklyMember(TypedDict, closed=True):
    weekly: "capo_bedrock_agent.types.weekly_schedule.WeeklySchedule"


class SyncScheduleMonthlyMember(TypedDict, closed=True):
    monthly: "capo_bedrock_agent.types.monthly_schedule.MonthlySchedule"


SyncSchedule: TypeAlias = (
    SyncScheduleDailyMember
    | SyncScheduleWeeklyMember
    | SyncScheduleMonthlyMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SyncSchedule) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SyncSchedule: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "daily" in value:
        import capo_bedrock_agent.types.daily_schedule

        return {
            "daily": capo_bedrock_agent.types.daily_schedule._serialize_json(
                value["daily"]
            )
        }
    elif "weekly" in value:
        import capo_bedrock_agent.types.weekly_schedule

        return {
            "weekly": capo_bedrock_agent.types.weekly_schedule._serialize_json(
                value["weekly"]
            )
        }
    elif "monthly" in value:
        import capo_bedrock_agent.types.monthly_schedule

        return {
            "monthly": capo_bedrock_agent.types.monthly_schedule._serialize_json(
                value["monthly"]
            )
        }
    else:
        raise SerializationError("SyncSchedule: no variant present")


def _deserialize_json(data: dict) -> SyncSchedule:
    if data.get("daily") is not None:
        import capo_bedrock_agent.types.daily_schedule

        return {
            "daily": capo_bedrock_agent.types.daily_schedule._deserialize_json(
                data["daily"]
            )
        }
    elif data.get("weekly") is not None:
        import capo_bedrock_agent.types.weekly_schedule

        return {
            "weekly": capo_bedrock_agent.types.weekly_schedule._deserialize_json(
                data["weekly"]
            )
        }
    elif data.get("monthly") is not None:
        import capo_bedrock_agent.types.monthly_schedule

        return {
            "monthly": capo_bedrock_agent.types.monthly_schedule._deserialize_json(
                data["monthly"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SyncSchedule: no recognized variant key")
