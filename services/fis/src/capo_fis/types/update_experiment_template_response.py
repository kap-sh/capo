"""Generated from Smithy shape ``com.amazonaws.fis#UpdateExperimentTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_template


class UpdateExperimentTemplateResponse(TypedDict, closed=True):
    experiment_template: NotRequired[
        "capo_fis.types.experiment_template.ExperimentTemplate"
    ]
    """<p>Information about the experiment template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateExperimentTemplateResponse:
    out: UpdateExperimentTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("experimentTemplate") is not None:
        import capo_fis.types.experiment_template

        out["experiment_template"] = (
            capo_fis.types.experiment_template._deserialize_json(
                data["experimentTemplate"]
            )
        )
    return out
