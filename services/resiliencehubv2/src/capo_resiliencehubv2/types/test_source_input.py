"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestSourceInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import SerializationError
from capo_resiliencehubv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.observability_alarm_input
    import capo_resiliencehubv2.types.success_criteria_alarm_input


class TestSourceInputSuccessCriteriaAlarmMember(TypedDict, closed=True):
    successCriteriaAlarm: "capo_resiliencehubv2.types.success_criteria_alarm_input.SuccessCriteriaAlarmInput"


class TestSourceInputObservabilityAlarmMember(TypedDict, closed=True):
    observabilityAlarm: (
        "capo_resiliencehubv2.types.observability_alarm_input.ObservabilityAlarmInput"
    )


TestSourceInput: TypeAlias = (
    TestSourceInputSuccessCriteriaAlarmMember
    | TestSourceInputObservabilityAlarmMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: TestSourceInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TestSourceInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "successCriteriaAlarm" in value:
        import capo_resiliencehubv2.types.success_criteria_alarm_input

        return {
            "successCriteriaAlarm": capo_resiliencehubv2.types.success_criteria_alarm_input._serialize_json(
                value["successCriteriaAlarm"]
            )
        }
    elif "observabilityAlarm" in value:
        import capo_resiliencehubv2.types.observability_alarm_input

        return {
            "observabilityAlarm": capo_resiliencehubv2.types.observability_alarm_input._serialize_json(
                value["observabilityAlarm"]
            )
        }
    else:
        raise SerializationError("TestSourceInput: no variant present")
