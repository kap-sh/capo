"""Generated from Smithy shape ``com.amazonaws.macie2#CreateClassificationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class CreateClassificationJobResponse(TypedDict, closed=True):
    job_arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the job.</p>"""
    job_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateClassificationJobResponse:
    out: CreateClassificationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    return out
