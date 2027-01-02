"""Generated from Smithy shape ``com.amazonaws.neptunedata#ListMLModelTrainingJobsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.string_list


class ListMLModelTrainingJobsOutput(TypedDict, closed=True):
    ids: NotRequired["capo_neptunedata.types.string_list.StringList"]
    """<p>A page of the list of model training job IDs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMLModelTrainingJobsOutput:
    out: ListMLModelTrainingJobsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ids") is not None:
        import capo_neptunedata.types.string_list

        out["ids"] = capo_neptunedata.types.string_list._deserialize_json(data["ids"])
    return out
