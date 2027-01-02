"""Generated from Smithy shape ``com.amazonaws.mediaconvert#StartJobsQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class StartJobsQueryResponse(TypedDict, closed=True):
    id: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The ID of the jobs query."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartJobsQueryResponse:
    out: StartJobsQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
