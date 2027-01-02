"""Generated from Smithy shape ``com.amazonaws.iot#DescribeJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job
    import capo_iot.types.job_document_source


class DescribeJobResponse(TypedDict, closed=True):
    document_source: NotRequired["capo_iot.types.job_document_source.JobDocumentSource"]
    """<p>An S3 link to the job document.</p>"""
    job: NotRequired["capo_iot.types.job.Job"]
    """<p>Information about the job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeJobResponse:
    out: DescribeJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("documentSource") is not None:
        out["document_source"] = data["documentSource"]
    if data.get("job") is not None:
        import capo_iot.types.job

        out["job"] = capo_iot.types.job._deserialize_json(data["job"])
    return out
