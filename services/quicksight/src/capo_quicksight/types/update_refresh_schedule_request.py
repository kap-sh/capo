"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateRefreshScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.refresh_schedule
    import capo_quicksight.types.resource_id


class UpdateRefreshScheduleRequest(TypedDict, closed=True):
    data_set_id: "capo_quicksight.types.resource_id.ResourceId"
    """<p>The ID of the dataset.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID.</p>"""
    schedule: "capo_quicksight.types.refresh_schedule.RefreshSchedule"
    """<p>The refresh schedule.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateRefreshScheduleRequest) -> dict:
    out: dict = {}
    import capo_quicksight.types.refresh_schedule

    out["Schedule"] = capo_quicksight.types.refresh_schedule.serialize_json(
        value["schedule"]
    )
    return out


def deserialize_json(data: dict) -> UpdateRefreshScheduleRequest:
    out: UpdateRefreshScheduleRequest = {}  # type: ignore[typeddict-item]
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    else:
        out["data_set_id"] = ""
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("Schedule") is not None:
        import capo_quicksight.types.refresh_schedule

        out["schedule"] = capo_quicksight.types.refresh_schedule.deserialize_json(
            data["Schedule"]
        )
    else:
        raise DeserializationError("UpdateRefreshScheduleRequest.schedule required")
    return out
