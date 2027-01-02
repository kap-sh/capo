"""Generated from Smithy shape ``com.amazonaws.osis#ChangeProgressStage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.change_progress_stage_statuses
    import capo_osis.types.string
    import capo_osis.types.timestamp


class ChangeProgressStage(TypedDict, closed=True):
    name: NotRequired["capo_osis.types.string.String"]
    """<p>The name of the stage.</p>"""
    status: NotRequired[
        "capo_osis.types.change_progress_stage_statuses.ChangeProgressStageStatuses"
    ]
    """<p>The current status of the stage that the change is in.</p>"""
    description: NotRequired["capo_osis.types.string.String"]
    """<p>A description of the stage.</p>"""
    last_updated_at: NotRequired["capo_osis.types.timestamp.Timestamp"]
    """<p>The most recent updated timestamp of the stage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChangeProgressStage:
    out: ChangeProgressStage = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_osis.types.change_progress_stage_statuses

        out["status"] = (
            capo_osis.types.change_progress_stage_statuses._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LastUpdatedAt") is not None:
        import capo_osis.types.timestamp

        out["last_updated_at"] = capo_osis.types.timestamp._deserialize_json(
            data["LastUpdatedAt"]
        )
    return out
