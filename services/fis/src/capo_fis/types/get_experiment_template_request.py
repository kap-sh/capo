"""Generated from Smithy shape ``com.amazonaws.fis#GetExperimentTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_id


class GetExperimentTemplateRequest(TypedDict, closed=True):
    id: "capo_fis.types.experiment_template_id.ExperimentTemplateId"
    """<p>The ID of the experiment template.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetExperimentTemplateRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetExperimentTemplateRequest:
    out: GetExperimentTemplateRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
