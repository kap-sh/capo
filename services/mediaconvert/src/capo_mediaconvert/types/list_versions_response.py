"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ListVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of_job_engine_version
    import capo_mediaconvert.types.__string


class ListVersionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Optional. Use this string, provided with the response to a previous request, to request the next batch of Job engine versions."""
    versions: NotRequired[
        "capo_mediaconvert.types.__list_of_job_engine_version.__listOfJobEngineVersion"
    ]
    """Retrieve a JSON array of all available Job engine versions and the date they expire."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVersionsResponse:
    out: ListVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("versions") is not None:
        import capo_mediaconvert.types.__list_of_job_engine_version

        out["versions"] = (
            capo_mediaconvert.types.__list_of_job_engine_version._deserialize_json(
                data["versions"]
            )
        )
    return out
