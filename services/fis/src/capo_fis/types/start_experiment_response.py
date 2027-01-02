"""Generated from Smithy shape ``com.amazonaws.fis#StartExperimentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment


class StartExperimentResponse(TypedDict, closed=True):
    experiment: NotRequired["capo_fis.types.experiment.Experiment"]
    """<p>Information about the experiment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartExperimentResponse:
    out: StartExperimentResponse = {}  # type: ignore[typeddict-item]
    if data.get("experiment") is not None:
        import capo_fis.types.experiment

        out["experiment"] = capo_fis.types.experiment._deserialize_json(
            data["experiment"]
        )
    return out
