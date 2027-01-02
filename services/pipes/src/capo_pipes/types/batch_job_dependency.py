"""Generated from Smithy shape ``com.amazonaws.pipes#BatchJobDependency``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pipes.types.batch_job_dependency_type


class BatchJobDependency(TypedDict, closed=True):
    job_id: NotRequired["str"]
    """<p>The job ID of the Batch job that's associated with this dependency.</p>"""
    type: NotRequired[
        "capo_pipes.types.batch_job_dependency_type.BatchJobDependencyType"
    ]
    """<p>The type of the job dependency.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchJobDependency) -> dict:
    out: dict = {}
    if "job_id" in value:
        out["JobId"] = value["job_id"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> BatchJobDependency:
    out: BatchJobDependency = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
