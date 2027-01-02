"""Generated from Smithy shape ``com.amazonaws.osis#ChangeProgressStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.change_progress_stage_list
    import capo_osis.types.change_progress_statuses
    import capo_osis.types.integer
    import capo_osis.types.timestamp


class ChangeProgressStatus(TypedDict, closed=True):
    start_time: NotRequired["capo_osis.types.timestamp.Timestamp"]
    """<p>The time at which the configuration change is made on the pipeline.</p>"""
    status: NotRequired[
        "capo_osis.types.change_progress_statuses.ChangeProgressStatuses"
    ]
    """<p>The overall status of the pipeline configuration change.</p>"""
    total_number_of_stages: "capo_osis.types.integer.Integer"
    """<p>The total number of stages required for the pipeline configuration change.</p>"""
    change_progress_stages: NotRequired[
        "capo_osis.types.change_progress_stage_list.ChangeProgressStageList"
    ]
    """<p>Information about the stages that the pipeline is going through to perform the configuration change.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChangeProgressStatus:
    out: ChangeProgressStatus = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        import capo_osis.types.timestamp

        out["start_time"] = capo_osis.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("Status") is not None:
        import capo_osis.types.change_progress_statuses

        out["status"] = capo_osis.types.change_progress_statuses._deserialize_json(
            data["Status"]
        )
    if data.get("TotalNumberOfStages") is not None:
        out["total_number_of_stages"] = data["TotalNumberOfStages"]
    else:
        out["total_number_of_stages"] = 0
    if data.get("ChangeProgressStages") is not None:
        import capo_osis.types.change_progress_stage_list

        out["change_progress_stages"] = (
            capo_osis.types.change_progress_stage_list._deserialize_json(
                data["ChangeProgressStages"]
            )
        )
    return out
