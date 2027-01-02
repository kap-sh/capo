"""Generated from Smithy shape ``com.amazonaws.bedrockagent#DayOfMonth``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError, SerializationError
from capo_bedrock_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent.types.day_of_month_number
    import capo_bedrock_agent.types.last_day_of_month


class DayOfMonthDayNumberMember(TypedDict, closed=True):
    dayNumber: "capo_bedrock_agent.types.day_of_month_number.DayOfMonthNumber"


class DayOfMonthLastDayOfMonthMember(TypedDict, closed=True):
    lastDayOfMonth: "capo_bedrock_agent.types.last_day_of_month.LastDayOfMonth"


DayOfMonth: TypeAlias = (
    DayOfMonthDayNumberMember | DayOfMonthLastDayOfMonthMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DayOfMonth) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DayOfMonth: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "dayNumber" in value:
        return {"dayNumber": value["dayNumber"]}
    elif "lastDayOfMonth" in value:
        import capo_bedrock_agent.types.last_day_of_month

        return {
            "lastDayOfMonth": capo_bedrock_agent.types.last_day_of_month._serialize_json(
                value["lastDayOfMonth"]
            )
        }
    else:
        raise SerializationError("DayOfMonth: no variant present")


def _deserialize_json(data: dict) -> DayOfMonth:
    if data.get("dayNumber") is not None:
        return {"dayNumber": data["dayNumber"]}
    elif data.get("lastDayOfMonth") is not None:
        import capo_bedrock_agent.types.last_day_of_month

        return {
            "lastDayOfMonth": capo_bedrock_agent.types.last_day_of_month._deserialize_json(
                data["lastDayOfMonth"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DayOfMonth: no recognized variant key")
