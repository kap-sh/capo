"""Generated from Smithy shape ``com.amazonaws.neptunedata#ListMLDataProcessingJobsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.string_list


class ListMLDataProcessingJobsOutput(TypedDict, closed=True):
    ids: NotRequired["capo_neptunedata.types.string_list.StringList"]
    """<p>A page listing data processing job IDs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMLDataProcessingJobsOutput:
    out: ListMLDataProcessingJobsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ids") is not None:
        import capo_neptunedata.types.string_list

        out["ids"] = capo_neptunedata.types.string_list._deserialize_json(data["ids"])
    return out
