"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GetAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.async_task_id


class GetAssessmentRequest(TypedDict, closed=True):
    id: "capo_migrationhubstrategy.types.async_task_id.AsyncTaskId"
    """<p> The <code>assessmentid</code> returned by <a>StartAssessment</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAssessmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAssessmentRequest:
    out: GetAssessmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
