"""Generated from Smithy shape ``com.amazonaws.opensearch#ChangeProgressStage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.change_progress_stage_name
    import capo_opensearch.types.change_progress_stage_status
    import capo_opensearch.types.description
    import capo_opensearch.types.last_updated


class ChangeProgressStage(TypedDict, closed=True):
    name: NotRequired[
        "capo_opensearch.types.change_progress_stage_name.ChangeProgressStageName"
    ]
    """<p>The name of the stage.</p>"""
    status: NotRequired[
        "capo_opensearch.types.change_progress_stage_status.ChangeProgressStageStatus"
    ]
    """<p>The status of the stage.</p>"""
    description: NotRequired["capo_opensearch.types.description.Description"]
    """<p>The description of the stage.</p>"""
    last_updated: NotRequired["capo_opensearch.types.last_updated.LastUpdated"]
    """<p>The most recent updated timestamp of the stage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChangeProgressStage:
    out: ChangeProgressStage = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LastUpdated") is not None:
        import capo_opensearch.types.last_updated

        out["last_updated"] = capo_opensearch.types.last_updated._deserialize_json(
            data["LastUpdated"]
        )
    return out
