"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ListJobTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of_job_template
    import capo_mediaconvert.types.__string


class ListJobTemplatesResponse(TypedDict, closed=True):
    job_templates: NotRequired[
        "capo_mediaconvert.types.__list_of_job_template.__listOfJobTemplate"
    ]
    """List of Job templates."""
    next_token: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Use this string to request the next batch of job templates."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobTemplatesResponse:
    out: ListJobTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobTemplates") is not None:
        import capo_mediaconvert.types.__list_of_job_template

        out["job_templates"] = (
            capo_mediaconvert.types.__list_of_job_template._deserialize_json(
                data["jobTemplates"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
