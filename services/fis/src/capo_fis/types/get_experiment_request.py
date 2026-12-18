"""Generated from Smithy shape ``com.amazonaws.fis#GetExperimentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_id


class GetExperimentRequest(TypedDict, closed=True):
    id: "capo_fis.types.experiment_id.ExperimentId"
    """<p>The ID of the experiment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetExperimentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetExperimentRequest:
    out: GetExperimentRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
