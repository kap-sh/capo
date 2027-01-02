"""Generated from Smithy shape ``com.amazonaws.glue#UpdateJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class UpdateJobResponse(TypedDict, closed=True):
    job_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>Returns the name of the updated job definition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateJobResponse:
    out: UpdateJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    return out
