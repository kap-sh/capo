"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#CreateJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.job


class CreateJobResponse(TypedDict, closed=True):
    job: NotRequired["capo_elastic_transcoder.types.job.Job"]
    """<p>A section of the response body that provides information about the job that is created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateJobResponse:
    out: CreateJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Job") is not None:
        import capo_elastic_transcoder.types.job

        out["job"] = capo_elastic_transcoder.types.job._deserialize_json(data["Job"])
    return out
