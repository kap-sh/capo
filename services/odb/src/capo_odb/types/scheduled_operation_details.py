"""Generated from Smithy shape ``com.amazonaws.odb#ScheduledOperationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_odb.errors import DeserializationError

if TYPE_CHECKING:
    import capo_odb.types.day_of_week


class ScheduledOperationDetails(TypedDict, closed=True):
    day_of_week: "capo_odb.types.day_of_week.DayOfWeek"
    """<p>The day of the week on which the scheduled operation occurs.</p>"""
    scheduled_start_time: NotRequired["str"]
    """<p>The scheduled start time for the Autonomous Database, in UTC.</p>"""
    scheduled_stop_time: NotRequired["str"]
    """<p>The scheduled stop time for the Autonomous Database, in UTC.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ScheduledOperationDetails) -> dict:
    out: dict = {}
    import capo_odb.types.day_of_week

    out["dayOfWeek"] = capo_odb.types.day_of_week._serialize_aws_json_1_0(
        value["day_of_week"]
    )
    if "scheduled_start_time" in value:
        out["scheduledStartTime"] = value["scheduled_start_time"]
    if "scheduled_stop_time" in value:
        out["scheduledStopTime"] = value["scheduled_stop_time"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> ScheduledOperationDetails:
    out: ScheduledOperationDetails = {}  # type: ignore[typeddict-item]
    if data.get("dayOfWeek") is not None:
        import capo_odb.types.day_of_week

        out["day_of_week"] = capo_odb.types.day_of_week._deserialize_aws_json_1_0(
            data["dayOfWeek"]
        )
    else:
        raise DeserializationError("ScheduledOperationDetails.day_of_week required")
    if data.get("scheduledStartTime") is not None:
        out["scheduled_start_time"] = data["scheduledStartTime"]
    if data.get("scheduledStopTime") is not None:
        out["scheduled_stop_time"] = data["scheduledStopTime"]
    return out
