"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateRefreshScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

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
def _serialize_json(value: UpdateRefreshScheduleRequest) -> dict:
    out: dict = {}
    import capo_quicksight.types.refresh_schedule

    out["Schedule"] = capo_quicksight.types.refresh_schedule._serialize_json(
        value["schedule"]
    )
    return out
