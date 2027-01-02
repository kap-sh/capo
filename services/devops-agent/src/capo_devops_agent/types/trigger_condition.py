"""Generated from Smithy shape ``com.amazonaws.devopsagent#TriggerCondition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError, SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.schedule_condition


class TriggerConditionScheduleMember(TypedDict, closed=True):
    schedule: "capo_devops_agent.types.schedule_condition.ScheduleCondition"


TriggerCondition: TypeAlias = TriggerConditionScheduleMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: TriggerCondition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TriggerCondition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "schedule" in value:
        import capo_devops_agent.types.schedule_condition

        return {
            "schedule": capo_devops_agent.types.schedule_condition._serialize_json(
                value["schedule"]
            )
        }
    else:
        raise SerializationError("TriggerCondition: no variant present")


def _deserialize_json(data: dict) -> TriggerCondition:
    if data.get("schedule") is not None:
        import capo_devops_agent.types.schedule_condition

        return {
            "schedule": capo_devops_agent.types.schedule_condition._deserialize_json(
                data["schedule"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TriggerCondition: no recognized variant key")
