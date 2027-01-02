"""Generated from Smithy shape ``com.amazonaws.mediaconvert#UpdateJobTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.job_template


class UpdateJobTemplateResponse(TypedDict, closed=True):
    job_template: NotRequired["capo_mediaconvert.types.job_template.JobTemplate"]
    """A job template is a pre-made set of encoding instructions that you can use to quickly create a job."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateJobTemplateResponse:
    out: UpdateJobTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobTemplate") is not None:
        import capo_mediaconvert.types.job_template

        out["job_template"] = capo_mediaconvert.types.job_template._deserialize_json(
            data["jobTemplate"]
        )
    return out
