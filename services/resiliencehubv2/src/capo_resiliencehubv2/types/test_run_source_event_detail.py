"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestRunSourceEventDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError
from capo_resiliencehubv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.alarm_state_change_detail
    import capo_resiliencehubv2.types.test_run_source_event_error


class TestRunSourceEventDetailAlarmStateChangeMember(TypedDict, closed=True):
    alarmStateChange: (
        "capo_resiliencehubv2.types.alarm_state_change_detail.AlarmStateChangeDetail"
    )


class TestRunSourceEventDetailErrorMember(TypedDict, closed=True):
    error: (
        "capo_resiliencehubv2.types.test_run_source_event_error.TestRunSourceEventError"
    )


TestRunSourceEventDetail: TypeAlias = (
    TestRunSourceEventDetailAlarmStateChangeMember
    | TestRunSourceEventDetailErrorMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestRunSourceEventDetail:
    if data.get("alarmStateChange") is not None:
        import capo_resiliencehubv2.types.alarm_state_change_detail

        return {
            "alarmStateChange": capo_resiliencehubv2.types.alarm_state_change_detail._deserialize_json(
                data["alarmStateChange"]
            )
        }
    elif data.get("error") is not None:
        import capo_resiliencehubv2.types.test_run_source_event_error

        return {
            "error": capo_resiliencehubv2.types.test_run_source_event_error._deserialize_json(
                data["error"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "TestRunSourceEventDetail: no recognized variant key"
        )
