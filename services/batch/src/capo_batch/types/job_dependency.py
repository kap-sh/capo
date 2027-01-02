"""Generated from Smithy shape ``com.amazonaws.batch#JobDependency``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.array_job_dependency
    import capo_batch.types.string


class JobDependency(TypedDict, closed=True):
    job_id: NotRequired["capo_batch.types.string.String"]
    """<p>The job ID of the Batch job that's associated with this dependency.</p>"""
    type: NotRequired["capo_batch.types.array_job_dependency.ArrayJobDependency"]
    """<p>The type of the job dependency.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JobDependency) -> dict:
    out: dict = {}
    if "job_id" in value:
        out["jobId"] = value["job_id"]
    if "type" in value:
        import capo_batch.types.array_job_dependency

        out["type"] = capo_batch.types.array_job_dependency._serialize_json(
            value["type"]
        )
    return out


def _deserialize_json(data: dict) -> JobDependency:
    out: JobDependency = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("type") is not None:
        import capo_batch.types.array_job_dependency

        out["type"] = capo_batch.types.array_job_dependency._deserialize_json(
            data["type"]
        )
    return out
